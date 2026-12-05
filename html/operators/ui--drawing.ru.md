# Рисование и draw lists

Рисование и draw lists — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Рисование формирует команды для линий, фигур, текста и изображений. Контур можно накапливать по точкам, затем обвести или заполнить; clip ограничивает результат текущей областью. Готовый список команд передают renderer.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L1164) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

<a id="purpose-drawing"></a>
## Рисование и draw lists

### Заполненные фигуры

Операции формируют заполнение указанной фигуры выбранным цветом.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`list`), `arg1` (`b`), `arg1` (`ctx`) | Контекст интерфейса, список рисования или буфер команд, в который добавляются фигуры. |
| `rect`, `x`, `y`, `w`, `h`, `b`, `arg2` (`r`), `arg2` (`rect`), `arg2` (`b`), `arg3` (`b`), `bounds`, `arg1` (`r`), `pos`, `size`, `xywh`, `r` | Прямоугольник задаётся x/y и шириной/высотой, векторами pos/size либо четырьмя значениями xywh. Layout_space_rect_* преобразует bounds между локальными и экранными координатами. |
| `center`, `radius`, `a`, `c`, `x0`, `y0`, `x1`, `y1`, `x2`, `y2` | Центр и радиус круга либо три вершины треугольника. Координаты передаются входными значениями. |
| `points`, `count` (`points_count`), `point_count` | Входные вершины многоугольника и их число; points содержит nk_vec2 либо последовательные пары float x/y. |
| `color`, `col`, `segs`, `arg4` (`color`), `arg5` (`aliasing`), `arg3` (`col`), `rounding`, `arg5` (`col`), `arg3` (`c`), `arg4` (`col`), `arg4` (`c`), `arg8` (`c`) | Цвет заливки, радиус скругления, число сегментов окружности и режим сглаживания. |
| `arg1` (`in`), `arg1` (`i`), `arg2` (`id`), `down`, `i`, `id` | Сохранённый ввод, кнопка мыши и проверяемое состояние для запросов попадания в прямоугольник. |
| `arg3` (`timer`), `arg4` (`delay`), `arg5` (`clicked`) | Hover-проверки читают и обновляют timer в секундах; delay — требуемая задержка. Clicked хранит факт нажатия и сбрасывается при движении. |
| `result`, `pad_x`, `pad_y`, `arg5` (`direction`) | Triangle_from_direction записывает три вершины в result, используя заданное направление и отступы внутри r. |

- [`ui\mu_draw_box`](../../docs/core_catalog/bindings/ui.lm2#L233)
- [`ui\mu_draw_rect`](../../docs/core_catalog/bindings/ui.lm2#L238)
- [`ui\mu_rect`](../../docs/core_catalog/bindings/ui.lm2#L42)
- [`ui\nk_draw_list_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L2982)
- [`ui\nk_draw_list_fill_poly_convex`](../../docs/core_catalog/bindings/ui.lm2#L5616)
- [`ui\nk_draw_list_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L3366)
- [`ui\nk_draw_list_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L3411)
- [`ui\nk_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L3134)
- [`ui\nk_fill_polygon`](../../docs/core_catalog/bindings/ui.lm2#L4455)
- [`ui\nk_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L2967)
- [`ui\nk_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L1607)
- [`ui\nk_get_null_rect`](../../docs/core_catalog/bindings/ui.lm2#L5677)
- [`ui\nk_input_any_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2712)
- [`ui\nk_input_has_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2248)
- [`ui\nk_input_has_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2486)
- [`ui\nk_input_is_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2261)
- [`ui\nk_input_is_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2491)
- [`ui\nk_input_is_mouse_hovering_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L3319)
- [`ui\nk_input_is_mouse_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2717)
- [`ui\nk_input_is_mouse_hovering_still_delay_clicked_rect`](../../docs/core_catalog/bindings/ui.lm2#L3045)
- [`ui\nk_input_is_mouse_hovering_still_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L3324)
- [`ui\nk_input_is_mouse_hovering_still_rect`](../../docs/core_catalog/bindings/ui.lm2#L2722)
- [`ui\nk_input_is_mouse_prev_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2727)
- [`ui\nk_layout_space_rect_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2787)
- [`ui\nk_layout_space_rect_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2792)
- [`ui\nk_rect`](../../docs/core_catalog/bindings/ui.lm2#L1249)
- [`ui\nk_rect_pos`](../../docs/core_catalog/bindings/ui.lm2#L5714)
- [`ui\nk_rect_size`](../../docs/core_catalog/bindings/ui.lm2#L5719)
- [`ui\nk_recta`](../../docs/core_catalog/bindings/ui.lm2#L5760)
- [`ui\nk_recti`](../../docs/core_catalog/bindings/ui.lm2#L1339)
- [`ui\nk_rectiv`](../../docs/core_catalog/bindings/ui.lm2#L6776)
- [`ui\nk_rectv`](../../docs/core_catalog/bindings/ui.lm2#L6781)
- [`ui\nk_triangle_from_direction`](../../docs/core_catalog/bindings/ui.lm2#L2997)

### Списки команд и выходные буферы

Команды собираются в буфер, который затем читает renderer.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`), `arg1` (`canvas`), `arg3` (`canvas`), `arg3` (`ctx`), `arg1` (`list`), `arg1` (`b`) | Контекст, список рисования или буфер команд для подготовки, перечисления и добавления команд. |
| `arg2` (`buffer`), `arg1` (`cmd`) | Buffer содержит готовые draw commands; begin/end задают границы обхода, next читает текущую cmd и возвращает следующую. |
| `arg2` (`config`), `cmds`, `vertices`, `elements`, `line_aa`, `shape_aa` | Setup получает конфигурацию и заранее созданные выходные буферы команд, вершин и индексов; line_aa/shape_aa задаёт сглаживание линий/фигур. |
| `userdata`, `arg3` (`cb`), `usr` | Push_userdata сохраняет handle в командах списка. Push_custom добавляет обработчик cb, который при отрисовке получает usr. |
| `id`, `rect`, `colorid`, `opt`, `color`, `arg2` (`r`), `rounding` | ID выбирает элемент или значок, rect/r — его область. Colorid выбирает цвет стиля Microui, color задаёт цвет напрямую; opt — параметры, rounding у rule — скругление концов. |

- [`ui\mu_draw_control_frame`](../../docs/core_catalog/bindings/ui.lm2#L461)
- [`ui\mu_draw_icon`](../../docs/core_catalog/bindings/ui.lm2#L144)
- [`ui\nk__draw_begin`](../../docs/core_catalog/bindings/ui.lm2#L6182) — Получить итератор буфера команд отрисовки вершин.
- [`ui\nk__draw_end`](../../docs/core_catalog/bindings/ui.lm2#L6187)
- [`ui\nk__draw_list_begin`](../../docs/core_catalog/bindings/ui.lm2#L6192)
- [`ui\nk__draw_list_end`](../../docs/core_catalog/bindings/ui.lm2#L6197)
- [`ui\nk__draw_list_next`](../../docs/core_catalog/bindings/ui.lm2#L6301)
- [`ui\nk__draw_next`](../../docs/core_catalog/bindings/ui.lm2#L6306)
- [`ui\nk_draw_list_init`](../../docs/core_catalog/bindings/ui.lm2#L5881)
- [`ui\nk_draw_list_push_userdata`](../../docs/core_catalog/bindings/ui.lm2#L3615)
- [`ui\nk_draw_list_setup`](../../docs/core_catalog/bindings/ui.lm2#L5460)
- [`ui\nk_push_custom`](../../docs/core_catalog/bindings/ui.lm2#L3271)
- [`ui\nk_rule_horizontal`](../../docs/core_catalog/bindings/ui.lm2#L3519)
- [`ui\nk_window_get_canvas`](../../docs/core_catalog/bindings/ui.lm2#L6468)

### Подписи и вывод текста

Текст передаётся вместе с областью вывода и выбранным оформлением.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`), `arg1` (`list`), `arg1` (`b`) | Контекст или буфер, принимающий текстовую команду. |
| `str`, `len`, `arg3` (`text`), `arg4` (`len`), `text`, `text` (`string`), `len` (`length`), `title` | Входной текст и его длина в байтах; label-формы завершаются NUL. |
| `rect`, `pos`, `arg3` (`rect`), `arg2` (`r`) | Область размещения текста либо положение его начала. |
| `font`, `arg2` (`font`), `font_height`, `arg5` (`font`) | Описание шрифта и высота текста в пикселях для draw_list_add_text. |
| `colorid`, `opt`, `color`, `arg7` (`fg`), `arg6` (`bg`) | Цвет текста и фона; colorid выбирает цвет стиля Microui, opt — параметры размещения control_text. |
| `arg2` (`symbol`), `alignment` (`align`), `align`, `arg5` (`underline`) | Встроенный символ, выравнивание подписи и вид подчёркивания ссылки. |

- [`ui\mu_draw_control_text`](../../docs/core_catalog/bindings/ui.lm2#L403)
- [`ui\mu_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L220)
- [`ui\nk_contextual_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2310)
- [`ui\nk_contextual_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2680)
- [`ui\nk_draw_list_add_text`](../../docs/core_catalog/bindings/ui.lm2#L5137)
- [`ui\nk_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L3180)
- [`ui\nk_link_text_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L4549)
- [`ui\nk_link_text_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L4554)
- [`ui\nk_link_text_underline`](../../docs/core_catalog/bindings/ui.lm2#L4238)

### Видимая область и прокрутка

Ограничение области и смещение прокрутки определяют видимую часть содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Контекст, содержащий стек прямоугольников отсечения. Get читает вершину, pop снимает её. |
| `rect` | Новый входной прямоугольник для push_clip_rect. |

- [`ui\mu_get_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L502)
- [`ui\mu_pop_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L532)
- [`ui\mu_push_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L186)

### Элементы с изображением или символом

Эти варианты передают изображение или символ вместе с данными обычного элемента.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст элемента с изображением или символом. |
| `img`, `arg2` (`symbol`), `symbol`, `arg3` (`symbol`), `arg3` (`img`), `arg4` (`img`), `arg3` (`type`), `arg4` (`symbol`), `arg2` (`img`), `arg2` (`sym`), `arg5` (`img`), `arg3` (`sym`), `arg4` (`sym`), `arg5` (`sym`), `arg2` (`type`) | Img задаёт изображение, symbol/sym — встроенный символ. Type в tree-формах выбирает вид дерева; в combo_begin_symbol_label — символ. |
| `arg3` (`label`), `arg4` (`label`), `arg3` (`text`), `arg4` (`len`), `arg4` (`text`), `arg5` (`len`), `title`, `selected`, `arg3` (`len`), `arg2` (`id`), `arg2` (`title`), `len`, `arg3` (`str`), `arg3` (`title`), `arg4` (`title_len`) | Подпись или строковый ID меню. Text-формы получают длину подписи в байтах; selected у combo_begin — текст выбранного пункта. |
| `text_alignment` (`align`), `arg2` (`style`), `text_alignment`, `alignment` (`align`), `style`, `align`, `size`, `alignment` | Выравнивание, описание стиля и размер раскрываемого меню/списка. |
| `value` | Select принимает выделение значением и возвращает новое; selectable читает и обновляет его через указатель. |
| `arg1` (`i`), `arg2` (`id`), `arg3` (`b`) | Input_has_mouse_click_in_button_rect читает ввод i и проверяет кнопку id внутри прямоугольника b. |
| `title`, `initial_state`, `selected`, `state` | Tree получает заголовок и начальное раскрытие. State/selected, если переданы указателями, читаются и обновляются элементом. |
| `hash`, `len`, `seed` | Tree вычисляет ID по len входным байтам hash и seed. |

- [`ui\nk_button_image`](../../docs/core_catalog/bindings/ui.lm2#L2754)
- [`ui\nk_button_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3448)
- [`ui\nk_button_image_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5216)
- [`ui\nk_button_image_styled`](../../docs/core_catalog/bindings/ui.lm2#L4687)
- [`ui\nk_button_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3243)
- [`ui\nk_button_image_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5036)
- [`ui\nk_button_symbol`](../../docs/core_catalog/bindings/ui.lm2#L2087)
- [`ui\nk_button_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2328)
- [`ui\nk_button_symbol_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5080)
- [`ui\nk_button_symbol_styled`](../../docs/core_catalog/bindings/ui.lm2#L4601)
- [`ui\nk_button_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2670)
- [`ui\nk_button_symbol_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5332)
- [`ui\nk_combo_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L3163)
- [`ui\nk_combo_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L5487)
- [`ui\nk_combo_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L4208)
- [`ui\nk_combo_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L2508)
- [`ui\nk_combo_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4972)
- [`ui\nk_combo_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4299)
- [`ui\nk_combo_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3425)
- [`ui\nk_combo_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3210)
- [`ui\nk_combo_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2305)
- [`ui\nk_combo_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2675)
- [`ui\nk_input_has_mouse_click_in_button_rect`](../../docs/core_catalog/bindings/ui.lm2#L2481)
- [`ui\nk_menu_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L5474)
- [`ui\nk_menu_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L5020)
- [`ui\nk_menu_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L4177)
- [`ui\nk_menu_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L4959)
- [`ui\nk_menu_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5301)
- [`ui\nk_menu_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4428)
- [`ui\nk_menu_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3435)
- [`ui\nk_menu_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3229)
- [`ui\nk_menu_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2315)
- [`ui\nk_menu_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2685)
- [`ui\nk_select_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3105)
- [`ui\nk_select_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3464)
- [`ui\nk_select_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2405)
- [`ui\nk_select_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2375)
- [`ui\nk_selectable_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3479)
- [`ui\nk_selectable_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3121)
- [`ui\nk_selectable_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2359)
- [`ui\nk_selectable_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2468)
- [`ui\nk_tree_element_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L2655)
- [`ui\nk_tree_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L2604)
- [`ui\nk_tree_state_image_push`](../../docs/core_catalog/bindings/ui.lm2#L2276)

### Изображения и фрагменты

Изображение связывается с ресурсом renderer; subimage выбирает его прямоугольный фрагмент.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `arg1` (`b`), `arg1` (`list`) | Контекст или буфер назначения команды изображения. |
| `arg2` (`img`), `arg3` (`img`), `texture`, `arg3` (`slc`), `img`, `slice` | Входное изображение или описание nine-slice с отдельно масштабируемой центральной частью. |
| `arg2` (`r`), `arg4` (`col`), `rect`, `arg4` (`color`), `arg3` (`col`), `sub_region` (`r`) | Прямоугольник назначения и цвет, которым умножаются компоненты изображения. |
| `arg1` (`handle`), `arg1` (`id`), `arg1` (`ptr`) | Конструктор получает существующий handle, числовой ID либо указатель на ресурс изображения. |
| `w`, `h`, `sub_region` (`rgn`) | Размер полной текстуры в пикселях и выбираемый прямоугольный фрагмент. |
| `l`, `t`, `r`, `b` | Ширина левой, верхней, правой и нижней полос nine-slice в пикселях. |
| `arg3` (`label`), `alignment` (`align`), `arg3` (`text`), `len` | Подпись пункта с изображением, её длина в байтах и выравнивание. |

- [`ui\nk_contextual_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3430)
- [`ui\nk_contextual_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3224)
- [`ui\nk_draw_image`](../../docs/core_catalog/bindings/ui.lm2#L3300)
- [`ui\nk_draw_list_add_image`](../../docs/core_catalog/bindings/ui.lm2#L3257)
- [`ui\nk_draw_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L3305)
- [`ui\nk_image`](../../docs/core_catalog/bindings/ui.lm2#L2707)
- [`ui\nk_image_color`](../../docs/core_catalog/bindings/ui.lm2#L3139)
- [`ui\nk_image_handle`](../../docs/core_catalog/bindings/ui.lm2#L5781)
- [`ui\nk_image_id`](../../docs/core_catalog/bindings/ui.lm2#L1265)
- [`ui\nk_image_is_subimage`](../../docs/core_catalog/bindings/ui.lm2#L6631)
- [`ui\nk_image_ptr`](../../docs/core_catalog/bindings/ui.lm2#L5931)
- [`ui\nk_nine_slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L5800)
- [`ui\nk_nine_slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1354)
- [`ui\nk_nine_slice_is_sub9slice`](../../docs/core_catalog/bindings/ui.lm2#L6636)
- [`ui\nk_nine_slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L3687)
- [`ui\nk_style_item_image`](../../docs/core_catalog/bindings/ui.lm2#L5749)
- [`ui\nk_style_item_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L5770)
- [`ui\nk_sub9slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1430)
- [`ui\nk_sub9slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1372)
- [`ui\nk_sub9slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L3793)
- [`ui\nk_subimage_handle`](../../docs/core_catalog/bindings/ui.lm2#L1412)
- [`ui\nk_subimage_id`](../../docs/core_catalog/bindings/ui.lm2#L1386)
- [`ui\nk_subimage_ptr`](../../docs/core_catalog/bindings/ui.lm2#L3658)

### Цвета и преобразования

Цветовые операции задают компоненты и преобразуют их между поддерживаемыми представлениями.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`list`), `rect`, `arg1` (`b`), `arg2` (`rect`) | Список рисования/буфер команд и прямоугольник для градиентной заливки. |
| `left`, `top`, `right`, `bottom` | Четыре цвета вершин: left — верхняя левая, top — верхняя правая, right — нижняя правая, bottom — нижняя левая. Между ними цвет интерполируется. |

- [`ui\nk_draw_list_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L3090)
- [`ui\nk_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L3075)

### Линии и обводка

Операции задают точки контура и параметры его обводки.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`list`), `arg1` (`b`), `b` | Список пути или буфер команд, в который добавляется геометрия. |
| `center`, `radius`, `cx`, `cy` | Входные центр и радиус окружности/дуги. |
| `a_min`, `a_max` | Угловые границы дуги в радианах. В path_arc_to_fast это целые индексы готовых точек окружности. |
| `segments`, `num_segments`, `segs` | Число отрезков, которыми приближается дуга или кривая. |
| `p2`, `p3`, `p4`, `pos`, `a`, `b`, `p0`, `cp0`, `cp1`, `p1`, `rect`, `c`, `arg2` (`r`), `arg2` (`rect`) | Входные точки, управляющие точки кривой или прямоугольник. У path_curve_to текущая точка пути служит началом, p2/p3 — управляющие точки, p4 — конец. |
| `arg2` (`ax`), `arg3` (`ay`), `arg4` (`ctrl0x`), `arg5` (`ctrl0y`), `arg6` (`ctrl1x`), `arg7` (`ctrl1y`), `arg8` (`bx`), `arg9` (`by`), `x0`, `y0`, `x1`, `y1`, `arg2` (`x0`), `arg3` (`y0`), `arg4` (`x1`), `arg5` (`y1`), `arg6` (`x2`), `arg7` (`y2`) | Скалярная запись координат вершин, концов линии и двух управляющих точек кривой. |
| `pnts` (`points`), `cnt` (`points_count`), `points`, `point_count` | Массив точек и их число; float-массив хранит последовательные пары x/y. |
| `arg2` (`color`), `rounding`, `closed`, `thickness`, `arg4` (`col`), `arg6` (`col`), `arg4` (`color`), `arg5` (`closed`), `arg7` (`aliasing`), `arg3` (`col`), `arg5` (`col`), `arg7` (`c`), `line_thickness`, `arg8` (`c`), `arg4` (`c`), `arg11` (`col`), `col`, `arg5` (`c`), `line_thichness` (`line_thickness`), `arg9` (`c`) | Цвет, толщина обводки, радиус скругления, замыкание контура и сглаживание. Line_thichness — написание поля у stroke_triangle. |
| `arg1` (`ctx`), `title`, `align`, `arg4` (`underline`) | Ссылки label получают контекст, подпись, выравнивание и вид подчёркивания. |

- [`ui\nk_draw_list_path_arc_to`](../../docs/core_catalog/bindings/ui.lm2#L2909)
- [`ui\nk_draw_list_path_arc_to_fast`](../../docs/core_catalog/bindings/ui.lm2#L3012)
- [`ui\nk_draw_list_path_clear`](../../docs/core_catalog/bindings/ui.lm2#L5886)
- [`ui\nk_draw_list_path_curve_to`](../../docs/core_catalog/bindings/ui.lm2#L3195)
- [`ui\nk_draw_list_path_fill`](../../docs/core_catalog/bindings/ui.lm2#L2702)
- [`ui\nk_draw_list_path_line_to`](../../docs/core_catalog/bindings/ui.lm2#L2765)
- [`ui\nk_draw_list_path_rect_to`](../../docs/core_catalog/bindings/ui.lm2#L3353)
- [`ui\nk_draw_list_path_stroke`](../../docs/core_catalog/bindings/ui.lm2#L3506)
- [`ui\nk_draw_list_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L2940)
- [`ui\nk_draw_list_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L3030)
- [`ui\nk_draw_list_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L3339)
- [`ui\nk_draw_list_stroke_poly_line`](../../docs/core_catalog/bindings/ui.lm2#L5633)
- [`ui\nk_draw_list_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L3286)
- [`ui\nk_draw_list_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L3396)
- [`ui\nk_fill_arc`](../../docs/core_catalog/bindings/ui.lm2#L1645)
- [`ui\nk_link_label_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L4882)
- [`ui\nk_link_label_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L4887)
- [`ui\nk_link_label_underline`](../../docs/core_catalog/bindings/ui.lm2#L5362)
- [`ui\nk_stroke_arc`](../../docs/core_catalog/bindings/ui.lm2#L1590)
- [`ui\nk_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L2954)
- [`ui\nk_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L1628)
- [`ui\nk_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L1661)
- [`ui\nk_stroke_polygon`](../../docs/core_catalog/bindings/ui.lm2#L4082)
- [`ui\nk_stroke_polyline`](../../docs/core_catalog/bindings/ui.lm2#L4096)
- [`ui\nk_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L2924)
- [`ui\nk_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L1572)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
