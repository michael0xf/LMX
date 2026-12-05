# Терминал

Терминал — библиотеки Isocline и libvterm.

[Все группы операторов](../operators.ru.md)

Группа: `ui\terminal`.

Терминал объединяет поток байтов, экранные ячейки и события клавиатуры. Редактор строки добавляет историю и completion; эмулятор терминала разбирает входной поток и сообщает об изменениях экрана через callback.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libvterm | [Справка](../../docs/core_catalog/bindings/systems_libvterm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_libvterm.lm3) | Парсер виртуального терминала обрабатывает байтовые последовательности без реального окна терминала. |
| Isocline | [Справка](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3) | Интерактивное редактирование строк и компактные предикаты символов для дополнения и синтаксической классификации. |

## Содержание

- [Редактирование строки, подсказки и история](#purpose-completion)
- [Цвета и атрибуты](#purpose-styles)
- [Текст и символы](#purpose-text)
- [Экран и вывод](#purpose-screen)
- [Ввод и события](#purpose-input)
- [Курсор и перемещение](#purpose-cursor)
- [Сеанс терминала и размеры](#purpose-session)

<a id="purpose-completion"></a>
## Редактирование строки, подсказки и история

Редактор удерживает текущую строку и историю; completion предлагает продолжения ввода.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\terminal\ic_add_completion`
- `ui\terminal\ic_add_completion_ex`
- `ui\terminal\ic_add_completion_prim`
- `ui\terminal\ic_add_completions`
- `ui\terminal\ic_complete_filename`
- `ui\terminal\ic_complete_qword`
- `ui\terminal\ic_complete_qword_ex`
- `ui\terminal\ic_complete_word`
- `ui\terminal\ic_completion_arg`
- `ui\terminal\ic_completion_input`
- `ui\terminal\ic_history_add`
- `ui\terminal\ic_history_clear`
- `ui\terminal\ic_history_remove_last`
- `ui\terminal\ic_match_any_token`
- `ui\terminal\ic_readline` — Прочитать пользовательский ввод с расширенными возможностями редактирования.
- `ui\terminal\ic_readline_ex`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\terminal\ic_enable_history_duplicates`
- `ui\terminal\ic_set_hint_delay`
- `ui\terminal\ic_set_history`

<a id="purpose-styles"></a>
## Цвета и атрибуты

Атрибуты задают цвет и оформление выводимых символов или экранных ячеек.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\terminal\ic_enable_color`
- `ui\terminal\vterm_screen_set_default_colors` — Установить цвета по умолчанию как `vterm_state_set_default_colors()` и сбросить цвета в экранных буферах.
- `ui\terminal\vterm_state_set_default_colors`
- `ui\terminal\vterm_state_set_palette_color`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `ui\terminal\ic_style_close`

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\terminal\ic_style_def` — Определить или переопределить стиль.
- `ui\terminal\ic_style_open`
- `ui\terminal\ic_term_color_ansi`
- `ui\terminal\ic_term_color_rgb`
- `ui\terminal\ic_term_style`
- `ui\terminal\vterm_color_indexed` — Создать `VTermColor` для цвета с заданным индексом палитры.
- `ui\terminal\vterm_color_rgb` — Создать `VTermColor` для заданных компонентов RGB.
- `ui\terminal\vterm_screen_convert_color_to_rgb` — Преобразовать цвет как `vterm_state_convert_color_to_rgb()`, передав `screen` вместо `state`.
- `ui\terminal\vterm_state_convert_color_to_rgb` — Привести цвет `col` к представлению RGB.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\terminal\ic_term_get_color_bits`
- `ui\terminal\vterm_color_is_equal`
- `ui\terminal\vterm_get_attr_type`
- `ui\terminal\vterm_screen_get_attrs_extent`
- `ui\terminal\vterm_state_get_default_colors`
- `ui\terminal\vterm_state_get_palette_color`
- `ui\terminal\vterm_state_get_penattr`

<a id="purpose-text"></a>
## Текст и символы

Символьные операции различают байтовую запись, кодовую точку и свойства символа.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\terminal\ic_char_is_digit`
- `ui\terminal\ic_char_is_filename_letter`
- `ui\terminal\ic_char_is_hexdigit`
- `ui\terminal\ic_char_is_idletter`
- `ui\terminal\ic_char_is_letter`
- `ui\terminal\ic_char_is_nonseparator`
- `ui\terminal\ic_char_is_nonwhite`
- `ui\terminal\ic_char_is_separator`
- `ui\terminal\ic_char_is_white`
- `ui\terminal\ic_is_token`
- `ui\terminal\vterm_get_utf8`
- `ui\terminal\vterm_screen_get_chars`
- `ui\terminal\vterm_screen_get_text`

<a id="example-capi_431c8368cb0a34c1"></a>
#### Пример: `ui\terminal\ic_char_is_digit`

Распознавание однобайтового символа 7 как ASCII-цифры.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_isocline\capi_431c8368cb0a34c1(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_s` | Доступный для чтения односимвольный байтовый диапазон, начинающийся ASCII-символом `7`. |
| `arg_len` | `1` — Длина символьного диапазона в байтах. |

Условия примера:

- Предикат ожидает ровно один байт для класса ASCII-цифр; это не общий запрос числовой категории Unicode.
- Вход заимствуется только на этот вызов. Инициализация терминала и чтение строки не требуются.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx#L66)


### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\terminal\ic_match_token`
- `ui\terminal\ic_next_char`
- `ui\terminal\ic_prev_char`
- `ui\terminal\vterm_keyboard_unichar`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\terminal\vterm_set_utf8`

<a id="purpose-screen"></a>
## Экран и вывод

Экранное состояние хранит ячейки и изменённые области, которые выводит приложение.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\terminal\ic_print`
- `ui\terminal\ic_printf`
- `ui\terminal\ic_println`
- `ui\terminal\ic_term_flush`
- `ui\terminal\ic_term_vwritef`
- `ui\terminal\ic_term_write`
- `ui\terminal\ic_term_writef`
- `ui\terminal\ic_term_writeln`
- `ui\terminal\ic_vprintf`
- `ui\terminal\vterm_copy_cells`
- `ui\terminal\vterm_input_write`
- `ui\terminal\vterm_output_read`
- `ui\terminal\vterm_screen_flush_damage`

<a id="example-capi_1c04d5e5b12cc7e6"></a>
#### Пример: `ui\terminal\vterm_input_write`

Передача трёх ASCII-байтов ABC новому виртуальному терминалу 2 × 4 и проверка обработки всех трёх байтов.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_libvterm\capi_1c04d5e5b12cc7e6(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_vt` | Корректный `VTerm` с двумя строками и четырьмя столбцами. Его состояние получено и полностью сброшено, поэтому курсор начинается в строке 0, столбце 0. |
| `arg_bytes` | Доступный для чтения буфер с байтами `A`, `B`, `C`. |
| `arg_len` | `3` — Число входных байтов. |

Условия примера:

- Все установленные callback парсера и состояния завершаются синхронно и потребляют переданный текст. Пример может использовать обычный слой состояния библиотеки.
- Пример владеет `VTerm` и освобождает его через `vterm_free`. Входной буфер заимствуется только на время вызова.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/systems_libvterm.help.lmx#L58) · [Тест на LMX](../../docs/core_catalog/bindings/systems_libvterm.help.lmx#L85)


### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\terminal\vterm_output_get_buffer_current`
- `ui\terminal\vterm_output_get_buffer_remaining`
- `ui\terminal\vterm_output_get_buffer_size`
- `ui\terminal\vterm_screen_get_cell`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\terminal\vterm_output_set_callback`

<a id="purpose-input"></a>
## Ввод и события

Поток ввода разбирается в клавиши, события и управляющие последовательности.

- `ui\terminal\vterm_keyboard_end_paste`
- `ui\terminal\vterm_keyboard_key`
- `ui\terminal\vterm_keyboard_start_paste`
- `ui\terminal\vterm_mouse_button`
- `ui\terminal\vterm_mouse_move`

<a id="purpose-cursor"></a>
## Курсор и перемещение

Курсор задаёт текущую позицию; операции движения учитывают размеры строки или экрана.

- `ui\terminal\vterm_rect_move`
- `ui\terminal\vterm_scroll_rect`
- `ui\terminal\vterm_state_get_cursorpos`

<a id="purpose-session"></a>
## Сеанс терминала и размеры

Сеанс связывает потоки, размеры экрана и callback обработки.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\terminal\ic_async_stop`
- `ui\terminal\ic_highlight`
- `ui\terminal\ic_highlight_formatted`
- `ui\terminal\ic_istarts_with`
- `ui\terminal\ic_starts_with`
- `ui\terminal\ic_stop_completing`
- `ui\terminal\ic_strdup`
- `ui\terminal\ic_term_bold`
- `ui\terminal\ic_term_done`
- `ui\terminal\ic_term_italic`
- `ui\terminal\ic_term_reverse`
- `ui\terminal\ic_term_underline`
- `ui\terminal\vterm_build`
- `ui\terminal\vterm_obtain_screen`
- `ui\terminal\vterm_obtain_state`
- `ui\terminal\vterm_pos_cmp`
- `ui\terminal\vterm_rect_contains`
- `ui\terminal\vterm_state_focus_in`
- `ui\terminal\vterm_state_focus_out`
- `ui\terminal\vterm_state_send_selection`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\terminal\ic_enable_auto_tab`
- `ui\terminal\ic_enable_beep`
- `ui\terminal\ic_enable_brace_insertion`
- `ui\terminal\ic_enable_brace_matching`
- `ui\terminal\ic_enable_completion_preview`
- `ui\terminal\ic_enable_highlight`
- `ui\terminal\ic_enable_hint`
- `ui\terminal\ic_enable_inline_help`
- `ui\terminal\ic_enable_multiline`
- `ui\terminal\ic_enable_multiline_indent`
- `ui\terminal\ic_set_default_completer` — Установить обработчик дополнения ввода по умолчанию.
- `ui\terminal\ic_set_default_highlighter`
- `ui\terminal\ic_set_insertion_braces`
- `ui\terminal\ic_set_matching_braces`
- `ui\terminal\ic_set_prompt_marker`
- `ui\terminal\ic_set_tty_esc_delay`
- `ui\terminal\vterm_parser_set_callbacks`
- `ui\terminal\vterm_parser_set_emit_nul`
- `ui\terminal\vterm_screen_enable_altscreen`
- `ui\terminal\vterm_screen_enable_reflow`
- `ui\terminal\vterm_screen_set_callbacks`
- `ui\terminal\vterm_screen_set_damage_merge`
- `ui\terminal\vterm_screen_set_unrecognised_fallbacks`
- `ui\terminal\vterm_state_set_bold_highbright`
- `ui\terminal\vterm_state_set_callbacks`
- `ui\terminal\vterm_state_set_selection_callbacks`
- `ui\terminal\vterm_state_set_termprop`
- `ui\terminal\vterm_state_set_unrecognised_fallbacks`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `ui\terminal\ic_free`
- `ui\terminal\vterm_free`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\terminal\ic_get_continuation_prompt_marker`
- `ui\terminal\ic_get_prompt_marker`
- `ui\terminal\ic_has_completions`
- `ui\terminal\vterm_check_version`
- `ui\terminal\vterm_get_prop_type`
- `ui\terminal\vterm_get_size`
- `ui\terminal\vterm_parser_get_cbdata`
- `ui\terminal\vterm_screen_get_cbdata`
- `ui\terminal\vterm_screen_get_unrecognised_fbdata`
- `ui\terminal\vterm_screen_is_eol`
- `ui\terminal\vterm_set_size`
- `ui\terminal\vterm_state_get_cbdata`
- `ui\terminal\vterm_state_get_lineinfo`
- `ui\terminal\vterm_state_get_unrecognised_fbdata`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `ui\terminal\ic_init_custom_alloc`
- `ui\terminal\ic_malloc`
- `ui\terminal\ic_term_init`
- `ui\terminal\ic_term_reset`
- `ui\terminal\vterm_new`
- `ui\terminal\vterm_new_with_allocator`
- `ui\terminal\vterm_screen_reset`
- `ui\terminal\vterm_state_reset`

[Все группы операторов](../operators.ru.md)
