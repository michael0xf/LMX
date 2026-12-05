# Пользовательский интерфейс

Пользовательский интерфейс — библиотеки microui, Nuklear, SDL 3 и tinyfiledialogs.

[Все группы операторов](../operators.ru.md)

Группа: `ui`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| tinyfiledialogs | [Справка](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3) | [Каталог](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx) |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_microui.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_microui.lmx) |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_nuklear.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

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

- [`ui\SDL_GetAssertionHandler`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5028) — Получить текущий обработчик assert.
- [`ui\SDL_GetAssertionReport`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5029) — Получить список сработавших проверок assert.
- [`ui\SDL_GetDefaultAssertionHandler`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5088)
- [`ui\SDL_GetPlatform`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5256) — Получить имя платформы.
- [`ui\SDL_OpenURL`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5658) — Открыть URL или URI в браузере либо подходящем внешнем приложении.
- [`ui\SDL_ReportAssertion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5824)
- [`ui\SDL_ResetAssertionReport`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5827) — Очистить список сработавших проверок assert.
- [`ui\SDL_SetAssertionHandler`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5883) — Установить обработчик assert приложения.
- [`ui\mu_get_id`](../../docs/core_catalog/catalog/graphics_microui.lmx#L74)
- [`ui\mu_init`](../../docs/core_catalog/catalog/graphics_microui.lmx#L77)
- [`ui\mu_next_command`](../../docs/core_catalog/catalog/graphics_microui.lmx#L96)
- [`ui\mu_pool_get`](../../docs/core_catalog/catalog/graphics_microui.lmx#L100)
- [`ui\mu_pool_init`](../../docs/core_catalog/catalog/graphics_microui.lmx#L101)
- [`ui\mu_pool_update`](../../docs/core_catalog/catalog/graphics_microui.lmx#L102)
- [`ui\mu_pop_id`](../../docs/core_catalog/catalog/graphics_microui.lmx#L104)
- [`ui\mu_push_command`](../../docs/core_catalog/catalog/graphics_microui.lmx#L106)
- [`ui\mu_push_id`](../../docs/core_catalog/catalog/graphics_microui.lmx#L107)
- [`ui\mu_vec2`](../../docs/core_catalog/catalog/graphics_microui.lmx#L119)
- [`ui\nk__next`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L265) — Получить указатель на следующую команду в списке рисования.
- [`ui\nk_buffer_clear`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L274)
- [`ui\nk_buffer_free`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L275)
- [`ui\nk_buffer_info`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L276)
- [`ui\nk_buffer_init`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L277)
- [`ui\nk_buffer_init_default`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L278)
- [`ui\nk_buffer_init_fixed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L279)
- [`ui\nk_buffer_mark`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L280)
- [`ui\nk_buffer_memory`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L281)
- [`ui\nk_buffer_memory_const`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L282)
- [`ui\nk_buffer_push`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L283)
- [`ui\nk_buffer_reset`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L285)
- [`ui\nk_buffer_total`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L286)
- [`ui\nk_clear`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L329) — Сбросить состояние контекста в конце кадра.
- [`ui\nk_convert`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L395) — Преобразовать внутренние команды рисования в команды отрисовки вершин и заполнить буферы вершин, команд и индексов.
- [`ui\nk_free`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L545) — Освободить память контекста; при инициализации через `nk_init_fixed` освобождение не требуется.
- [`ui\nk_handle_id`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L559)
- [`ui\nk_handle_ptr`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L560)
- [`ui\nk_init`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L582)
- [`ui\nk_init_custom`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L583) — Инициализировать `nk_context` двумя отдельными фиксированными или растущими буферами.
- [`ui\nk_init_default`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L584)
- [`ui\nk_init_fixed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L585)
- [`ui\nk_murmur_hash`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L704)
- [`ui\nk_set_user_data`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L813) — Установить `userdata`, передаваемые каждой команде рисования.
- [`ui\nk_vec2`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1003)
- [`ui\nk_vec2i`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1008)
- [`ui\nk_vec2iv`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1009)
- [`ui\nk_vec2v`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1010)

<a id="purpose-windows"></a>
## Окна, popup и фокус

- [`ui\mu_begin`](../../docs/core_catalog/catalog/graphics_microui.lmx#L45)
- [`ui\mu_begin_popup`](../../docs/core_catalog/catalog/graphics_microui.lmx#L48)
- [`ui\mu_begin_window_ex`](../../docs/core_catalog/catalog/graphics_microui.lmx#L52)
- [`ui\mu_bring_to_front`](../../docs/core_catalog/catalog/graphics_microui.lmx#L53)
- [`ui\mu_end`](../../docs/core_catalog/catalog/graphics_microui.lmx#L66)
- [`ui\mu_end_popup`](../../docs/core_catalog/catalog/graphics_microui.lmx#L68)
- [`ui\mu_end_window`](../../docs/core_catalog/catalog/graphics_microui.lmx#L70)
- [`ui\mu_get_container`](../../docs/core_catalog/catalog/graphics_microui.lmx#L72)
- [`ui\mu_get_current_container`](../../docs/core_catalog/catalog/graphics_microui.lmx#L73)
- [`ui\mu_open_popup`](../../docs/core_catalog/catalog/graphics_microui.lmx#L99)
- [`ui\mu_set_focus`](../../docs/core_catalog/catalog/graphics_microui.lmx#L110)
- [`ui\nk__begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L253) — Получить итератор команд рисования, накопленных за один кадр.
- [`ui\nk_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L270)
- [`ui\nk_begin_titled`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L271)
- [`ui\nk_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L495)
- [`ui\nk_group_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L551) — Начать новую группу виджетов.
- [`ui\nk_group_begin_titled`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L552) — Начать новую группу виджетов.
- [`ui\nk_group_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L553)
- [`ui\nk_input_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L587) — Начать сбор ввода: сбросить текст, прокрутку, предыдущую позицию и перемещение мыши, а также переходы состояния клавиш.
- [`ui\nk_input_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L590) — Завершить сбор ввода, сбросив состояние захвата мыши.
- [`ui\nk_item_is_any_active`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L621)
- [`ui\nk_list_view_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L678)
- [`ui\nk_list_view_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L679)
- [`ui\nk_popup_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L738)
- [`ui\nk_popup_close`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L739)
- [`ui\nk_popup_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L740)
- [`ui\nk_style_hide_cursor`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L886)
- [`ui\nk_style_item_hide`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L888)
- [`ui\nk_style_show_cursor`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L907)
- [`ui\nk_window_close`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1027)
- [`ui\nk_window_collapse`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1028)
- [`ui\nk_window_collapse_if`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1029)
- [`ui\nk_window_find`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1030)
- [`ui\nk_window_get_content_region`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1033)
- [`ui\nk_window_get_content_region_max`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1034)
- [`ui\nk_window_get_content_region_min`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1035)
- [`ui\nk_window_get_height`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1037)
- [`ui\nk_window_get_width`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1042)
- [`ui\nk_window_has_focus`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1043)
- [`ui\nk_window_is_active`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1044)
- [`ui\nk_window_is_any_hovered`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1045)
- [`ui\nk_window_is_closed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1046)
- [`ui\nk_window_is_collapsed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1047)
- [`ui\nk_window_is_hidden`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1048)
- [`ui\nk_window_is_hovered`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1049)
- [`ui\nk_window_set_focus`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1051)
- [`ui\nk_window_show`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1055)
- [`ui\nk_window_show_if`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1056)

<a id="purpose-input"></a>
## Мышь, клавиатура и ввод

- [`ui\mu_input_keydown`](../../docs/core_catalog/catalog/graphics_microui.lmx#L78)
- [`ui\mu_input_keyup`](../../docs/core_catalog/catalog/graphics_microui.lmx#L79)
- [`ui\mu_input_mousedown`](../../docs/core_catalog/catalog/graphics_microui.lmx#L80)
- [`ui\mu_input_mousemove`](../../docs/core_catalog/catalog/graphics_microui.lmx#L81)
- [`ui\mu_input_mouseup`](../../docs/core_catalog/catalog/graphics_microui.lmx#L82)
- [`ui\mu_mouse_over`](../../docs/core_catalog/catalog/graphics_microui.lmx#L95)
- [`ui\nk_input_char`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L589) — Добавить один символ ASCII во внутренний текстовый буфер.
- [`ui\nk_input_has_mouse_click`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L592)
- [`ui\nk_input_is_key_down`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L596)
- [`ui\nk_input_is_key_pressed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L597)
- [`ui\nk_input_is_key_released`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L598)
- [`ui\nk_input_is_mouse_down`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L601)
- [`ui\nk_input_is_mouse_moved`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L607)
- [`ui\nk_input_is_mouse_pressed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L608)
- [`ui\nk_input_is_mouse_released`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L610)
- [`ui\nk_input_key`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L611) — Передать состояние заданной клавиши.
- [`ui\nk_input_motion`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L612) — Передать текущую позицию мыши.
- [`ui\nk_input_mouse_clicked`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L613)
- [`ui\nk_input_unicode`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L615) — Преобразовать символ Unicode в UTF-8 и добавить во внутренний текстовый буфер.

<a id="purpose-dialogs"></a>
## Диалоги

- [`ui\SDL_ShowFileDialogWithProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6025) — Создать и открыть файловый диалог с заданными свойствами.
- [`ui\SDL_ShowMessageBox`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6026) — Создать модальное окно сообщения.
- [`ui\SDL_ShowOpenFileDialog`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6027)
- [`ui\SDL_ShowOpenFolderDialog`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6028)
- [`ui\SDL_ShowSaveFileDialog`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6029)
- [`ui\SDL_ShowSimpleMessageBox`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6030) — Показать простое модальное окно сообщения.
- [`ui\tinyfd_beep`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L41)
- [`ui\tinyfd_colorChooser`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L42)
- [`ui\tinyfd_colorChooserW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L43)
- [`ui\tinyfd_getGlobalChar`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L44)
- [`ui\tinyfd_getGlobalInt`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L45)
- [`ui\tinyfd_inputBox`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L46)
- [`ui\tinyfd_inputBoxW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L47)
- [`ui\tinyfd_mbcsTo16`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L48)
- [`ui\tinyfd_mbcsTo8`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L49)
- [`ui\tinyfd_messageBox`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L50)
- [`ui\tinyfd_messageBoxW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L51)
- [`ui\tinyfd_notifyPopup`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L52)
- [`ui\tinyfd_notifyPopupW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L53)
- [`ui\tinyfd_openFileDialog`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L54)
- [`ui\tinyfd_openFileDialogW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L55)
- [`ui\tinyfd_saveFileDialog`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L56)
- [`ui\tinyfd_saveFileDialogW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L57)
- [`ui\tinyfd_selectFolderDialog`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L58)
- [`ui\tinyfd_selectFolderDialogW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L59)
- [`ui\tinyfd_setGlobalInt`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L60)
- [`ui\tinyfd_utf16to8`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L61)
- [`ui\tinyfd_utf16toMbcs`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L62)
- [`ui\tinyfd_utf8to16`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L63)
- [`ui\tinyfd_utf8toMbcs`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L64)

<a id="example-capi_5ac89950768b6cae"></a>
### Пример: `ui\tinyfd_getGlobalInt`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx)

<a id="purpose-clipboard"></a>
## Буфер обмена

- [`ui\SDL_ClearClipboardData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4740) — Очистить буфер обмена.
- [`ui\SDL_GetClipboardData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5067) — Получить данные указанного MIME-типа из буфера обмена.
- [`ui\SDL_GetClipboardMimeTypes`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5068) — Получить список MIME-типов данных в буфере обмена.
- [`ui\SDL_GetClipboardText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5069) — Получить текст UTF-8 из буфера обмена.
- [`ui\SDL_GetPrimarySelectionText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5263) — Получить текст UTF-8 из основного выделения.
- [`ui\SDL_HasClipboardData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5437) — Проверить наличие данных указанного MIME-типа в буфере обмена.
- [`ui\SDL_HasClipboardText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5438) — Проверить наличие непустой текстовой строки в буфере обмена.
- [`ui\SDL_HasPrimarySelectionText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5453) — Проверить наличие непустой текстовой строки в основном выделении.
- [`ui\SDL_SetClipboardData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5898) — Предоставить операционной системе данные буфера обмена.
- [`ui\SDL_SetClipboardText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5899) — Поместить текст UTF-8 в буфер обмена.
- [`ui\SDL_SetPrimarySelectionText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5951) — Поместить текст UTF-8 в основное выделение.

<a id="purpose-tray"></a>
## Область уведомлений

- [`ui\SDL_ClickTrayEntry`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4745) — Имитировать щелчок по элементу системного трея.
- [`ui\SDL_CreateTray`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4827) — Создать значок в системном трее или его аналоге.
- [`ui\SDL_CreateTrayMenu`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4828) — Создать меню для системного трея.
- [`ui\SDL_CreateTraySubmenu`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4829) — Создать подменю элемента системного трея.
- [`ui\SDL_DestroyTray`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4875) — Уничтожить объект системного трея.
- [`ui\SDL_GetTrayEntries`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5361)
- [`ui\SDL_GetTrayEntryChecked`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5362) — Проверить, отмечен ли элемент.
- [`ui\SDL_GetTrayEntryEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5363) — Проверить, включён ли элемент.
- [`ui\SDL_GetTrayEntryLabel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5364) — Получить подпись элемента.
- [`ui\SDL_GetTrayEntryParent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5365) — Получить меню, содержащее заданный элемент системного трея.
- [`ui\SDL_GetTrayMenu`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5366) — Получить ранее созданное меню системного трея.
- [`ui\SDL_GetTrayMenuParentEntry`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5367) — Получить родительский элемент, если текущее меню является подменю.
- [`ui\SDL_GetTrayMenuParentTray`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5368) — Получить объект трея, если текущее меню является его меню первого уровня.
- [`ui\SDL_GetTraySubmenu`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5369) — Получить ранее созданное подменю элемента системного трея.
- [`ui\SDL_InsertTrayEntryAt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5494) — Вставить элемент системного трея в заданную позицию.
- [`ui\SDL_RemoveTrayEntry`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5762) — Удалить элемент системного трея.
- [`ui\SDL_SetTrayEntryCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5984) — Установить callback выбора элемента.
- [`ui\SDL_SetTrayEntryChecked`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5985) — Установить или снять отметку элемента.
- [`ui\SDL_SetTrayEntryEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5986) — Включить или отключить элемент.
- [`ui\SDL_SetTrayEntryLabel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5987) — Установить подпись элемента.
- [`ui\SDL_SetTrayIcon`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5988) — Обновить изображение значка системного трея.
- [`ui\SDL_SetTrayTooltip`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5989) — Обновить всплывающую подсказку значка системного трея.
- [`ui\SDL_UpdateTrays`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6116)

[Все группы операторов](../operators.ru.md)
