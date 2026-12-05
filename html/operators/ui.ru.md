# Пользовательский интерфейс

Пользовательский интерфейс — библиотеки microui, Nuklear, SDL 3 и tinyfiledialogs.

[Все группы операторов](../operators.ru.md)

Группа: `ui`.

Интерфейс собирается из окон, размещения и элементов управления. В каждом кадре передают события ввода, строят нужные элементы и получают команды рисования; диалоги и буфер обмена связывают интерфейс с окружением пользователя.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| tinyfiledialogs | [Справка](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3) | Системные диалоги сообщений, выбора файла, папки и цвета. |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_microui.lm3) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Связанные группы

- [Терминал](ui-terminal.ru.md) — `ui\terminal`.
- [Окна](ui-window.ru.md) — `ui\window`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Размещение и размеры](ui--layout.ru.md) | 57 |
| [Стили и цвета](ui--styles.ru.md) | 68 |
| [Текст, шрифты и редактирование](ui--text.ru.md) | 162 |
| [Элементы управления](ui--widgets.ru.md) | 84 |
| [Рисование и draw lists](ui--drawing.ru.md) | 154 |

## Содержание

- [Контексты, буферы и диагностика](#purpose-resources)
- [Окна, popup и фокус](#purpose-windows)
- [Мышь, клавиатура и ввод](#purpose-input)
- [Диалоги](#purpose-dialogs)
- [Буфер обмена](#purpose-clipboard)
- [Область уведомлений](#purpose-tray)

<a id="purpose-resources"></a>
## Контексты, буферы и диагностика

Контекст удерживает состояние кадра и рабочие буферы интерфейса.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\SDL_GetAssertionHandler` — Получить текущий обработчик assert.
- `ui\SDL_GetAssertionReport` — Получить список сработавших проверок assert.
- `ui\SDL_GetDefaultAssertionHandler`
- `ui\SDL_GetPlatform` — Получить имя платформы.
- `ui\mu_get_id`
- `ui\mu_pool_get`

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\SDL_OpenURL` — Открыть URL или URI в браузере либо подходящем внешнем приложении.
- `ui\SDL_ReportAssertion`
- `ui\mu_next_command`
- `ui\mu_pool_update`
- `ui\mu_pop_id`
- `ui\mu_push_command`
- `ui\mu_push_id`
- `ui\mu_vec2`
- `ui\nk__next` — Получить указатель на следующую команду в списке рисования.
- `ui\nk_buffer_clear`
- `ui\nk_buffer_info`
- `ui\nk_buffer_mark`
- `ui\nk_buffer_memory`
- `ui\nk_buffer_memory_const`
- `ui\nk_buffer_push`
- `ui\nk_buffer_total`
- `ui\nk_clear` — Сбросить состояние контекста в конце кадра.
- `ui\nk_convert` — Преобразовать внутренние команды рисования в команды отрисовки вершин и заполнить буферы вершин, команд и индексов.
- `ui\nk_handle_id`
- `ui\nk_handle_ptr`
- `ui\nk_murmur_hash`
- `ui\nk_vec2`
- `ui\nk_vec2i`
- `ui\nk_vec2iv`
- `ui\nk_vec2v`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `ui\SDL_ResetAssertionReport` — Очистить список сработавших проверок assert.
- `ui\mu_init`
- `ui\mu_pool_init`
- `ui\nk_buffer_init`
- `ui\nk_buffer_init_default`
- `ui\nk_buffer_init_fixed`
- `ui\nk_buffer_reset`
- `ui\nk_init`
- `ui\nk_init_custom` — Инициализировать `nk_context` двумя отдельными фиксированными или растущими буферами.
- `ui\nk_init_default`
- `ui\nk_init_fixed`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\SDL_SetAssertionHandler` — Установить обработчик assert приложения.
- `ui\nk_set_user_data` — Установить `userdata`, передаваемые каждой команде рисования.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `ui\nk_buffer_free`
- `ui\nk_free` — Освободить память контекста; при инициализации через `nk_init_fixed` освобождение не требуется.

<a id="purpose-windows"></a>
## Окна, popup и фокус

Окно или popup создаёт область интерфейса; фокус выбирает получателя ввода.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\mu_begin`
- `ui\mu_begin_popup`
- `ui\mu_begin_window_ex`
- `ui\mu_bring_to_front`
- `ui\mu_end`
- `ui\mu_end_popup`
- `ui\mu_end_window`
- `ui\mu_open_popup`
- `ui\nk__begin` — Получить итератор команд рисования, накопленных за один кадр.
- `ui\nk_begin`
- `ui\nk_begin_titled`
- `ui\nk_end`
- `ui\nk_group_begin` — Начать новую группу виджетов.
- `ui\nk_group_begin_titled` — Начать новую группу виджетов.
- `ui\nk_group_end`
- `ui\nk_input_begin` — Начать сбор ввода: сбросить текст, прокрутку, предыдущую позицию и перемещение мыши, а также переходы состояния клавиш.
- `ui\nk_input_end` — Завершить сбор ввода, сбросив состояние захвата мыши.
- `ui\nk_list_view_begin`
- `ui\nk_list_view_end`
- `ui\nk_popup_begin`
- `ui\nk_popup_end`
- `ui\nk_style_hide_cursor`
- `ui\nk_style_item_hide`
- `ui\nk_style_show_cursor`
- `ui\nk_window_collapse`
- `ui\nk_window_collapse_if`
- `ui\nk_window_find`
- `ui\nk_window_show`
- `ui\nk_window_show_if`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\mu_get_container`
- `ui\mu_get_current_container`
- `ui\nk_item_is_any_active`
- `ui\nk_window_get_content_region`
- `ui\nk_window_get_content_region_max`
- `ui\nk_window_get_content_region_min`
- `ui\nk_window_get_height`
- `ui\nk_window_get_width`
- `ui\nk_window_has_focus`
- `ui\nk_window_is_active`
- `ui\nk_window_is_any_hovered`
- `ui\nk_window_is_collapsed`
- `ui\nk_window_is_hidden`
- `ui\nk_window_is_hovered`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\mu_set_focus`
- `ui\nk_window_set_focus`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `ui\nk_popup_close`
- `ui\nk_window_close`
- `ui\nk_window_is_closed`

<a id="purpose-input"></a>
## Мышь, клавиатура и ввод

Передавайте изменения ввода в контекст интерфейса до построения зависящих от них элементов.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\mu_input_keydown`
- `ui\mu_input_keyup`
- `ui\mu_input_mousedown`
- `ui\mu_input_mousemove`
- `ui\mu_input_mouseup`
- `ui\mu_mouse_over`
- `ui\nk_input_char` — Добавить один символ ASCII во внутренний текстовый буфер.
- `ui\nk_input_key` — Передать состояние заданной клавиши.
- `ui\nk_input_motion` — Передать текущую позицию мыши.
- `ui\nk_input_mouse_clicked`
- `ui\nk_input_unicode` — Преобразовать символ Unicode в UTF-8 и добавить во внутренний текстовый буфер.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\nk_input_has_mouse_click`
- `ui\nk_input_is_key_down`
- `ui\nk_input_is_key_pressed`
- `ui\nk_input_is_key_released`
- `ui\nk_input_is_mouse_down`
- `ui\nk_input_is_mouse_moved`
- `ui\nk_input_is_mouse_pressed`
- `ui\nk_input_is_mouse_released`

<a id="purpose-dialogs"></a>
## Диалоги

Диалог получает подпись, параметры выбора и начальное значение; результат отражает сделанный пользователем выбор.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\SDL_ShowFileDialogWithProperties` — Создать и открыть файловый диалог с заданными свойствами.
- `ui\SDL_ShowMessageBox` — Создать модальное окно сообщения.
- `ui\SDL_ShowOpenFileDialog`
- `ui\SDL_ShowOpenFolderDialog`
- `ui\SDL_ShowSaveFileDialog`
- `ui\SDL_ShowSimpleMessageBox` — Показать простое модальное окно сообщения.
- `ui\tinyfd_beep`
- `ui\tinyfd_colorChooser`
- `ui\tinyfd_colorChooserW`
- `ui\tinyfd_inputBox`
- `ui\tinyfd_inputBoxW`
- `ui\tinyfd_mbcsTo16`
- `ui\tinyfd_mbcsTo8`
- `ui\tinyfd_messageBox`
- `ui\tinyfd_messageBoxW`
- `ui\tinyfd_notifyPopup`
- `ui\tinyfd_notifyPopupW`
- `ui\tinyfd_openFileDialog`
- `ui\tinyfd_openFileDialogW`
- `ui\tinyfd_saveFileDialog`
- `ui\tinyfd_saveFileDialogW`
- `ui\tinyfd_selectFolderDialog`
- `ui\tinyfd_selectFolderDialogW`
- `ui\tinyfd_utf16to8`
- `ui\tinyfd_utf16toMbcs`
- `ui\tinyfd_utf8to16`
- `ui\tinyfd_utf8toMbcs`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\tinyfd_getGlobalChar`
- `ui\tinyfd_getGlobalInt`

<a id="example-capi_5ac89950768b6cae"></a>
#### Пример: `ui\tinyfd_getGlobalInt`

Отклонение неизвестного ключа целочисленной настройки.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_tinyfiledialogs\capi_5ac89950768b6cae(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `aIntVariableName` | Строка `"lmx_unknown_option"` с завершающим NUL; она отсутствует среди распознаваемых глобальных имён. |

В проверке примера ожидается: `-1`.

[Пример на LMX](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx#L60)


### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\tinyfd_setGlobalInt`

<a id="purpose-clipboard"></a>
## Буфер обмена

Операции передают данные между приложением и системным буфером обмена.

- `ui\SDL_ClearClipboardData` — Очистить буфер обмена.
- `ui\SDL_GetClipboardData` — Получить данные указанного MIME-типа из буфера обмена.
- `ui\SDL_GetClipboardMimeTypes` — Получить список MIME-типов данных в буфере обмена.
- `ui\SDL_GetClipboardText` — Получить текст UTF-8 из буфера обмена.
- `ui\SDL_GetPrimarySelectionText` — Получить текст UTF-8 из основного выделения.
- `ui\SDL_HasClipboardData` — Проверить наличие данных указанного MIME-типа в буфере обмена.
- `ui\SDL_HasClipboardText` — Проверить наличие непустой текстовой строки в буфере обмена.
- `ui\SDL_HasPrimarySelectionText` — Проверить наличие непустой текстовой строки в основном выделении.
- `ui\SDL_SetClipboardData` — Предоставить операционной системе данные буфера обмена.
- `ui\SDL_SetClipboardText` — Поместить текст UTF-8 в буфер обмена.
- `ui\SDL_SetPrimarySelectionText` — Поместить текст UTF-8 в основное выделение.

<a id="purpose-tray"></a>
## Область уведомлений

Значок и меню связывают приложение с областью уведомлений рабочего окружения.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\SDL_ClickTrayEntry` — Имитировать щелчок по элементу системного трея.
- `ui\SDL_InsertTrayEntryAt` — Вставить элемент системного трея в заданную позицию.
- `ui\SDL_RemoveTrayEntry` — Удалить элемент системного трея.
- `ui\SDL_UpdateTrays`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `ui\SDL_CreateTray` — Создать значок в системном трее или его аналоге.
- `ui\SDL_CreateTrayMenu` — Создать меню для системного трея.
- `ui\SDL_CreateTraySubmenu` — Создать подменю элемента системного трея.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `ui\SDL_DestroyTray` — Уничтожить объект системного трея.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\SDL_GetTrayEntries`
- `ui\SDL_GetTrayEntryChecked` — Проверить, отмечен ли элемент.
- `ui\SDL_GetTrayEntryEnabled` — Проверить, включён ли элемент.
- `ui\SDL_GetTrayEntryLabel` — Получить подпись элемента.
- `ui\SDL_GetTrayEntryParent` — Получить меню, содержащее заданный элемент системного трея.
- `ui\SDL_GetTrayMenu` — Получить ранее созданное меню системного трея.
- `ui\SDL_GetTrayMenuParentEntry` — Получить родительский элемент, если текущее меню является подменю.
- `ui\SDL_GetTrayMenuParentTray` — Получить объект трея, если текущее меню является его меню первого уровня.
- `ui\SDL_GetTraySubmenu` — Получить ранее созданное подменю элемента системного трея.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\SDL_SetTrayEntryCallback` — Установить callback выбора элемента.
- `ui\SDL_SetTrayEntryChecked` — Установить или снять отметку элемента.
- `ui\SDL_SetTrayEntryEnabled` — Включить или отключить элемент.
- `ui\SDL_SetTrayEntryLabel` — Установить подпись элемента.
- `ui\SDL_SetTrayIcon` — Обновить изображение значка системного трея.
- `ui\SDL_SetTrayTooltip` — Обновить всплывающую подсказку значка системного трея.

[Все группы операторов](../operators.ru.md)
