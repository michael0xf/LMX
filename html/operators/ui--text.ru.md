# Текст, шрифты и редактирование

Текст, шрифты и редактирование — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Вывод текста использует выбранный шрифт и его метрики, а редактирование хранит ещё позицию курсора, выделение и историю изменений. UTF-8-функции переводят байты в символы и обратно; измерение текста определяет место для его вывода.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L1164) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

<a id="purpose-text"></a>
## Текст, шрифты и редактирование

### Редактирование и выделение

Состояние редактора удерживает текст, позицию курсора, выделение и действия изменения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, в который передаётся текстовый ввод или в котором размещается редактор. |
| `text`, `regexp` | Mu_input_text получает входной текст; nk_strfilter сопоставляет text с шаблоном regexp. |
| `buf`, `bufsz`, `opt`, `id`, `r` | Microui читает и обновляет buf ёмкостью bufsz байтов; id/r задают редактор и его прямоугольник, opt — параметры. |
| `arg2` (`flags`), `arg3` (`edit`), `arg4` (`filter`), `flags`, `arg6` (`filter`), `arg5` (`filter`) | Flags задаёт режим редактора; filter допускает или отклоняет вводимые кодовые точки. Edit — сохраняемое состояние редактора. |
| `buffer` (`memory`), `len`, `max`, `buffer` | Edit_string читает и обновляет текстовый буфер: len — текущая длина в байтах через указатель, max — ёмкость. Zero_terminated использует завершающий NUL вместо отдельного len. |
| `arg1` (`box`), `unicode` | Filter-функции читают состояние редактора box и проверяемую кодовую точку unicode. |
| `arg1` (`state`), `arg2` (`alloc`), `size`, `memory` | State хранит текст, выделение и историю отмены изменений. Init получает средство выделения памяти и начальную ёмкость size в байтах; init_fixed использует внешнюю memory этой ёмкости. |
| `where`, `len` | Textedit_delete удаляет len кодовых точек начиная с позиции where. |
| `arg2` (`ctext`), `len` | Paste заменяет выделение текстом ctext. В поставляемой реализации len используется и как число байтов при nk_utf_len, и как число кодовых точек при вставке; для ASCII эти величины совпадают. Для произвольного UTF-8 эту функцию нельзя считать имеющей согласованный договор длины. |
| `arg2` (`text`), `total_len` | Textedit_text принимает UTF-8 текст длиной total_len байтов и пропускает его через установленный фильтр. |

- [`ui\mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L603)
- [`ui\mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L311)
- [`ui\mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L340)
- [`ui\nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L3701)
- [`ui\nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L3547)
- [`ui\nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L3761)
- [`ui\nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L3630)
- [`ui\nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L5891)
- [`ui\nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L3569)
- [`ui\nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L3574)
- [`ui\nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L3579)
- [`ui\nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L3584)
- [`ui\nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L3589)
- [`ui\nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L3594)
- [`ui\nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L3599)
- [`ui\nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L6751)
- [`ui\nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L6091)
- [`ui\nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L1855)
- [`ui\nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L6096)
- [`ui\nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L6101)
- [`ui\nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L4843)
- [`ui\nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6106)
- [`ui\nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L4865)
- [`ui\nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L4014)
- [`ui\nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L6111)
- [`ui\nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L6116)
- [`ui\nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L4026)
- [`ui\nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L6121)

### Подписи и вывод текста

Текст передаётся вместе с областью вывода и выбранным оформлением.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, в котором выводится подпись, текст или ссылка. |
| `text`, `arg2` (`str`), `title`, `len`, `arg3` (`len`) | Входной текст. Label-формы читают строку до NUL; text-формы получают явную длину len в байтах. |
| `align` (`alignment`), `align`, `arg4` (`color`), `arg3` (`color`), `arg2` (`flags`), `arg2` (`color`), `arg2` (`style`), `arg5` (`color`), `arg4` (`alignment`) | Выравнивание, цвет либо описание стиля ссылки задают её внешний вид. Wrap переносит текст по доступной ширине. |
| `arg3` (`fmt`), `arg4` (`args`), `arg4` (`fmt`), `arg5` (`args`), `arg2` (`fmt`), `arg3` (`args`) | V-формы форматирования получают строку fmt и готовый список аргументов args. |
| `arg1`, `arg2`, `arg3`, `varargs` | Nk_labelf: arg1 — контекст, arg2 — выравнивание, arg3 — формат; varargs содержит значения для него. |
| `arg1`, `arg2`, `arg3`, `arg4`, `varargs` | Nk_labelf_colored: arg1 — контекст, arg2 — выравнивание, arg3 — цвет, arg4 — формат, varargs — значения. |
| `arg1`, `arg2`, `arg3`, `varargs` | Nk_labelf_colored_wrap: arg1 — контекст, arg2 — цвет, arg3 — формат, varargs — значения. |
| `arg1`, `arg2`, `varargs` | Nk_labelf_wrap: arg1 — контекст, arg2 — формат, varargs — значения. |

- [`ui\mu_label`](../../docs/core_catalog/bindings/ui.lm2#L608)
- [`ui\mu_text`](../../docs/core_catalog/bindings/ui.lm2#L613)
- [`ui\nk_label`](../../docs/core_catalog/bindings/ui.lm2#L4792)
- [`ui\nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L5151)
- [`ui\nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4660)
- [`ui\nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6227)
- [`ui\nk_labelf`](../../docs/core_catalog/bindings/ui.lm2#L3775)
- [`ui\nk_labelf_colored`](../../docs/core_catalog/bindings/ui.lm2#L3730)
- [`ui\nk_labelf_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3380)
- [`ui\nk_labelf_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3844)
- [`ui\nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L3672)
- [`ui\nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L3745)
- [`ui\nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3059)
- [`ui\nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4940)
- [`ui\nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L4877)
- [`ui\nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L5177)
- [`ui\nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5094)
- [`ui\nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L4544)
- [`ui\nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L4398)
- [`ui\nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5316)
- [`ui\nk_text`](../../docs/core_catalog/bindings/ui.lm2#L4531)
- [`ui\nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L4384)
- [`ui\nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3997)
- [`ui\nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L4442)

### Кнопки и переключатели

Кнопка сообщает об активации, а переключатель редактирует состояние выбора.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст текущего интерфейса. |
| `title`, `len`, `arg2` (`label`), `arg2` (`text`), `arg3` (`len`), `label`, `text`, `arg2` (`str`) | Текст кнопки/переключателя; text-формы получают len байтов, label-формы — строку до NUL. |
| `arg2` (`style`), `widget_alignment`, `text_alignment`, `align` | Описание стиля и отдельное выравнивание элемента и его подписи. |
| `flags`, `value`, `active`, `active` (`is_active`), `is_active` | Check/option/select принимает текущее состояние значением и возвращает результат. Checkbox/radio/selectable получает указатель и обновляет состояние на месте. У *_flags flags — набор флагов, value — изменяемая маска. |

- [`ui\nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L6398)
- [`ui\nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6323)
- [`ui\nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L4055)
- [`ui\nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L4913)
- [`ui\nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L5647)
- [`ui\nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4588)
- [`ui\nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L4770)
- [`ui\nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L4482)
- [`ui\nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4254)
- [`ui\nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4927)
- [`ui\nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4331)
- [`ui\nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L6284)
- [`ui\nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L5000)
- [`ui\nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L4568)
- [`ui\nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4364)
- [`ui\nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L4775)
- [`ui\nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L5516)
- [`ui\nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L4487)
- [`ui\nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4269)
- [`ui\nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L6289)
- [`ui\nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L5005)
- [`ui\nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L4573)
- [`ui\nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4369)
- [`ui\nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L5245)
- [`ui\nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L4223)
- [`ui\nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L5530)
- [`ui\nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L4284)

### Меню, popup и списки

Контейнер открывает область выбора и связывает её с текущим элементом интерфейса.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`) | Контекст меню, списка или всплывающей области. |
| `selected`, `arg3` (`len`), `arg2` (`label`), `arg2` (`text`), `title`, `title_len` (`len`), `arg2` (`title`) | Подпись выбранного значения либо пункта. Text-формы получают её длину в байтах. |
| `items_separated_by_zeros`, `selected`, `count` | Входные строки разделены NUL, count задаёт число пунктов. Combo_string получает выбранный индекс значением и возвращает новый; combobox_string обновляет selected через указатель. |
| `size`, `item_height`, `arg3` (`size`) | Высота строки и размер раскрываемого списка/меню. |
| `alignment` (`align`), `arg2` (`flags`), `trigger_bounds`, `align`, `align` (`alignment`) | Align задаёт выравнивание текста. Contextual_begin получает flags и прямоугольник trigger_bounds, в котором открывается контекстное меню. |

- [`ui\nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4721)
- [`ui\nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4468)
- [`ui\nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4804)
- [`ui\nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L4518)
- [`ui\nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L4144)
- [`ui\nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L5348)
- [`ui\nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L3644)
- [`ui\nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L5871)
- [`ui\nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L5876)
- [`ui\nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4787)
- [`ui\nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L4500)
- [`ui\nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L5164)
- [`ui\nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4412)
- [`ui\nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4809)
- [`ui\nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L4505)

### Шрифты и их метрики

Шрифт задаёт изображение и размеры глифов, используемые при размещении текста.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`atlas`), `atlas` | Сохраняемый atlas: init → begin → add → bake → end; cleanup освобождает временные данные, clear — ресурсы atlas. |
| `arg2` (`alloc`), `persistent` (`permanent`), `transient` (`temporary`) | Общее средство выделения памяти либо отдельные средства для постоянных и временных данных atlas. |
| `arg2` (`config`), `height`, `arg5` (`config`), `config`, `height` (`pixel_height`), `arg3` (`config`), `arg4` (`config`), `pixel_height` | Конфигурация шрифта и высота глифов в пикселях при добавлении. |
| `memory` (`compressed_data`), `size` (`compressed_size`), `data` (`data_base85`), `file_path`, `memory`, `size` | Входные данные шрифта и размер в байтах, Base85-строка либо путь к файлу. |
| `width`, `height`, `arg4` (`fmt`) | Bake возвращает пиксели atlas и записывает width/height через выходные указатели; fmt выбирает формат пикселей. |
| `tex` (`texture`), `arg3` (`tex_null`) | End получает handle загруженной текстуры; tex_null принимает описание белого пикселя для отрисовки примитивов. |
| `arg1` (`font`), `unicode`, `arg2` (`font`) | Find_glyph ищет кодовую точку unicode в font. Style_set/push_font получает описание шрифта интерфейса. |
| `arg1` (`ctx`), `arg2` (`glyph`) | Контекст для выбора шрифта или ввода одного UTF-8 глифа glyph. |

- [`ui\nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L6212)
- [`ui\nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L5574)
- [`ui\nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L3956)
- [`ui\nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L1727)
- [`ui\nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L3969)
- [`ui\nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L5588)
- [`ui\nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L5501)
- [`ui\nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L5896)
- [`ui\nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L6408)
- [`ui\nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L5901)
- [`ui\nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L3831)
- [`ui\nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L6217)
- [`ui\nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6387)
- [`ui\nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L5906)
- [`ui\nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L5657)
- [`ui\nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1200)
- [`ui\nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L5662)
- [`ui\nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L5667) — Диапазоны кодовых точек глифов для отдельных языков.
- [`ui\nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L3604)
- [`ui\nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L5672)
- [`ui\nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L3531) — Преобразовать закодированный символ Unicode в UTF-8 и добавить во внутренний текстовый буфер.
- [`ui\nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L6071)
- [`ui\nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L6257)
- [`ui\nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L6262)

### Текстовые буферы и преобразования

Буфер удерживает изменяемый текст; операции вставляют, удаляют и читают его части.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`s`), `arg1` (`str`) | Сохраняемый объект nk_str для изменения, чтения или освобождения. |
| `arg2` (`alloc`), `size`, `memory` | Init получает средство выделения памяти и начальную ёмкость в байтах; init_fixed использует переданную memory на size байтов. |
| `arg2` (`str`), `arg3` (`len`), `arg3` (`str`), `arg4` (`len`), `arg3` (`text`) | Append_text_char и insert_at_char читают len байтов входного текста; str-формы читают строку до NUL. Insert_text_char использует len как число кодовых точек UTF-8. |
| `pos`, `len` | At_char/insert_at_char/delete_chars адресуют байты; remove_chars удаляет len байтов с конца. Insert_text_char/insert_str_char выбирает pos по кодовым точкам. |
| `pos`, `unicode`, `len` | At_const выбирает кодовую точку по pos и записывает её в unicode, а длину UTF-8 последовательности в байтах — в len. |
| `s1`, `s2`, `n` | Входные строки для сравнения без учёта регистра; n ограничивает число сравниваемых байтов. |
| `str`, `pattern`, `out_score`, `txt`, `txt_len` | Входной текст и шаблон нечёткого поиска; txt_len задаёт байты текста, out_score принимает оценку совпадения. |
| `str`, `endptr` | Входная числовая строка; endptr принимает адрес первого нераспознанного символа. Strlen возвращает длину входной строки в байтах. |

Nk_str_len возвращает число кодовых точек, nk_str_len_char — число байтов.

- [`ui\nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L6232)
- [`ui\nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L3982)
- [`ui\nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L1804)
- [`ui\nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L1809)
- [`ui\nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2013)
- [`ui\nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L6011)
- [`ui\nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L1838)
- [`ui\nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L6016)
- [`ui\nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L6021)
- [`ui\nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L6026)
- [`ui\nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L4838)
- [`ui\nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6031)
- [`ui\nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L4860)
- [`ui\nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L1947)
- [`ui\nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L1923)
- [`ui\nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L1957)
- [`ui\nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L6036)
- [`ui\nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L6041)
- [`ui\nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L1793)
- [`ui\nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L6697)
- [`ui\nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L4067)
- [`ui\nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L6707)
- [`ui\nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L6740)
- [`ui\nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L2031)
- [`ui\nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L6718)
- [`ui\nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L6723)
- [`ui\nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L6728)

<a id="example-capi_de420af4d5515780"></a>
#### Пример: `ui\nk_strlen`

Измерение ASCII-строки LMX: 3 байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ui\nuklear\prepared\nk_strlen(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `str` | ASCII-строка `"LMX"` с завершающим NUL. |

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx#L61)


### UTF-8 и символы

Кодирование и декодирование связывают последовательность байтов с кодовой точкой символа.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`str`), `arg1` (`s`), `str` | Сохраняемый объект nk_str, содержащий UTF-8 текст. |
| `arg2` (`runes`), `arg2` (`text`), `arg3` (`cstr`), `arg3` (`runes`), `arg3` (`text`) | Входной UTF-8 текст либо массив кодовых точек nk_rune. Str-формы завершаются нулём. |
| `arg3` (`len`), `pos`, `len`, `arg4` (`len`) | Позиции и длины операций *_runes и *_text_utf8 считаются в кодовых точках. Исключение insert_at_rune: pos — кодовые точки, len вставляемого cstr — байты. |
| `pos`, `unicode`, `len` | At_rune выбирает кодовую точку по pos, записывает unicode и её длину в байтах через len. |
| `buffer`, `length`, `index`, `unicode`, `len` | Utf_at читает buffer длиной length байтов; index выбирает кодовую точку, выходы unicode/len получают её значение и число байтов. |
| `arg1` (`c`), `arg2` (`u`), `arg3` (`clen`), `arg1` (`u`), `arg2` (`c`) | Utf_decode читает до clen байтов c и записывает кодовую точку u; utf_encode получает u значением и записывает UTF-8 в c ёмкостью clen байтов. |
| `arg1` (`str`), `byte_len` (`len`) | Utf_len читает byte_len байтов входного UTF-8 текста и возвращает число кодовых точек. |

- [`ui\nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L6237)
- [`ui\nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L6242)
- [`ui\nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L3987)
- [`ui\nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L3992)
- [`ui\nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L2018)
- [`ui\nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L1843)
- [`ui\nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L1952)
- [`ui\nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L1928)
- [`ui\nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L1933)
- [`ui\nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L1962)
- [`ui\nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L1967)
- [`ui\nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L1825)
- [`ui\nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L1814)
- [`ui\nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1897)
- [`ui\nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L4002)
- [`ui\nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L1443)
- [`ui\nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1771)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
