# Терминал

Терминал — библиотеки Isocline и libvterm.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `cenv` | Окружение текущего дополнения. Completion_arg возвращает данные, заданные при регистрации completer. |
| `completion`, `display`, `help`, `prefix`, `completions` | Completion — вставляемый текст, display/help — подпись и пояснение. Completions — массив строк с завершающим NULL; prefix отбирает варианты или задаёт дополняемую часть. |
| `delete_before`, `delete_after` | Число байтов, удаляемых перед курсором и после него перед вставкой completion. |
| `dir_separator`, `roots`, `extensions` | Поиск файлов получает списки каталогов и расширений, разделённые точкой с запятой. Dir_separator добавляется после завершённого каталога; 0 отключает добавление. |
| `fun`, `is_word_char`, `escape_char`, `quote_chars` | Fun дополняет выделенное слово; is_word_char определяет его границы. Qword_ex дополнительно задаёт символ экранирования и кавычки для вводимого текста. |
| `cursor` | Выходная позиция курсора в байтах в исходном тексте, возвращаемом completion_input. |
| `entry`, `prompt_text` | Entry добавляется в историю; prompt_text — приглашение перед читаемой строкой. |
| `completer`, `completer_arg`, `highlighter`, `highlighter_arg` | Обработчики дополнения и подсветки для одного readline_ex с соответствующими данными. |
| `s`, `pos`, `is_token_char`, `tokens` | Входная строка и позиция токена в байтах. Is_token_char определяет допустимые символы, tokens — список проверяемых строк с завершающим NULL. |

- [`ui\terminal\ic_add_completion`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L746)
- [`ui\terminal\ic_add_completion_ex`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L759)
- [`ui\terminal\ic_add_completion_prim`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L774)
- [`ui\terminal\ic_add_completions`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L791)
- [`ui\terminal\ic_complete_filename`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L933)
- [`ui\terminal\ic_complete_qword`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L949)
- [`ui\terminal\ic_complete_qword_ex`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L964)
- [`ui\terminal\ic_complete_word`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L981)
- [`ui\terminal\ic_completion_arg`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L996)
- [`ui\terminal\ic_completion_input`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1008)
- [`ui\terminal\ic_history_add`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1240)
- [`ui\terminal\ic_history_clear`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L703)
- [`ui\terminal\ic_history_remove_last`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L708)
- [`ui\terminal\ic_match_any_token`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1305)
- [`ui\terminal\ic_readline`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1398) — Прочитать пользовательский ввод с расширенными возможностями редактирования.
- [`ui\terminal\ic_readline_ex`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1410)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `enable` | Разрешает сохранять повторяющиеся строки истории. |
| `fname`, `max_entries` | Файл истории и предел записей; fname = NULL отключает сохранение на диск, max_entries = -1 выбирает стандартный предел. |
| `delay_ms` | Задержка перед показом подсказки в миллисекундах. |

- [`ui\terminal\ic_enable_history_duplicates`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1117)
- [`ui\terminal\ic_set_hint_delay`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1452)
- [`ui\terminal\ic_set_history`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1464)

<a id="purpose-styles"></a>
## Цвета и атрибуты

Атрибуты задают цвет и оформление выводимых символов или экранных ячеек.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `enable` | Включает или выключает цветной вывод isocline. |
| `screen`, `default_fg`, `default_bg`, `state` | Экран/состояние VTerm и входные цвета текста и фона по умолчанию. |
| `index`, `col` | Индекс палитры и новое значение VTermColor для этой записи. |

- [`ui\terminal\ic_enable_color`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1069)
- [`ui\terminal\vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1258) — Установить цвета по умолчанию как `vterm_state_set_default_colors()` и сбросить цвета в экранных буферах.
- [`ui\terminal\vterm_state_set_default_colors`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1513)
- [`ui\terminal\vterm_state_set_palette_color`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1527)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Без аргументов. Закрывает область стиля, открытую ic_style_open, и восстанавливает предшествующий стиль.

- [`ui\terminal\ic_style_close`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L713)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `style_name`, `fmt`, `style` | Style_def связывает имя с описанием стиля; style_open применяет описание к области вывода, term_style — к последующему терминальному выводу. |
| `foreground`, `color` | Foreground выбирает текст или фон; color — индекс ANSI либо RGB-число 0xRRGGBB в соответствующей функции. |
| `col`, `idx`, `red`, `green`, `blue` | Color_indexed/rgb записывает VTermColor в col из индекса idx либо входных RGB-компонентов 0…255. |
| `screen`, `state` | Convert_color_to_rgb использует палитру этого screen/state и заменяет переданный col его RGB-значением. |

- [`ui\terminal\ic_style_def`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1564) — Определить или переопределить стиль.
- [`ui\terminal\ic_style_open`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1577)
- [`ui\terminal\ic_term_color_ansi`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1601)
- [`ui\terminal\ic_term_color_rgb`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1614)
- [`ui\terminal\ic_term_style`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1651)
- [`ui\terminal\vterm_color_indexed`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L662) — Создать `VTermColor` для цвета с заданным индексом палитры.
- [`ui\terminal\vterm_color_rgb`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L688) — Создать `VTermColor` для заданных компонентов RGB.
- [`ui\terminal\vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1071) — Преобразовать цвет как `vterm_state_convert_color_to_rgb()`, передав `screen` вместо `state`.
- [`ui\terminal\vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1330) — Привести цвет `col` к представлению RGB.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `a`, `b`, `attr` | Два входных цвета для сравнения либо ID атрибута для запроса типа/значения. |
| `screen`, `extent`, `pos`, `attrs` | Get_attrs_extent ищет область вокруг ячейки pos с совпадающими attrs и записывает найденный прямоугольник в extent. |
| `state`, `default_fg`, `default_bg`, `index`, `col`, `val` | State выбирает терминальное состояние; выходы получают цвета по умолчанию, цвет палитры index или значение атрибута val. |

Ic_term_get_color_bits без аргументов возвращает поддерживаемую терминалом глубину цвета.

- [`ui\terminal\ic_term_get_color_bits`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L728)
- [`ui\terminal\vterm_color_is_equal`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L675)
- [`ui\terminal\vterm_get_attr_type`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L730)
- [`ui\terminal\vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1122)
- [`ui\terminal\vterm_state_get_default_colors`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1392)
- [`ui\terminal\vterm_state_get_palette_color`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1419)
- [`ui\terminal\vterm_state_get_penattr`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1433)

<a id="purpose-text"></a>
## Текст и символы

Символьные операции различают байтовую запись, кодовую точку и свойства символа.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `len` | Char_is_* проверяет класс одного UTF-8 символа, заданного s и длиной len в байтах. |
| `s`, `pos`, `is_token_char` | Is_token ищет токен в строке s по позиции pos в байтах, используя is_token_char для определения границ. |
| `vt` | Терминал, у которого запрашивается режим UTF-8. |
| `screen`, `chars`, `len`, `rect`, `str` | Из прямоугольника screen извлекаются кодовые точки в chars либо UTF-8 в str. Len — ёмкость в элементах uint32_t для chars и в байтах для str; результат сообщает требуемую длину. Завершающий NUL не добавляется. |

- [`ui\terminal\ic_char_is_digit`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L816)
- [`ui\terminal\ic_char_is_filename_letter`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L829)
- [`ui\terminal\ic_char_is_hexdigit`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L842)
- [`ui\terminal\ic_char_is_idletter`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L855)
- [`ui\terminal\ic_char_is_letter`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L868)
- [`ui\terminal\ic_char_is_nonseparator`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L881)
- [`ui\terminal\ic_char_is_nonwhite`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L894)
- [`ui\terminal\ic_char_is_separator`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L907)
- [`ui\terminal\ic_char_is_white`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L920)
- [`ui\terminal\ic_is_token`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1266)
- [`ui\terminal\vterm_get_utf8`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L768)
- [`ui\terminal\vterm_screen_get_chars`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1163)
- [`ui\terminal\vterm_screen_get_text`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1178)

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

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `pos` | Входной UTF-8 текст и позиция в байтах. Next/prev_char возвращает позицию в байтах следующей/предыдущей кодовой точки. |
| `is_token_char`, `token` | Match_token проверяет совпадение с token, учитывая границы, заданные is_token_char. |
| `vt`, `c`, `mod` | Keyboard_unichar отправляет терминалу введённую кодовую точку c с маской модификаторов mod. |

- [`ui\terminal\ic_match_token`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1320)
- [`ui\terminal\ic_next_char`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1335)
- [`ui\terminal\ic_prev_char`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1348)
- [`ui\terminal\vterm_keyboard_unichar`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L832)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Vt выбирает терминал; is_utf8 включает или выключает UTF-8 при разборе входящего текста.

- [`ui\terminal\vterm_set_utf8`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1317)

<a id="purpose-screen"></a>
## Экран и вывод

Экранное состояние хранит ячейки и изменённые области, которые выводит приложение.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `s`, `fmt`, `varargs`, `args` | Входной текст либо формат с соответствующими значениями для вывода. |
| `vt`, `bytes`, `len`, `buffer` | Input_write читает len входных байтов терминального потока. Output_read записывает до len байтов накопленного ответа терминала в buffer. |
| `dest`, `src`, `copycell`, `user` | Входные прямоугольники назначения и источника; copycell переносит отдельные ячейки, получая user. |
| `screen` | Flush_damage передаёт накопленные изменения экрана зарегистрированному обработчику. |

- [`ui\terminal\ic_print`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1361)
- [`ui\terminal\ic_printf`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1373)
- [`ui\terminal\ic_println`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1386)
- [`ui\terminal\ic_term_flush`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L723)
- [`ui\terminal\ic_term_vwritef`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1675)
- [`ui\terminal\ic_term_write`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1688)
- [`ui\terminal\ic_term_writef`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1700)
- [`ui\terminal\ic_term_writeln`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1713)
- [`ui\terminal\ic_vprintf`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1725)
- [`ui\terminal\vterm_copy_cells`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L703)
- [`ui\terminal\vterm_input_write`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L780)
- [`ui\terminal\vterm_output_read`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L964)
- [`ui\terminal\vterm_screen_flush_damage`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1110)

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

| Аргументы | Назначение и применение |
| --- | --- |
| `vt` | Терминал для запроса занятого места, свободного места или общей ёмкости выходного буфера в байтах. |
| `screen`, `pos`, `cell` | Get_cell читает ячейку screen в позиции pos и записывает её описание в cell. |

- [`ui\terminal\vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L928)
- [`ui\terminal\vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L940)
- [`ui\terminal\vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L952)
- [`ui\terminal\vterm_screen_get_cell`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1149)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `vt` | Терминал, выходные байты которого получает обработчик. |
| `func`, `user` | Callback получает выходной буфер, его длину и user вместо накопления этих байтов для output_read. |

- [`ui\terminal\vterm_output_set_callback`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L978)

<a id="purpose-input"></a>
## Ввод и события

Поток ввода разбирается в клавиши, события и управляющие последовательности.

| Аргументы | Назначение и применение |
| --- | --- |
| `vt` | Терминал, которому передаются нажатия, движение мыши или границы вставки. |
| `key`, `mod` | Клавиша VTermKey и маска модификаторов. |
| `button`, `pressed` | Номер кнопки мыши и её новое состояние: true — нажата, false — отпущена. |
| `row`, `col` | Входная позиция мыши в строках и столбцах терминальных ячеек. |

- [`ui\terminal\vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L794)
- [`ui\terminal\vterm_keyboard_key`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L806)
- [`ui\terminal\vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L820)
- [`ui\terminal\vterm_mouse_button`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L846)
- [`ui\terminal\vterm_mouse_move`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L861)

<a id="purpose-cursor"></a>
## Курсор и перемещение

Курсор задаёт текущую позицию; операции движения учитывают размеры строки или экрана.

| Аргументы | Назначение и применение |
| --- | --- |
| `rect`, `row_delta`, `col_delta` | Rect_move обновляет прямоугольник, добавляя смещения в строках и столбцах. |
| `downward`, `rightward`, `moverect`, `eraserect`, `user` | Scroll_rect перемещает содержимое rect на заданное число строк/столбцов. Moverect переносит сохранённую область, eraserect очищает освободившуюся; оба получают user. |
| `state`, `cursorpos` | Get_cursorpos записывает текущую позицию курсора state в cursorpos. |

- [`ui\terminal\vterm_rect_move`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1057)
- [`ui\terminal\vterm_scroll_rect`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1286)
- [`ui\terminal\vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1379)

<a id="purpose-session"></a>
## Сеанс терминала и размеры

Сеанс связывает потоки, размеры экрана и callback обработки.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `henv`, `pos`, `count`, `style` | Окружение подсветки и участок input, начинающийся в позиции pos, заданной в байтах. Неотрицательный count задаёт число байтов; style — описание оформления участка. |
| `input`, `formatted` | Formatted содержит тот же текст input с добавленной разметкой стилей. После удаления разметки тексты должны совпасть. |
| `s`, `prefix` | Входная строка и проверяемый префикс; strdup создаёт копию s. |
| `cenv` | Stop_completing проверяет, достаточно ли уже найдено вариантов и следует ли завершить поиск. |
| `enable` | Включает или выключает полужирное, курсивное, обратное или подчёркнутое оформление терминала. |
| `builder`, `vt` | Builder описывает создаваемый VTerm; obtain_screen/state получает экран или состояние существующего vt. |
| `a`, `b`, `r`, `p` | Входные позиции для сравнения либо прямоугольник r и позиция p для проверки принадлежности. |
| `state`, `mask`, `frag` | State получает уведомление о фокусе или отправляет выделение. Mask выбирает вид выделения, frag содержит байты и признаки первого/последнего фрагмента. |

- [`ui\terminal\ic_async_stop`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L805)
- [`ui\terminal\ic_highlight`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1211)
- [`ui\terminal\ic_highlight_formatted`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1226)
- [`ui\terminal\ic_istarts_with`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1280)
- [`ui\terminal\ic_starts_with`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1527)
- [`ui\terminal\ic_stop_completing`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1540)
- [`ui\terminal\ic_strdup`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1552)
- [`ui\terminal\ic_term_bold`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1589)
- [`ui\terminal\ic_term_done`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L718)
- [`ui\terminal\ic_term_italic`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1627)
- [`ui\terminal\ic_term_reverse`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1639)
- [`ui\terminal\ic_term_underline`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1663)
- [`ui\terminal\vterm_build`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L650)
- [`ui\terminal\vterm_obtain_screen`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L904)
- [`ui\terminal\vterm_obtain_state`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L916)
- [`ui\terminal\vterm_pos_cmp`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1031)
- [`ui\terminal\vterm_rect_contains`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1044)
- [`ui\terminal\vterm_state_focus_in`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1343)
- [`ui\terminal\vterm_state_focus_out`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1355)
- [`ui\terminal\vterm_state_send_selection`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1472)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `enable` | Включает соответствующую настройку isocline: дополнение, подсказки, многострочный ввод, подсветку или поведение скобок. |
| `completer`, `arg`, `highlighter` | Стандартный обработчик дополнения/подсветки и данные для его вызова. |
| `brace_pairs`, `prompt_marker`, `continuation_prompt_marker` | Строка пар скобок либо маркеры основной и продолжающей строк приглашения. |
| `initial_delay_ms`, `followup_delay_ms` | Задержки чтения ESC-последовательности в миллисекундах: перед продолжением после ESC и между следующими байтами. |
| `vt`, `callbacks`, `user`, `screen`, `fallbacks`, `state` | Объект VTerm и таблица его обработчиков; fallbacks обрабатывает нераспознанные последовательности. User передаётся выбранным обработчикам. |
| `emit`, `altscreen`, `reflow`, `bold_is_highbright` | Emit включает передачу NUL обработчику парсера; altscreen разрешает альтернативный экран, reflow — переразмещение строк при изменении размера, bold_is_highbright — яркие цвета для bold. |
| `size` | VTermDamageSize выбирает степень объединения сообщений об изменениях экрана: ячейка, строка или более крупная область. |
| `buffer`, `buflen` | Рабочий буфер передачи выделения и его ёмкость в байтах. |
| `prop`, `val` | Set_termprop получает ID свойства и входное значение соответствующего типа. |

- [`ui\terminal\ic_enable_auto_tab`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1021)
- [`ui\terminal\ic_enable_beep`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1033)
- [`ui\terminal\ic_enable_brace_insertion`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1045)
- [`ui\terminal\ic_enable_brace_matching`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1057)
- [`ui\terminal\ic_enable_completion_preview`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1081)
- [`ui\terminal\ic_enable_highlight`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1093)
- [`ui\terminal\ic_enable_hint`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1105)
- [`ui\terminal\ic_enable_inline_help`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1129)
- [`ui\terminal\ic_enable_multiline`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1141)
- [`ui\terminal\ic_enable_multiline_indent`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1153)
- [`ui\terminal\ic_set_default_completer`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1426) — Установить обработчик дополнения ввода по умолчанию.
- [`ui\terminal\ic_set_default_highlighter`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1439)
- [`ui\terminal\ic_set_insertion_braces`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1477)
- [`ui\terminal\ic_set_matching_braces`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1489)
- [`ui\terminal\ic_set_prompt_marker`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1501)
- [`ui\terminal\ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1514)
- [`ui\terminal\vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1004)
- [`ui\terminal\vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1018)
- [`ui\terminal\vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1084)
- [`ui\terminal\vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1097)
- [`ui\terminal\vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1231)
- [`ui\terminal\vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1245)
- [`ui\terminal\vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1272)
- [`ui\terminal\vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1486)
- [`ui\terminal\vterm_state_set_callbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1499)
- [`ui\terminal\vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1541)
- [`ui\terminal\vterm_state_set_termprop`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1557)
- [`ui\terminal\vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1571)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

P — память, выделенная isocline, для ic_free. Vt — терминал VTerm для vterm_free.

- [`ui\terminal\ic_free`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1165)
- [`ui\terminal\vterm_free`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L718)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `cenv` | Окружение дополнения; Has_completions сообщает, добавлены ли варианты. |
| `major`, `minor` | Версия заголовков libvterm, совместимость которой проверяется с подключённой библиотекой. |
| `prop` | ID свойства VTerm, тип значения которого запрашивается. |
| `vt`, `screen`, `state` | Объект для запроса размеров, данных обработчика или описания строки. |
| `rowsp`, `colsp`, `rows`, `cols` | Get_size записывает число строк/столбцов через rowsp/colsp; set_size принимает новые размеры rows/cols. |
| `pos`, `row` | Позиция ячейки для is_eol либо индекс строки для get_lineinfo. |

- [`ui\terminal\ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1177)
- [`ui\terminal\ic_get_prompt_marker`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1188)
- [`ui\terminal\ic_has_completions`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1199)
- [`ui\terminal\vterm_check_version`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L640)
- [`ui\terminal\vterm_get_prop_type`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L742)
- [`ui\terminal\vterm_get_size`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L754)
- [`ui\terminal\vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L992)
- [`ui\terminal\vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1137)
- [`ui\terminal\vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1193)
- [`ui\terminal\vterm_screen_is_eol`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1205)
- [`ui\terminal\vterm_set_size`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1303)
- [`ui\terminal\vterm_state_get_cbdata`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1367)
- [`ui\terminal\vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1406)
- [`ui\terminal\vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1447)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `_malloc`, `_realloc`, `_free` | Функции пользовательского средства выделения памяти isocline. |
| `sz` | Требуемый размер выделяемой памяти в байтах. |
| `rows`, `cols`, `funcs`, `allocdata` | Размер нового терминала в строках/столбцах; funcs и allocdata задают его пользовательское средство выделения памяти. |
| `screen`, `hard`, `state` | Объект для reset; ненулевой hard выбирает полный сброс, нулевой — мягкий. |

Ic_term_init/reset вызываются без аргументов и подготавливают/сбрасывают оформление терминала.

- [`ui\terminal\ic_init_custom_alloc`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1252)
- [`ui\terminal\ic_malloc`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1293)
- [`ui\terminal\ic_term_init`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L734)
- [`ui\terminal\ic_term_reset`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L739)
- [`ui\terminal\vterm_new`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L876)
- [`ui\terminal\vterm_new_with_allocator`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L889)
- [`ui\terminal\vterm_screen_reset`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1218)
- [`ui\terminal\vterm_state_reset`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1459)

[Все группы операторов](../operators.ru.md)
