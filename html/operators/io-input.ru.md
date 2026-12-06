# Устройства ввода

Устройства ввода — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io\input`.

События сообщают об изменениях ввода, а запрос состояния возвращает текущее положение, кнопку или ось. Выберите устройство, обработайте события и используйте его шкалы и идентификаторы; gamepad предоставляет стандартную раскладку поверх конкретного joystick.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L370) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Клавиатура](#purpose-keyboard)
- [Мышь и курсор](#purpose-mouse)
- [Gamepad и joystick](#purpose-gamepad)
- [Сенсорный ввод и перо](#purpose-touch)
- [Тактильная обратная связь](#purpose-haptic)
- [События и устройства ввода](#purpose-events)

<a id="purpose-keyboard"></a>
## Клавиатура

События клавиш, текущие состояния и текстовый ввод отвечают на разные вопросы; для редактирования текста используют текстовые события.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

Window — окно, в котором очищается ещё не завершённая композиция ввода IME.

- [`io\input\ClearComposition`](../../docs/core_catalog/bindings/io.lm2#L2887)

  Dismiss the composition window/IME without disabling the subsystem.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\ClearComposition(window := input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L520) · [SDL_keyboard.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6dbbc8528d27c9c3).

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

Name — текстовое имя клавиши для GetKeyFromName; key — SDL_Keycode для обратного преобразования GetKeyName.

- [`io\input\GetKeyFromName`](../../docs/core_catalog/bindings/io.lm2#L926)

  Get a key code from a human-readable name.

  **Результат:** key code, or `SDLK_UNKNOWN` if the name wasn't recognized; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetKeyFromName(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L342) · [SDL_keyboard.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb789bddde65498a).

- [`io\input\GetKeyName`](../../docs/core_catalog/bindings/io.lm2#L705)

  Get a human-readable name for a key.

  **Результат:** a UTF-8 encoded string of the key name.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetKeyName(key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L322) · [SDL_keyboard.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e0b7d6bcd10dce3).

### Клавиши и текстовый ввод

Код клавиши и текстовый ввод имеют отдельные представления; используйте форму нужного вида события.

| Аргументы | Назначение и применение |
| --- | --- |
| `scancode`, `key`, `name` | Scancode обозначает физическую клавишу, key — SDL_Keycode. Name используется для поиска по имени или назначения имени scancode. |
| `modstate`, `key_event` | GetKeyFromScancode получает маску модификаторов и key_event: true для значения в событиях клавиатуры. GetScancodeFromKey, наоборот, записывает требуемые модификаторы через modstate. |
| `instance_id`, `numkeys`, `count` | Instance_id выбирает клавиатуру; count принимает длину списка клавиатур, numkeys — длину возвращённого массива состояний клавиш. |
| `window`, `props` | Window выбирает окно текстового ввода; props задаёт свойства StartTextInputWithProperties. Start/Stop включает и выключает ввод, Active/ScreenKeyboardShown запрашивает состояние. |
| `rect`, `cursor` | SetTextInputArea получает прямоугольник в координатах окна и смещение курсора относительно rect.x. GetTextInputArea записывает эти значения через выходные указатели rect/cursor. |

- [`io\input\GetKeyFromScancode`](../../docs/core_catalog/bindings/io.lm2#L1156)

  Get the key code corresponding to the given scancode according to the current keyboard layout.

  **Результат:** the SDL_Keycode that corresponds to the given SDL_Scancode.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetKeyFromScancode(scancode := input_scancode; modstate := input_modstate; key_event := input_key_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L216) · [SDL_keyboard.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ac0a8507096d5ca).

- [`io\input\GetKeyboardFocus`](../../docs/core_catalog/bindings/io.lm2#L2278)

  Query the window which currently has keyboard focus.

  **Результат:** the window with keyboard focus.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetKeyboardFocus()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_keyboard.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L117) · [SDL_keyboard.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_72b07aac0378632b).

- [`io\input\GetKeyboardNameForID`](../../docs/core_catalog/bindings/io.lm2#L693)

  Get the name of a keyboard.

  **Результат:** the name of the selected keyboard or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetKeyboardNameForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L100) · [SDL_keyboard.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_360fe4cc7c93bdcc).

- [`io\input\GetKeyboardState`](../../docs/core_catalog/bindings/io.lm2#L3048)

  Get a snapshot of the current state of the keyboard.

  **Результат:** a pointer to an array of key states.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetKeyboardState(numkeys := input_numkeys)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L128) · [SDL_keyboard.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8358dbf09a9888e).

- [`io\input\GetKeyboards`](../../docs/core_catalog/bindings/io.lm2#L3001)

  Get a list of currently connected keyboards.

  **Результат:** a 0 terminated array of keyboards instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetKeyboards(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L77) · [SDL_keyboard.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df4ba46500c736ab).

- [`io\input\GetScancodeFromKey`](../../docs/core_catalog/bindings/io.lm2#L1125)

  Get the scancode corresponding to the given key code according to the current keyboard layout.

  **Результат:** the SDL_Scancode that corresponds to the given SDL_Keycode.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetScancodeFromKey(key := input_key; modstate := input_modstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L240) · [SDL_keyboard.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6f244090084ffa0).

- [`io\input\GetScancodeFromName`](../../docs/core_catalog/bindings/io.lm2#L938)

  Get a scancode from a human-readable name.

  **Результат:** the SDL_Scancode, or `SDL_SCANCODE_UNKNOWN` if the name wasn't
  recognized; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetScancodeFromName(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L305) · [SDL_keyboard.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6431c9f46da24435).

- [`io\input\GetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L753)

  Get a human-readable name for a scancode.

  **Результат:** a pointer to the name for the scancode. If the scancode doesn't
  have a name this function returns an empty string ("").

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetScancodeName(scancode := input_scancode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L279) · [SDL_keyboard.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9505d0cd4f11c22).

- [`io\input\GetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2143)

  Get the area used to type Unicode text input.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetTextInputArea(window := input_window; rect := input_rect; cursor := input_cursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L559) · [SDL_keyboard.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_840d8d2c71697fc3).

- [`io\input\HasKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2192)

  Return whether a keyboard is currently connected.

  **Результат:** true if a keyboard is connected, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\HasKeyboard()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_keyboard.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L64) · [SDL_keyboard.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f7a1620a0dc5748).

- [`io\input\HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/io.lm2#L2206)

  Check whether the platform has screen keyboard support.

  **Результат:** true if the platform has some screen keyboard support or false if
  not.

  **Форма вызова:**

  ```lm2
  io\input\sdl\HasScreenKeyboardSupport()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_keyboard.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L580) · [SDL_keyboard.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7072fcd51df93aaa).

- [`io\input\ResetKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2305)

  Clear the state of the keyboard.

  **Форма вызова:**

  ```lm2
  io\input\sdl\ResetKeyboard()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_keyboard.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L168) · [SDL_keyboard.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c77a6b81ccfa87d2).

- [`io\input\ScreenKeyboardShown`](../../docs/core_catalog/bindings/io.lm2#L2901)

  Check whether the screen keyboard is shown for given window.

  **Результат:** true if screen keyboard is shown or false if not.

  **Форма вызова:**

  ```lm2
  io\input\sdl\ScreenKeyboardShown(window := input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L595) · [SDL_keyboard.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L607)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0ecf0161fe6a269).

- [`io\input\SetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1171)

  Set a human-readable name for a scancode.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetScancodeName(scancode := input_scancode; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L261) · [SDL_keyboard.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a09aeab3a81af3c).

- [`io\input\SetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2113)

  Set the area used to type Unicode text input.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetTextInputArea(window := input_window; rect := input_rect; cursor := input_cursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L536) · [SDL_keyboard.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c8d853dc1163a97).

- [`io\input\StartTextInput`](../../docs/core_catalog/bindings/io.lm2#L2908)

  Start accepting Unicode text input events in a window.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\StartTextInput(window := input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L359) · [SDL_keyboard.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5bf5495e7317546e).

- [`io\input\StartTextInputWithProperties`](../../docs/core_catalog/bindings/io.lm2#L2082)

  Start accepting Unicode text input events in a window, with properties describing the input.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\StartTextInputWithProperties(window := input_window; props := input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L430) · [SDL_keyboard.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_918091dbb44f9e57).

- [`io\input\StopTextInput`](../../docs/core_catalog/bindings/io.lm2#L2915)

  Stop receiving any text input events in a window.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\StopTextInput(window := input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L502) · [SDL_keyboard.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff9db53d69aa1e94).

- [`io\input\TextInputActive`](../../docs/core_catalog/bindings/io.lm2#L2922)

  Check whether or not Unicode text input events are enabled for a window.

  **Результат:** true if text input events are enabled else false.

  **Форма вызова:**

  ```lm2
  io\input\sdl\TextInputActive(window := input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L488) · [SDL_keyboard.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd121a7dbc5c20a7).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Без аргументов. Возвращает текущую маску модификаторов клавиатуры SDL_Keymod.

- [`io\input\GetModState`](../../docs/core_catalog/bindings/io.lm2#L2154)

  Get the current key modifier state for the keyboard.

  **Результат:** an OR'd combination of the modifier keys for the keyboard.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetModState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_keyboard.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L181) · [SDL_keyboard.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4dd0821b877ea31).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Modstate — новая маска модификаторов SDL_Keymod, сохраняемая как текущее состояние.

- [`io\input\SetModState`](../../docs/core_catalog/bindings/io.lm2#L715)

  Set the current key modifier state for the keyboard.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetModState(modstate := input_modstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_keyboard.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L195) · [SDL_keyboard.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae0437e300527836).

<a id="purpose-mouse"></a>
## Мышь и курсор

Запросы возвращают положение и кнопки, а настройки задают захват, относительное движение и отображение курсора.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `enabled` | CaptureMouse получает true для захвата мыши, false — для его снятия. |
| `x`, `y`, `window` | WarpMouseGlobal получает экранные координаты x/y; WarpMouseInWindow — координаты внутри window. Это входная позиция нового положения мыши. |

ShowCursor/HideCursor меняют видимость без аргументов; CursorVisible и HasMouse запрашивают видимость и наличие мыши.

- [`io\input\CaptureMouse`](../../docs/core_catalog/bindings/io.lm2#L852)

  Capture the mouse and to track input outside an SDL window.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\CaptureMouse(enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L492) · [SDL_mouse.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5b64df7b2c0c91f).

- [`io\input\CursorVisible`](../../docs/core_catalog/bindings/io.lm2#L2164)

  Return whether the cursor is currently being shown.

  **Результат:** `true` if the cursor is being shown, or `false` if the cursor is
  hidden.

  **Форма вызова:**

  ```lm2
  io\input\sdl\CursorVisible()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_mouse.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L792) · [SDL_mouse.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97116dbd30d7627b).

- [`io\input\HasMouse`](../../docs/core_catalog/bindings/io.lm2#L2199)

  Return whether a mouse is currently connected.

  **Результат:** true if a mouse is connected, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\HasMouse()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_mouse.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L215) · [SDL_mouse.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5bff44e04e67d691).

- [`io\input\HideCursor`](../../docs/core_catalog/bindings/io.lm2#L2213)

  Hide the cursor.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\HideCursor()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_mouse.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L777) · [SDL_mouse.h:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51f0ab7c36d43939).

- [`io\input\ShowCursor`](../../docs/core_catalog/bindings/io.lm2#L2241)

  Show the cursor.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\ShowCursor()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_mouse.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L762) · [SDL_mouse.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6fe18f9ca4658dcf).

- [`io\input\WarpMouseGlobal`](../../docs/core_catalog/bindings/io.lm2#L988)

  Move the mouse to the given position in global screen space.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\WarpMouseGlobal(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L408) · [SDL_mouse.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8ed05408431e634).

- [`io\input\WarpMouseInWindow`](../../docs/core_catalog/bindings/io.lm2#L2127)

  Move the mouse cursor to the given position within the window.

  **Форма вызова:**

  ```lm2
  io\input\sdl\WarpMouseInWindow(window := input_window; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L384) · [SDL_mouse.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a101f5e59286f219).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `mask`, `w`, `h` | CreateCursor читает два битовых массива на w × h пикселей: цвет data и маску mask. Ширина w кратна 8, биты упакованы по строкам. |
| `frames`, `frame_count`, `surface` | CreateColorCursor получает изображение surface. CreateAnimatedCursor читает массив frames из frame_count описаний кадров с их длительностями. |
| `hot_x`, `hot_y` | Положение активной точки внутри изображения в пикселях: 0 ≤ hot_x < ширина, 0 ≤ hot_y < высота. |
| `id` | SDL_SystemCursor выбирает стандартный системный курсор. |

- [`io\input\CreateAnimatedCursor`](../../docs/core_catalog/bindings/io.lm2#L1257)

  Create an animated color cursor.

  **Результат:** the new cursor on success or NULL on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\CreateAnimatedCursor(frames := input_frames; frame_count := input_frame_count; hot_x := input_hot_x; hot_y := input_hot_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L626) · [SDL_mouse.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L672)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbc68503925a1364).

- [`io\input\CreateColorCursor`](../../docs/core_catalog/bindings/io.lm2#L2068)

  Create a color cursor.

  **Результат:** the new cursor on success or NULL on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\CreateColorCursor(surface := input_surface; hot_x := input_hot_x; hot_y := input_hot_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L590) · [SDL_mouse.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6af18f3e93d96b93).

- [`io\input\CreateCursor`](../../docs/core_catalog/bindings/io.lm2#L1239)

  Create a cursor using the specified bitmap data and mask (in MSB format).

  **Результат:** a new cursor with the specified parameters on success or NULL on
  failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\CreateCursor(data := input_data; mask := input_mask; w := input_w; h := input_h; hot_x := input_hot_x; hot_y := input_hot_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L540) · [SDL_mouse.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9745ec2ea8f15b9a).

- [`io\input\CreateSystemCursor`](../../docs/core_catalog/bindings/io.lm2#L765)

  Create a system cursor.

  **Результат:** a cursor on success or NULL on failure; call SDL_GetError() for
  more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\CreateSystemCursor(id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L677) · [SDL_mouse.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_969d47d23db58ec1).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Cursor — созданный SDL-курсор, память которого освобождается.

- [`io\input\DestroyCursor`](../../docs/core_catalog/bindings/io.lm2#L2344)

  Free a previously-created cursor.

  **Форма вызова:**

  ```lm2
  io\input\sdl\DestroyCursor(cursor := input_cursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L743) · [SDL_mouse.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e61edc4629b4fbe4).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `x`, `y` | Выходные указатели. GetGlobalMouseState возвращает экранную позицию, GetMouseState — позицию в окне с фокусом, GetRelativeMouseState — накопленное смещение с предыдущего вызова. |
| `window` | Окно, у которого запрашивается относительный режим мыши. |
| `count` | Выходная длина массива ID мышей, возвращённого GetMice. |

GetCursor/GetDefaultCursor/GetMouseFocus вызываются без аргументов и возвращают текущий курсор, курсор по умолчанию или окно с фокусом мыши.

- [`io\input\GetCursor`](../../docs/core_catalog/bindings/io.lm2#L2251)

  Get the active cursor.

  **Результат:** the active cursor or NULL if there is no mouse.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetCursor()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_mouse.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L712) · [SDL_mouse.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L726)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f524abb6fc123315).

- [`io\input\GetDefaultCursor`](../../docs/core_catalog/bindings/io.lm2#L2258)

  Get the default cursor.

  **Результат:** the default cursor on success or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetDefaultCursor()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_mouse.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L728) · [SDL_mouse.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L741)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_541dcd8c2b6b9899).

- [`io\input\GetGlobalMouseState`](../../docs/core_catalog/bindings/io.lm2#L2938)

  Query the platform for the asynchronous mouse button state and the desktop-relative platform-cursor position.

  **Результат:** a 32-bit bitmask of the button state that can be bitwise-compared
  against the SDL_BUTTON_MASK(X) macro.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGlobalMouseState(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L312) · [SDL_mouse.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3ba5e3dcfcea516).

- [`io\input\GetMice`](../../docs/core_catalog/bindings/io.lm2#L3013)

  Get a list of currently connected mice.

  **Результат:** a 0 terminated array of mouse instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetMice(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L228) · [SDL_mouse.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9af0af1e71b0efb3).

- [`io\input\GetMouseFocus`](../../docs/core_catalog/bindings/io.lm2#L2285)

  Get the window which currently has mouse focus.

  **Результат:** the window with mouse focus.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetMouseFocus()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_mouse.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L268) · [SDL_mouse.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17e6fd41e3e61288).

- [`io\input\GetMouseState`](../../docs/core_catalog/bindings/io.lm2#L2948)

  Query SDL's cache for the synchronous mouse button state and the window-relative SDL-cursor position.

  **Результат:** a 32-bit bitmask of the button state that can be bitwise-compared
  against the SDL_BUTTON_MASK(X) macro.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetMouseState(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L279) · [SDL_mouse.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5860432ed39cff35).

- [`io\input\GetRelativeMouseState`](../../docs/core_catalog/bindings/io.lm2#L2956)

  Query SDL's cache for the synchronous mouse button state and accumulated mouse delta since last call.

  **Результат:** a 32-bit bitmask of the button state that can be bitwise-compared
  against the SDL_BUTTON_MASK(X) macro.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetRelativeMouseState(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L349) · [SDL_mouse.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4287e808bf873bf0).

- [`io\input\GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L2894)

  Query whether relative mouse mode is enabled for a window.

  **Результат:** true if relative mode is enabled for a window or false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetWindowRelativeMouseMode(window := input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L478) · [SDL_mouse.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea8cb65139f5e9b1).

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

Instance_id — SDL_MouseID мыши, имя которой запрашивается.

- [`io\input\GetMouseNameForID`](../../docs/core_catalog/bindings/io.lm2#L727)

  Get the name of a mouse.

  **Результат:** the name of the selected mouse, or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetMouseNameForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L251) · [SDL_mouse.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f79a00a7a5e2320).

### Эффекты и индикация

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

Без аргументов. IsMouseHaptic проверяет поддержку тактильной обратной связи, OpenHapticFromMouse открывает устройство для управления эффектами мыши.

- [`io\input\IsMouseHaptic`](../../docs/core_catalog/bindings/io.lm2#L2220)

  Query whether or not the current mouse has haptic capabilities.

  **Результат:** true if the mouse is haptic or false if it isn't.

  **Форма вызова:**

  ```lm2
  io\input\sdl\IsMouseHaptic()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_haptic.h:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1056) · [SDL_haptic.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdba7ce382addab6).

- [`io\input\OpenHapticFromMouse`](../../docs/core_catalog/bindings/io.lm2#L2268)

  Try to open a haptic device from the current mouse.

  **Результат:** the haptic device identifier or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\OpenHapticFromMouse()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_haptic.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1067) · [SDL_haptic.h:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1078)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb0ae4a57a276b22).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `cursor` | Курсор, который SetCursor делает текущим. |
| `window`, `enabled` | Window выбирает окно; enabled включает или выключает относительный режим мыши. |
| `callback`, `userdata` | Callback преобразует относительное движение мыши и получает userdata; NULL возвращает стандартное преобразование. |

- [`io\input\SetCursor`](../../docs/core_catalog/bindings/io.lm2#L2335)

  Set the active cursor.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetCursor(cursor := input_cursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.c:1825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/events/SDL_mouse.c#L1825) · [SDL_mouse.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b18f37ac420274a8).

- [`io\input\SetRelativeMouseTransform`](../../docs/core_catalog/bindings/io.lm2#L1140)

  Set a user-defined function by which to transform relative mouse inputs.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetRelativeMouseTransform(callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L432) · [SDL_mouse.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5958eb8d683252e0).

- [`io\input\SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L2096)

  Set relative mouse mode for a window.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetWindowRelativeMouseMode(window := input_window; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_mouse.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L450) · [SDL_mouse.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8b53cc282b2de6a2).

<a id="purpose-gamepad"></a>
## Gamepad и joystick

Joystick предоставляет оси и кнопки устройства; gamepad сопоставляет их стандартным органам управления.

### Раскладка и сопоставление элементов

Сопоставление связывает элементы конкретного устройства со стандартными органами gamepad.

| Аргументы | Назначение и применение |
| --- | --- |
| `mapping`, `file`, `src`, `closeio` | Mapping — строка привязок gamepad; file/src — файл или поток таких строк. Closeio закрывает поток после чтения. |
| `gamepad`, `guid`, `instance_id` | Открытый gamepad, GUID модели или ID устройства выбирает привязки для запроса/замены. |
| `count` | Выходная длина списка привязок или строк mapping, возвращённого запросом. |

- [`io\input\AddGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L915)

  Add support for gamepads that SDL is unaware of or change the binding of an existing gamepad.

  **Результат:** 1 if a new mapping is added, 0 if an existing mapping is updated,
  -1 on failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\AddGamepadMapping(mapping := input_mapping)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:2724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L2724) · [SDL_gamepad.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83bde5aa130dcfb5).

- [`io\input\AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/io.lm2#L903)

  Load a set of gamepad mappings from a file.

  **Результат:** the number of mappings added or -1 on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\AddGamepadMappingsFromFile(file := input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L389) · [SDL_gamepad.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a79610f93b8f855).

- [`io\input\AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/io.lm2#L1766)

  Load a set of gamepad mappings from an SDL_IOStream.

  **Результат:** the number of mappings added or -1 on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\AddGamepadMappingsFromIO(src := input_src; closeio := input_closeio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:2406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L2406) · [SDL_gamepad.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56e7fb9e58c47b1d).

- [`io\input\GetGamepadBindings`](../../docs/core_catalog/bindings/io.lm2#L1602)

  Get the SDL joystick layer bindings for a gamepad.

  **Результат:** a NULL terminated array of pointers to bindings or NULL on
  failure; call SDL_GetError() for more information. This is a
  single allocation that should be freed with SDL_free() when it is
  no longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadBindings(gamepad := input_gamepad; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:4226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4226) · [SDL_gamepad.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b797b0b7f493e5a).

- [`io\input\GetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L2549)

  Get the current mapping of a gamepad.

  **Результат:** a string that has the gamepad's mapping or NULL if no mapping is
  available; call SDL_GetError() for more information. This should
  be freed with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadMapping(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:2893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L2893) · [SDL_gamepad.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1fe038ec07478b38).

- [`io\input\GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/io.lm2#L381)

  Get the gamepad mapping string for a given GUID.

  **Результат:** a mapping string or NULL on failure; call SDL_GetError() for more
  information. This should be freed with SDL_free() when it is no
  longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadMappingForGUID(guid := input_guid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:2871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L2871) · [SDL_gamepad.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3b5e18172586a3f).

- [`io\input\GetGamepadMappingForID`](../../docs/core_catalog/bindings/io.lm2#L681)

  Get the mapping of a gamepad.

  **Результат:** the mapping string. Returns NULL if no mapping is available. This
  should be freed with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadMappingForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L722) · [SDL_gamepad.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L738)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d92922e73eeb63b0).

- [`io\input\GetGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L3037)

  Get the current gamepad mappings.

  **Результат:** an array of the mapping strings, NULL-terminated, or NULL on
  failure; call SDL_GetError() for more information. This is a
  single allocation that should be freed with SDL_free() when it is
  no longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadMappings(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L437) · [SDL_gamepad.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0fa49ee585e253f0).

- [`io\input\ReloadGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L2234)

  Reinitialize the SDL mapping database to its initial state.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\ReloadGamepadMappings()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_gamepad.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L423) · [SDL_gamepad.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L435)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f229890880a27a80).

- [`io\input\SetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1110)

  Set the current mapping of a joystick or gamepad.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetGamepadMapping(instance_id := input_instance_id; mapping := input_mapping)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:2911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L2911) · [SDL_gamepad.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_47b98ec99688f664).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `desc` | Описание виртуального joystick: органы управления и обработчики устройства для AttachVirtualJoystick. |
| `instance_id` | ID устройства для отключения виртуального joystick или проверки его вида. |
| `gamepad`, `joystick` | Открытое устройство, подключение которого проверяет Connected. |

Has*/EventsEnabled запрашивают наличие устройств и включённость событий; Update* обновляет состояние. LockJoysticks/UnlockJoysticks образуют парную блокировку доступа к joystick. Эти операции не принимают аргументов.

- [`io\input\AttachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L891)

  Attach a new virtual joystick.

  **Результат:** the joystick instance ID, or 0 on failure; call SDL_GetError() for
  more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\AttachVirtualJoystick(desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L508) · [SDL_joystick.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63e363e39d75d35a).

- [`io\input\DetachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L562)

  Detach a virtual joystick.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\DetachVirtualJoystick(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L541) · [SDL_joystick.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0739d246355a0b6c).

- [`io\input\GamepadConnected`](../../docs/core_catalog/bindings/io.lm2#L2481)

  Check if a gamepad has been opened and is currently connected.

  **Результат:** true if the gamepad has been opened and is currently connected, or
  false if not.

  0 if not plugged in, 1 if still present.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GamepadConnected(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:4155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4155) · [SDL_gamepad.h:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1056)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90fa50de0a477687).

- [`io\input\GamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2171)

  Query the state of gamepad event processing.

  **Результат:** true if gamepad events are being processed, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GamepadEventsEnabled()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_gamepad.h:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1109) · [SDL_gamepad.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19fbb77aefd90b2a).

- [`io\input\HasGamepad`](../../docs/core_catalog/bindings/io.lm2#L2178)

  Return whether a gamepad is currently connected.

  **Результат:** true if a gamepad is connected, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\HasGamepad()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_gamepad.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L511) · [SDL_gamepad.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22a16fe1820bb5ff).

- [`io\input\HasJoystick`](../../docs/core_catalog/bindings/io.lm2#L2185)

  Return whether a joystick is currently connected.

  **Результат:** true if a joystick is connected, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\HasJoystick()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_joystick.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L201) · [SDL_joystick.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30dbd3d72992f13a).

- [`io\input\IsGamepad`](../../docs/core_catalog/bindings/io.lm2#L570)

  Check if the given joystick is supported by the gamepad interface.

  **Результат:** true if the given joystick is supported by the gamepad interface,
  false if it isn't or it's an invalid index.

  **Форма вызова:**

  ```lm2
  io\input\sdl\IsGamepad(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:3225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3225) · [SDL_gamepad.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32605296ba0162c8).

- [`io\input\IsJoystickVirtual`](../../docs/core_catalog/bindings/io.lm2#L577)

  Query whether or not a joystick is virtual.

  **Результат:** true if the joystick is virtual, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\IsJoystickVirtual(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L557) · [SDL_joystick.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e0d1ab03b47d382).

- [`io\input\JoystickConnected`](../../docs/core_catalog/bindings/io.lm2#L2787)

  Get the status of a specified joystick.

  **Результат:** true if the joystick has been opened, false if it has not; call
  SDL_GetError() for more information.

  false if not plugged in, true if still present.

  **Форма вызова:**

  ```lm2
  io\input\sdl\JoystickConnected(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1868) · [SDL_joystick.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc91aa5308943b50).

- [`io\input\JoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2227)

  Query the state of joystick event processing.

  **Результат:** true if joystick events are being processed, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\JoystickEventsEnabled()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_joystick.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1099) · [SDL_joystick.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14d75c7fa35f8b75).

- [`io\input\LockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2293)

  Locking for atomic access to the joystick API.

  **Форма вызова:**

  ```lm2
  io\input\sdl\LockJoysticks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_joystick.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L178) · [SDL_joystick.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14164905d7de74ae).

- [`io\input\UnlockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2311)

  Unlocking for atomic access to the joystick API.

  **Форма вызова:**

  ```lm2
  io\input\sdl\UnlockJoysticks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_joystick.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L191) · [SDL_joystick.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_feaa4c7e0fdb9850).

- [`io\input\UpdateGamepads`](../../docs/core_catalog/bindings/io.lm2#L2317)

  Manually pump gamepad updates if not using the loop.

  **Форма вызова:**

  ```lm2
  io\input\sdl\UpdateGamepads()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_gamepad.c:3405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3405) · [SDL_gamepad.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8685352cb8a52d0a).

- [`io\input\UpdateJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2323)

  Update the current state of the open joysticks.

  **Форма вызова:**

  ```lm2
  io\input\sdl\UpdateJoysticks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_joystick.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1116) · [SDL_joystick.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ef989e4fb0784ac).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Gamepad или joystick — открытое устройство, которое закрывает соответствующая функция.

- [`io\input\CloseGamepad`](../../docs/core_catalog/bindings/io.lm2#L2558)

  Close a gamepad previously opened with SDL_OpenGamepad().

  **Форма вызова:**

  ```lm2
  io\input\sdl\CloseGamepad(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1605) · [SDL_gamepad.h:1617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1617)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b6588c4d04638ee).

- [`io\input\CloseJoystick`](../../docs/core_catalog/bindings/io.lm2#L2875)

  Close a joystick previously opened with SDL_OpenJoystick().

  **Форма вызова:**

  ```lm2
  io\input\sdl\CloseJoystick(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:2175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L2175) · [SDL_joystick.h:1329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1329)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc5725e5472f41c9).

### Оси и направленные органы ввода

Значение оси, шара или hat описывает текущее положение соответствующего органа ввода.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `joystick` | Открытое устройство для чтения состояния; SetJoystickVirtual* получает виртуальный joystick. |
| `axis`, `str`, `ball`, `hat` | Axis у gamepad — SDL_GamepadAxis, у joystick — индекс от 0; ball и hat также выбираются индексом. Str — имя оси для преобразования из строки. |
| `state`, `dx`, `dy` | Выходы: начальное значение оси в state или относительное перемещение trackball в dx/dy. |
| `value`, `xrel`, `yrel` | Входы виртуального устройства: value задаёт значение оси Sint16 либо маску SDL_HAT_*; xrel/yrel — относительное движение trackball. |

- [`io\input\GamepadHasAxis`](../../docs/core_catalog/bindings/io.lm2#L1334)

  Query whether a gamepad has a given axis.

  **Результат:** true if the gamepad has this axis, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GamepadHasAxis(gamepad := input_gamepad; axis := input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:3414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3414) · [SDL_gamepad.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9702b01ab60dcc28).

- [`io\input\GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/io.lm2#L1347)

  Return the sfSymbolsName for a given axis on a gamepad on Apple platforms.

  **Результат:** the sfSymbolsName or NULL if the name can't be found.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadAppleSFSymbolsNameForAxis(gamepad := input_gamepad; axis := input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1635) · [SDL_gamepad.h:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1648)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_650fbe8c8c54c1df).

- [`io\input\GetGamepadAxis`](../../docs/core_catalog/bindings/io.lm2#L1321)

  Get the current state of an axis control on a gamepad.

  **Результат:** axis state.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadAxis(gamepad := input_gamepad; axis := input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:3440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3440) · [SDL_gamepad.h:1249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1249)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f3602766e462e9b).

- [`io\input\GetGamepadAxisFromString`](../../docs/core_catalog/bindings/io.lm2#L950)

  Convert a string into SDL_GamepadAxis enum.

  **Результат:** the SDL_GamepadAxis enum corresponding to the input string, or
  `SDL_GAMEPAD_AXIS_INVALID` if no match was found.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadAxisFromString(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:1543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L1543) · [SDL_gamepad.h:1190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1190)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e575e86796f9b576).

- [`io\input\GetGamepadStringForAxis`](../../docs/core_catalog/bindings/io.lm2#L394)

  Convert from an SDL_GamepadAxis enum to a string.

  **Результат:** a string for the given axis, or NULL if an invalid axis is
  specified. The string returned is of the format used by
  SDL_Gamepad mapping strings.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadStringForAxis(axis := input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L1566) · [SDL_gamepad.h:1214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1214)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d1af9e218a67b68).

- [`io\input\GetJoystickAxis`](../../docs/core_catalog/bindings/io.lm2#L1870)

  Get the current state of an axis control on a joystick.

  **Результат:** a 16-bit signed integer representing the current position of the
  axis or 0 on failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickAxis(joystick := input_joystick; axis := input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1744) · [SDL_joystick.h:1128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3647f0463996ebc).

- [`io\input\GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/io.lm2#L2018)

  Get the initial state of an axis control on a joystick.

  **Результат:** true if this axis has any initial value, or false if not.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickAxisInitialState(joystick := input_joystick; axis := input_axis; state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1767) · [SDL_joystick.h:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5e0a4d9d621aa86).

- [`io\input\GetJoystickBall`](../../docs/core_catalog/bindings/io.lm2#L2036)

  Get the ball axis change since the last poll.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickBall(joystick := input_joystick; ball := input_ball; dx := input_dx; dy := input_dy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1816) · [SDL_joystick.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f06f14dbf961ea09).

- [`io\input\GetJoystickHat`](../../docs/core_catalog/bindings/io.lm2#L1896)

  Get the current state of a POV hat on a joystick.

  **Результат:** the current hat position.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickHat(joystick := input_joystick; hat := input_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1793) · [SDL_joystick.h:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3c553fc93b2d9a).

- [`io\input\GetNumJoystickBalls`](../../docs/core_catalog/bindings/io.lm2#L2840)

  Get the number of trackballs on a joystick.

  **Результат:** the number of trackballs on success or -1 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetNumJoystickBalls(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1708) · [SDL_joystick.h:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1022)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efafd8df971ddeb3).

- [`io\input\GetNumJoystickHats`](../../docs/core_catalog/bindings/io.lm2#L2854)

  Get the number of POV hats on a joystick.

  **Результат:** the number of POV hats on success or -1 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetNumJoystickHats(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1690) · [SDL_joystick.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1045)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a6b42dd585b9d17).

- [`io\input\SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/io.lm2#L1926)

  Set the state of an axis on an opened virtual joystick.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetJoystickVirtualAxis(joystick := input_joystick; axis := input_axis; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L569) · [SDL_joystick.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae029f542c4c782c).

- [`io\input\SetJoystickVirtualBall`](../../docs/core_catalog/bindings/io.lm2#L1944)

  Generate ball motion on an opened virtual joystick.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetJoystickVirtualBall(joystick := input_joystick; ball := input_ball; xrel := input_xrel; yrel := input_yrel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L600) · [SDL_joystick.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L626)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42603187bc387f01).

- [`io\input\SetJoystickVirtualHat`](../../docs/core_catalog/bindings/io.lm2#L1960)

  Set the state of a hat on an opened virtual joystick.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetJoystickVirtualHat(joystick := input_joystick; hat := input_hat; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L655) · [SDL_joystick.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5588856a84a6fd3).

### Кнопки и их обозначения

Функции читают состояния кнопок и связывают их идентификаторы с обозначениями.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `button`, `joystick` | Открытое устройство и выбранная кнопка. У gamepad используется SDL_GamepadButton, у joystick — индекс от 0. |
| `str`, `type` | Str — имя кнопки для преобразования; type — SDL_GamepadType для выбора обозначения кнопки по виду контроллера. |
| `down` | Новое состояние кнопки виртуального joystick: true — нажата, false — отпущена. |

- [`io\input\GamepadHasButton`](../../docs/core_catalog/bindings/io.lm2#L1374)

  Query whether a gamepad has a given button.

  **Результат:** true if the gamepad has this button, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GamepadHasButton(gamepad := input_gamepad; button := input_button)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:3509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3509) · [SDL_gamepad.h:1313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1313)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aaa8c3d807ac9930).

- [`io\input\GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/io.lm2#L1395)

  Return the sfSymbolsName for a given button on a gamepad on Apple platforms.

  **Результат:** the sfSymbolsName or NULL if the name can't be found.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadAppleSFSymbolsNameForButton(gamepad := input_gamepad; button := input_button)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1619) · [SDL_gamepad.h:1633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1633)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c031962e4f6a149).

- [`io\input\GetGamepadButton`](../../docs/core_catalog/bindings/io.lm2#L1382)

  Get the current state of a button on a gamepad.

  **Результат:** true if the button is pressed, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadButton(gamepad := input_gamepad; button := input_button)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:3535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3535) · [SDL_gamepad.h:1331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1331)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_905dba56ea6348ae).

- [`io\input\GetGamepadButtonFromString`](../../docs/core_catalog/bindings/io.lm2#L962)

  Convert a string into an SDL_GamepadButton enum.

  **Результат:** the SDL_GamepadButton enum corresponding to the input string, or
  `SDL_GAMEPAD_BUTTON_INVALID` if no match was found.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadButtonFromString(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1277) · [SDL_gamepad.h:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1295)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce9846cf21edd37c).

- [`io\input\GetGamepadButtonLabel`](../../docs/core_catalog/bindings/io.lm2#L1361)

  Get the label of a button on a gamepad.

  **Результат:** the SDL_GamepadButtonLabel enum corresponding to the button label.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadButtonLabel(gamepad := input_gamepad; button := input_button)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1362) · [SDL_gamepad.h:1375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76d6664bd3d1b885).

- [`io\input\GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/io.lm2#L1096)

  Get the label of a button on a gamepad.

  **Результат:** the SDL_GamepadButtonLabel enum corresponding to the button label.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadButtonLabelForType(type := input_type; button := input_button)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1347) · [SDL_gamepad.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1360)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2483587abd475b42).

- [`io\input\GetGamepadStringForButton`](../../docs/core_catalog/bindings/io.lm2#L407)

  Convert from an SDL_GamepadButton enum to a string.

  **Результат:** a string for the given button, or NULL if an invalid button is
  specified. The string returned is of the format used by
  SDL_Gamepad mapping strings.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadStringForButton(button := input_button)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:1655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L1655) · [SDL_gamepad.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1297)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e6add0efb903fd0).

- [`io\input\GetJoystickButton`](../../docs/core_catalog/bindings/io.lm2#L1883)

  Get the current state of a button on a joystick.

  **Результат:** true if the button is pressed, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickButton(joystick := input_joystick; button := input_button)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1846) · [SDL_joystick.h:1222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58b8d4aa4c4e2781).

- [`io\input\GetNumJoystickButtons`](../../docs/core_catalog/bindings/io.lm2#L2847)

  Get the number of buttons on a joystick.

  **Результат:** the number of buttons on success or -1 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetNumJoystickButtons(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1726) · [SDL_joystick.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1063)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59a1399cbfa248a7).

- [`io\input\SetJoystickVirtualButton`](../../docs/core_catalog/bindings/io.lm2#L1976)

  Set the state of a button on an opened virtual joystick.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetJoystickVirtualButton(joystick := input_joystick; button := input_button; down := input_down)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L628) · [SDL_joystick.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da1440fa7a465195).

### Сенсоры и сенсорные панели

Отдельные функции получают данные сенсоров и контактов панели выбранного устройства.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `type`, `joystick`, `enabled` | Устройство и SDL_SensorType выбирают сенсор; enabled включает получение его данных. |
| `data`, `num_values`, `sensor_timestamp` | GetGamepadSensorData записывает num_values значений float в data. SendJoystickVirtualSensorData читает этот массив; sensor_timestamp задаёт время измерения в наносекундах. |
| `touchpad`, `finger` | Индексы панели и пальца выбирают контакт. |
| `down`, `x`, `y`, `pressure` | GetGamepadTouchpadFinger записывает состояние контакта; SetJoystickVirtualTouchpad получает новые значения. X/y нормированы от 0 до 1 от верхнего левого угла, pressure задаёт давление, down — наличие контакта. |

GetGamepadSensorDataRate возвращает частоту обновления сенсора в герцах.

- [`io\input\GamepadHasSensor`](../../docs/core_catalog/bindings/io.lm2#L1409)

  Return whether a gamepad has a particular sensor.

  **Результат:** true if the sensor exists, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GamepadHasSensor(gamepad := input_gamepad; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1432) · [SDL_gamepad.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28e4de42b1d165a9).

- [`io\input\GamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1417)

  Query whether sensor data reporting is enabled for a gamepad.

  **Результат:** true if the sensor is enabled, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GamepadSensorEnabled(gamepad := input_gamepad; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:3877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3877) · [SDL_gamepad.h:1467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c79ba8743591248f).

- [`io\input\GetGamepadSensorData`](../../docs/core_catalog/bindings/io.lm2#L1464)

  Get the current state of a gamepad sensor.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadSensorData(gamepad := input_gamepad; type := input_type; data := input_data; num_values := input_num_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:3929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3929) · [SDL_gamepad.h:1495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1495)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_054e581a0c38a1e2).

- [`io\input\GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/io.lm2#L1430)

  Get the data rate (number of events per second) of a gamepad sensor.

  **Результат:** the data rate, or 0.0f if the data rate is not available.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadSensorDataRate(gamepad := input_gamepad; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:3902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3902) · [SDL_gamepad.h:1482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b15bf194634cb1fb).

- [`io\input\GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/io.lm2#L1587)

  Get the current state of a finger on a touchpad on a gamepad.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadTouchpadFinger(gamepad := input_gamepad; touchpad := input_touchpad; finger := input_finger; down := input_down; x := input_x; y := input_y; pressure := input_pressure)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1408) · [SDL_gamepad.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1430)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_244404d7a8e73e94).

- [`io\input\GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/io.lm2#L1561)

  Get the number of supported simultaneous fingers on a touchpad on a game gamepad.

  **Результат:** number of supported simultaneous fingers.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetNumGamepadTouchpadFingers(gamepad := input_gamepad; touchpad := input_touchpad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:3712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3712) · [SDL_gamepad.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_242532cbb9cd3955).

- [`io\input\GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/io.lm2#L2526)

  Get the number of touchpads on a gamepad.

  **Результат:** number of touchpads.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetNumGamepadTouchpads(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1377) · [SDL_gamepad.h:1389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1389)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a02158d3bbeb3ce8).

- [`io\input\SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/io.lm2#L1786)

  Send a sensor update for an opened virtual joystick.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SendJoystickVirtualSensorData(joystick := input_joystick; type := input_type; sensor_timestamp := input_sensor_timestamp; data := input_data; num_values := input_num_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L716) · [SDL_joystick.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L744)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c14e2897ae4777e).

- [`io\input\SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1446)

  Set whether data reporting for a gamepad sensor is enabled.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetGamepadSensorEnabled(gamepad := input_gamepad; type := input_type; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:3800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3800) · [SDL_gamepad.h:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_788329deab311638).

- [`io\input\SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/io.lm2#L2002)

  Set touchpad finger state on an opened virtual joystick.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetJoystickVirtualTouchpad(joystick := input_joystick; touchpad := input_touchpad; finger := input_finger; down := input_down; x := input_x; y := input_y; pressure := input_pressure)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L682) · [SDL_joystick.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3366d9eb5f114afc).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `joystick` | Открытое устройство для запроса соединения, питания либо связанного joystick/Steam handle. |
| `percent` | Выходной заряд в процентах; -1 означает, что оценка неизвестна. |
| `count` | Выходное число ID в возвращённом списке устройств. |

- [`io\input\GetGamepadConnectionState`](../../docs/core_catalog/bindings/io.lm2#L2403)

  Get the connection state of a gamepad.

  **Результат:** the connection state on success or
  `SDL_JOYSTICK_CONNECTION_INVALID` on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadConnectionState(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1020) · [SDL_gamepad.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1032)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_930abfdf179803f0).

- [`io\input\GetGamepadJoystick`](../../docs/core_catalog/bindings/io.lm2#L2537)

  Get the underlying joystick from a gamepad.

  **Результат:** an SDL_Joystick object, or NULL on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadJoystick(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:4169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4169) · [SDL_gamepad.h:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_475c1973e937d7d2).

- [`io\input\GetGamepadPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L1616)

  Get the battery state of a gamepad.

  **Результат:** the current battery state.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadPowerInfo(gamepad := input_gamepad; percent := input_percent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1034) · [SDL_gamepad.h:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_765b74291461a701).

- [`io\input\GetGamepadSteamHandle`](../../docs/core_catalog/bindings/io.lm2#L2469)

  Get the Steam Input handle of an opened gamepad, if available.

  **Результат:** the gamepad handle, or 0 if unavailable.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadSteamHandle(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1005) · [SDL_gamepad.h:1018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1018)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_709f4852cdf0f09f).

- [`io\input\GetGamepads`](../../docs/core_catalog/bindings/io.lm2#L2981)

  Get a list of currently connected gamepads.

  **Результат:** a 0 terminated array of joystick instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepads(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L524) · [SDL_gamepad.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b4e49e184404af6).

- [`io\input\GetJoystickConnectionState`](../../docs/core_catalog/bindings/io.lm2#L2702)

  Get the connection state of a joystick.

  **Результат:** the connection state on success or
  `SDL_JOYSTICK_CONNECTION_INVALID` on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickConnectionState(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1342) · [SDL_joystick.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1354)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5fec44b4bdd5310).

- [`io\input\GetJoystickPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2052)

  Get the battery state of a joystick.

  **Результат:** the current battery state or `SDL_POWERSTATE_ERROR` on failure;
  call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickPowerInfo(joystick := input_joystick; percent := input_percent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1356) · [SDL_joystick.h:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1377)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29eb16cc07134a52).

- [`io\input\GetJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2989)

  Get a list of currently connected joysticks.

  **Результат:** a 0 terminated array of joystick instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoysticks(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L214) · [SDL_joystick.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b99c4141ee2a0cd9).

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `instance_id`, `joystick` | Открытое устройство или его ID для запроса имени, свойств и идентификаторов. |
| `player_index` | Номер игрока: вход при поиске устройства или назначении номера через Set*PlayerIndex. |
| `guid`, `vendor`, `product`, `version`, `crc16` | GetJoystickGUIDInfo разбирает входной GUID и записывает vendor/product/version/crc16 через выходные указатели. |
| `type`, `str` | SDL_GamepadType и его строковое имя для взаимного преобразования. |

- [`io\input\GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L2437)

  Get the firmware version of an opened gamepad, if available.

  **Результат:** the gamepad firmware version, or zero if unavailable.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadFirmwareVersion(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L977) · [SDL_gamepad.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b4e813c561acc155).

- [`io\input\GetGamepadFromID`](../../docs/core_catalog/bindings/io.lm2#L643)

  Get the SDL_Gamepad associated with a joystick instance ID, if it has been opened.

  **Результат:** an SDL_Gamepad on success or NULL on failure or if it hasn't been
  opened yet; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadFromID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:4187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4187) · [SDL_gamepad.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2edb10f1eb187275).

- [`io\input\GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1012)

  Get the SDL_Gamepad associated with a player index.

  **Результат:** the SDL_Gamepad associated with a player index.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadFromPlayerIndex(player_index := input_player_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:4207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4207) · [SDL_gamepad.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L770)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e87fd199f7e5d60c).

- [`io\input\GetGamepadGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L464)

  Get the implementation-dependent GUID of a gamepad.

  **Результат:** the GUID of the selected gamepad. If called on an invalid index,
  this function returns a zero GUID.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadGUIDForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L611) · [SDL_gamepad.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L627)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_151518aeb9006597).

- [`io\input\GetGamepadID`](../../docs/core_catalog/bindings/io.lm2#L2415)

  Get the instance ID of an opened gamepad.

  **Результат:** the instance ID of the specified gamepad on success or 0 on
  failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadID(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L820) · [SDL_gamepad.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L832)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cbe47f7a6895aeb).

- [`io\input\GetGamepadName`](../../docs/core_catalog/bindings/io.lm2#L2493)

  Get the implementation-dependent name for an opened gamepad.

  **Результат:** the implementation dependent name for the gamepad, or NULL if
  there is no name or the identifier passed is invalid.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadName(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L834) · [SDL_gamepad.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L848)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9513800b4c9ed4ad).

- [`io\input\GetGamepadNameForID`](../../docs/core_catalog/bindings/io.lm2#L589)

  Get the implementation dependent name of a gamepad.

  **Результат:** the name of the selected gamepad. If no name can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadNameForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L558) · [SDL_gamepad.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cbbb24af3389397).

- [`io\input\GetGamepadPath`](../../docs/core_catalog/bindings/io.lm2#L2501)

  Get the implementation-dependent path for an opened gamepad.

  **Результат:** the implementation dependent path for the gamepad, or NULL if
  there is no path or the identifier passed is invalid.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadPath(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L850) · [SDL_gamepad.h:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L864)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41292a49dd4520c1).

- [`io\input\GetGamepadPathForID`](../../docs/core_catalog/bindings/io.lm2#L597)

  Get the implementation dependent path of a gamepad.

  **Результат:** the path of the selected gamepad. If no path can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadPathForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L576) · [SDL_gamepad.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1408e538a5e2ca87).

- [`io\input\GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2519)

  Get the player index of an opened gamepad.

  **Результат:** the player index for gamepad, or -1 if it's not available.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadPlayerIndex(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L896) · [SDL_gamepad.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L910)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_726b475d4a6986ba).

- [`io\input\GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L624)

  Get the player index of a gamepad.

  **Результат:** the player index of a gamepad, or -1 if it's not available.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadPlayerIndexForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L594) · [SDL_gamepad.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_028c2d1ce4f9c813).

- [`io\input\GetGamepadProduct`](../../docs/core_catalog/bindings/io.lm2#L2444)

  Get the USB product ID of an opened gamepad, if available.

  **Результат:** the USB product ID, or zero if unavailable.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadProduct(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L945) · [SDL_gamepad.h:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L959)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_970fbbedf7a2bd85).

- [`io\input\GetGamepadProductForID`](../../docs/core_catalog/bindings/io.lm2#L513)

  Get the USB product ID of a gamepad, if available.

  **Результат:** the USB product ID of the selected gamepad. If called on an
  invalid index, this function returns zero.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadProductForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L648) · [SDL_gamepad.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L665)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aeb77d18af120d70).

- [`io\input\GetGamepadProductVersion`](../../docs/core_catalog/bindings/io.lm2#L2451)

  Get the product version of an opened gamepad, if available.

  **Результат:** the USB product version, or zero if unavailable.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadProductVersion(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L961) · [SDL_gamepad.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L975)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55583181dbbd01ef).

- [`io\input\GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L520)

  Get the product version of a gamepad, if available.

  **Результат:** the product version of the selected gamepad. If called on an
  invalid index, this function returns zero.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadProductVersionForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L667) · [SDL_gamepad.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L684)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e0c3d330834a544).

- [`io\input\GetGamepadProperties`](../../docs/core_catalog/bindings/io.lm2#L2426)

  Get the properties associated with an opened gamepad.

  **Результат:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadProperties(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L785) · [SDL_gamepad.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9146e86fd1084567).

- [`io\input\GetGamepadSerial`](../../docs/core_catalog/bindings/io.lm2#L2508)

  Get the serial number of an opened gamepad, if available.

  **Результат:** the serial number, or NULL if unavailable.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadSerial(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L991) · [SDL_gamepad.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1003)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_936ce95f1cae951d).

- [`io\input\GetGamepadStringForType`](../../docs/core_catalog/bindings/io.lm2#L420)

  Convert from an SDL_GamepadType enum to a string.

  **Результат:** a string for the given type, or NULL if an invalid type is
  specified. The string returned is of the format used by
  SDL_Gamepad mapping strings.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadStringForType(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L1522) · [SDL_gamepad.h:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db1c4cdf04365c9c).

- [`io\input\GetGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2384)

  Get the type of an opened gamepad.

  **Результат:** the gamepad type, or SDL_GAMEPAD_TYPE_UNKNOWN if it's not
  available.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadType(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L866) · [SDL_gamepad.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f36e161bed262fad).

- [`io\input\GetGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L483)

  Get the type of a gamepad.

  **Результат:** the gamepad type.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadTypeForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L686) · [SDL_gamepad.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ee764e1d8c2b7f3).

- [`io\input\GetGamepadTypeFromString`](../../docs/core_catalog/bindings/io.lm2#L974)

  Convert a string into SDL_GamepadType enum.

  **Результат:** the SDL_GamepadType enum corresponding to the input string, or
  `SDL_GAMEPAD_TYPE_UNKNOWN` if no match was found.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadTypeFromString(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L1499) · [SDL_gamepad.h:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f4ca1aa973d80ea).

- [`io\input\GetGamepadVendor`](../../docs/core_catalog/bindings/io.lm2#L2458)

  Get the USB vendor ID of an opened gamepad, if available.

  **Результат:** the USB vendor ID, or zero if unavailable.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadVendor(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L929) · [SDL_gamepad.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L943)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e054f6aefa8c70eb).

- [`io\input\GetGamepadVendorForID`](../../docs/core_catalog/bindings/io.lm2#L527)

  Get the USB vendor ID of a gamepad, if available.

  **Результат:** the USB vendor ID of the selected gamepad. If called on an invalid
  index, this function returns zero.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetGamepadVendorForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L629) · [SDL_gamepad.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L646)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd38e97f01577cad).

- [`io\input\GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L2747)

  Get the firmware version of an opened joystick, if available.

  **Результат:** the firmware version of the selected joystick, or 0 if
  unavailable.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickFirmwareVersion(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L909) · [SDL_joystick.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L922)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ed7afb14ca56aea).

- [`io\input\GetJoystickFromID`](../../docs/core_catalog/bindings/io.lm2#L662)

  Get the SDL_Joystick associated with an instance ID, if it has been opened.

  **Результат:** an SDL_Joystick on success or NULL on failure or if it hasn't been
  opened yet; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickFromID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1905) · [SDL_joystick.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0919ad7206e2ddb).

- [`io\input\GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1023)

  Get the SDL_Joystick associated with a player index.

  **Результат:** an SDL_Joystick on success or NULL on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickFromPlayerIndex(player_index := input_player_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1922) · [SDL_joystick.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67e8863861195a1b).

- [`io\input\GetJoystickGUID`](../../docs/core_catalog/bindings/io.lm2#L2690)

  Get the implementation-dependent GUID for the joystick.

  **Результат:** the GUID of the given joystick. If called on an invalid index,
  this function returns a zero GUID; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickGUID(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L842) · [SDL_joystick.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88b29367da767372).

- [`io\input\GetJoystickGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L472)

  Get the implementation-dependent GUID of a joystick.

  **Результат:** the GUID of the selected joystick. If called with an invalid
  instance_id, this function returns a zero GUID.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickGUIDForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:3487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L3487) · [SDL_joystick.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36809819eab90aea).

- [`io\input\GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/io.lm2#L1082)

  Get the device information encoded in a SDL_GUID structure.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickGUIDInfo(guid := input_guid; vendor := input_vendor; product := input_product; version := input_version; crc16 := input_crc16)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L953) · [SDL_joystick.h:972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L972)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad3fd57330e52007).

- [`io\input\GetJoystickID`](../../docs/core_catalog/bindings/io.lm2#L2714)

  Get the instance ID of an opened joystick.

  **Результат:** the instance ID of the specified joystick on success or 0 on
  failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickID(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1887) · [SDL_joystick.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2daaea183ea944ec).

- [`io\input\GetJoystickName`](../../docs/core_catalog/bindings/io.lm2#L2799)

  Get the implementation dependent name of a joystick.

  **Результат:** the name of the selected joystick. If no name can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickName(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1962) · [SDL_joystick.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9719d5a4182d669).

- [`io\input\GetJoystickNameForID`](../../docs/core_catalog/bindings/io.lm2#L605)

  Get the implementation dependent name of a joystick.

  **Результат:** the name of the selected joystick. If no name can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickNameForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L232) · [SDL_joystick.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e20500eb80cdd01).

- [`io\input\GetJoystickPath`](../../docs/core_catalog/bindings/io.lm2#L2807)

  Get the implementation dependent path of a joystick.

  **Результат:** the path of the selected joystick. If no path can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickPath(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1986) · [SDL_joystick.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L793)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f9ebbf63a0f1c75).

- [`io\input\GetJoystickPathForID`](../../docs/core_catalog/bindings/io.lm2#L613)

  Get the implementation dependent path of a joystick.

  **Результат:** the path of the selected joystick. If no path can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickPathForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1051) · [SDL_joystick.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16340c53e5703ec5).

- [`io\input\GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2825)

  Get the player index of an opened joystick.

  **Результат:** the player index, or -1 if it's not available.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickPlayerIndex(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:2009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L2009) · [SDL_joystick.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe8da8cc9ea6ad4f).

- [`io\input\GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L631)

  Get the player index of a joystick.

  **Результат:** the player index of a joystick, or -1 if it's not available.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickPlayerIndexForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1072) · [SDL_joystick.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_212293911eb1dec0).

- [`io\input\GetJoystickProduct`](../../docs/core_catalog/bindings/io.lm2#L2754)

  Get the USB product ID of an opened joystick, if available.

  **Результат:** the USB product ID of the selected joystick, or 0 if unavailable.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickProduct(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L877) · [SDL_joystick.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f122b33d8f32e12d).

- [`io\input\GetJoystickProductForID`](../../docs/core_catalog/bindings/io.lm2#L535)

  Get the USB product ID of a joystick, if available.

  **Результат:** the USB product ID of the selected joystick. If called with an
  invalid instance_id, this function returns 0.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickProductForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L322) · [SDL_joystick.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29982f6cafcfc69d).

- [`io\input\GetJoystickProductVersion`](../../docs/core_catalog/bindings/io.lm2#L2761)

  Get the product version of an opened joystick, if available.

  **Результат:** the product version of the selected joystick, or 0 if unavailable.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickProductVersion(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L893) · [SDL_joystick.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L907)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91de7357981f4899).

- [`io\input\GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L543)

  Get the product version of a joystick, if available.

  **Результат:** the product version of the selected joystick. If called with an
  invalid instance_id, this function returns 0.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickProductVersionForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L341) · [SDL_joystick.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2876610c4ca4894e).

- [`io\input\GetJoystickProperties`](../../docs/core_catalog/bindings/io.lm2#L2736)

  Get the properties associated with a joystick.

  **Результат:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickProperties(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1941) · [SDL_joystick.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L746)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5dc73301a26505d).

- [`io\input\GetJoystickSerial`](../../docs/core_catalog/bindings/io.lm2#L2814)

  Get the serial number of an opened joystick, if available.

  **Результат:** the serial number of the selected joystick, or NULL if
  unavailable.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickSerial(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L924) · [SDL_joystick.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L937)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03a0efe22766d595).

- [`io\input\GetJoystickType`](../../docs/core_catalog/bindings/io.lm2#L2725)

  Get the type of an opened joystick.

  **Результат:** the SDL_JoystickType of the selected joystick.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickType(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L939) · [SDL_joystick.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L951)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fecb2efbedfa4200).

- [`io\input\GetJoystickTypeForID`](../../docs/core_catalog/bindings/io.lm2#L502)

  Get the type of a joystick, if available.

  **Результат:** the SDL_JoystickType of the selected joystick. If called with an
  invalid instance_id, this function returns
  `SDL_JOYSTICK_TYPE_UNKNOWN`.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickTypeForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L360) · [SDL_joystick.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4220d07413e7df9).

- [`io\input\GetJoystickVendor`](../../docs/core_catalog/bindings/io.lm2#L2768)

  Get the USB vendor ID of an opened joystick, if available.

  **Результат:** the USB vendor ID of the selected joystick, or 0 if unavailable.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickVendor(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L861) · [SDL_joystick.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L875)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a852fb263630303b).

- [`io\input\GetJoystickVendorForID`](../../docs/core_catalog/bindings/io.lm2#L551)

  Get the USB vendor ID of a joystick, if available.

  **Результат:** the USB vendor ID of the selected joystick. If called with an
  invalid instance_id, this function returns 0.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetJoystickVendorForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L303) · [SDL_joystick.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b761b66e8ffee13).

- [`io\input\GetNumJoystickAxes`](../../docs/core_catalog/bindings/io.lm2#L2833)

  Get the number of general axis controls on a joystick.

  **Результат:** the number of axis controls/number of axes on success or -1 on
  failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetNumJoystickAxes(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1672) · [SDL_joystick.h:1000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5938cd522dc608fe).

- [`io\input\GetRealGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2391)

  Get the type of an opened gamepad, ignoring any mapping override.

  **Результат:** the gamepad type, or SDL_GAMEPAD_TYPE_UNKNOWN if it's not
  available.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetRealGamepadType(gamepad := input_gamepad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L881) · [SDL_gamepad.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L894)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0edb0043a8111fc).

- [`io\input\GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L490)

  Get the type of a gamepad, ignoring any mapping override.

  **Результат:** the gamepad type.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetRealGamepadTypeForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L704) · [SDL_gamepad.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L720)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94ed8509d0675649).

- [`io\input\SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1548)

  Set the player index of an opened gamepad.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetGamepadPlayerIndex(gamepad := input_gamepad; player_index := input_player_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:4052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4052) · [SDL_gamepad.h:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L912)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3780d3a1e7ef9100).

- [`io\input\SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1910)

  Set the player index of an opened joystick.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetJoystickPlayerIndex(joystick := input_joystick; player_index := input_player_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:2027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L2027) · [SDL_joystick.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L825)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_600927a9c87561df).

### Эффекты и индикация

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

| Аргументы | Назначение и применение |
| --- | --- |
| `joystick`, `gamepad` | Открытое устройство, которому отправляются эффекты или цвет LED. |
| `low_frequency_rumble`, `high_frequency_rumble`, `duration_ms`, `left_rumble`, `right_rumble` | Сила соответствующих моторов задаётся Uint16 от 0 до 65535, длительность — в миллисекундах. Нулевые силы останавливают вибрацию. |
| `data`, `size` | Send*Effect читает описание эффекта из входного буфера на size байтов; формат зависит от устройства. |
| `red`, `green`, `blue` | Входные компоненты LED от 0 до 255. |

- [`io\input\IsJoystickHaptic`](../../docs/core_catalog/bindings/io.lm2#L2779)

  Query if a joystick has haptic features.

  **Результат:** true if the joystick is haptic or false if it isn't.

  **Форма вызова:**

  ```lm2
  io\input\sdl\IsJoystickHaptic(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1080) · [SDL_haptic.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1090)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38c0711c98c8cdf9).

- [`io\input\OpenHapticFromJoystick`](../../docs/core_catalog/bindings/io.lm2#L2866)

  Open a haptic device for use from a joystick device.

  **Результат:** a valid haptic device identifier on success or NULL on failure;
  call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\OpenHapticFromJoystick(joystick := input_joystick)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1092) · [SDL_haptic.h:1112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1112)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bb58242c8fe1733).

- [`io\input\RumbleGamepad`](../../docs/core_catalog/bindings/io.lm2#L1499)

  Start a rumble effect on a gamepad.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\RumbleGamepad(gamepad := input_gamepad; low_frequency_rumble := input_low_frequency_rumble; high_frequency_rumble := input_high_frequency_rumble; duration_ms := input_duration_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1514) · [SDL_gamepad.h:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_133c339339da6643).

- [`io\input\RumbleGamepadTriggers`](../../docs/core_catalog/bindings/io.lm2#L1482)

  Start a rumble effect in the gamepad's triggers.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\RumbleGamepadTriggers(gamepad := input_gamepad; left_rumble := input_left_rumble; right_rumble := input_right_rumble; duration_ms := input_duration_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1538) · [SDL_gamepad.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1566)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff5f82670245eaa3).

- [`io\input\RumbleJoystick`](../../docs/core_catalog/bindings/io.lm2#L1821)

  Start a rumble effect.

  **Результат:** true, or false if rumble isn't supported on this joystick.

  **Форма вызова:**

  ```lm2
  io\input\sdl\RumbleJoystick(joystick := input_joystick; low_frequency_rumble := input_low_frequency_rumble; high_frequency_rumble := input_high_frequency_rumble; duration_ms := input_duration_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1238) · [SDL_joystick.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0975cf82240c5c7).

- [`io\input\RumbleJoystickTriggers`](../../docs/core_catalog/bindings/io.lm2#L1804)

  Start a rumble effect in the joystick's triggers.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\RumbleJoystickTriggers(joystick := input_joystick; left_rumble := input_left_rumble; right_rumble := input_right_rumble; duration_ms := input_duration_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:1261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1261) · [SDL_joystick.h:1290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13974f2aa8917344).

- [`io\input\SendGamepadEffect`](../../docs/core_catalog/bindings/io.lm2#L1533)

  Send a gamepad specific effect packet.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SendGamepadEffect(gamepad := input_gamepad; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1590) · [SDL_gamepad.h:1603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f422bde2c52a61ce).

- [`io\input\SendJoystickEffect`](../../docs/core_catalog/bindings/io.lm2#L1855)

  Send a joystick specific effect packet.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SendJoystickEffect(joystick := input_joystick; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:1314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1314) · [SDL_joystick.h:1327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1327)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5c220499288a176).

- [`io\input\SetGamepadLED`](../../docs/core_catalog/bindings/io.lm2#L1517)

  Update a gamepad's LED color.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetGamepadLED(gamepad := input_gamepad; red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1568) · [SDL_gamepad.h:1588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5bc03635a40680af).

- [`io\input\SetJoystickLED`](../../docs/core_catalog/bindings/io.lm2#L1839)

  Update a joystick's LED color.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetJoystickLED(joystick := input_joystick; red := input_red; green := input_green; blue := input_blue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:1292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1292) · [SDL_joystick.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1312)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81e79a5898f90c5d).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Instance_id — SDL_JoystickID устройства; Open возвращает открытый gamepad или joystick для следующих операций.

- [`io\input\OpenGamepad`](../../docs/core_catalog/bindings/io.lm2#L650)

  Open a gamepad for use.

  **Результат:** a gamepad identifier or NULL if an error occurred; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\OpenGamepad(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.c:3321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3321) · [SDL_gamepad.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L740)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af464113b3c0a0a6).

- [`io\input\OpenJoystick`](../../docs/core_catalog/bindings/io.lm2#L669)

  Open a joystick for use.

  **Результат:** a joystick identifier or NULL on failure; call SDL_GetError() for
  more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\OpenJoystick(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.c:1323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1323) · [SDL_joystick.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3aea13bbcf7d101f).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Enabled включает или выключает события gamepad либо joystick.

- [`io\input\SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L861)

  Set the state of gamepad event processing.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetGamepadEventsEnabled(enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_gamepad.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1092) · [SDL_gamepad.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c671e049c82e9ff).

- [`io\input\SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L867)

  Set the state of joystick event processing.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetJoystickEventsEnabled(enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_joystick.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1081) · [SDL_joystick.h:1097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1097)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28a219371b774ad7).

<a id="purpose-touch"></a>
## Сенсорный ввод и перо

Контакт или перо имеет идентификатор и координаты; дополнительные свойства зависят от устройства.

| Аргументы | Назначение и применение |
| --- | --- |
| `instance_id` | SDL_PenID для запроса вида пера либо SDL_HapticID для открытия тактильного устройства. |
| `touchID` | Сенсорное устройство для запроса имени, типа или текущих контактов. |
| `count` | Выходное число устройств или пальцев в возвращённом массиве. |

- [`io\input\GetPenDeviceType`](../../docs/core_catalog/bindings/io.lm2#L740)

  Get the device type of the given pen.

  **Результат:** the device type of the given pen, or SDL_PEN_DEVICE_TYPE_INVALID
  on failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetPenDeviceType(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pen.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pen.h#L175) · [SDL_pen.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pen.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f884441ba237fe30).

- [`io\input\GetTouchDeviceName`](../../docs/core_catalog/bindings/io.lm2#L788)

  Get the touch device name as reported from the driver.

  **Результат:** touch device name, or NULL on failure; call SDL_GetError() for
  more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetTouchDeviceName(touchID := input_touchID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_touch.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L142) · [SDL_touch.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1a71271f71b8bf9).

- [`io\input\GetTouchDeviceType`](../../docs/core_catalog/bindings/io.lm2#L777)

  Get the type of the given touch device.

  **Результат:** touch device type.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetTouchDeviceType(touchID := input_touchID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_touch.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L153) · [SDL_touch.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78c6b92fdee32699).

- [`io\input\GetTouchDevices`](../../docs/core_catalog/bindings/io.lm2#L3025)

  Get a list of registered touch devices.

  **Результат:** a 0 terminated array of touch device IDs or NULL on failure; call
  SDL_GetError() for more information. This should be freed with
  SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetTouchDevices(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_touch.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L125) · [SDL_touch.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_511c2baf8f868b93).

- [`io\input\GetTouchFingers`](../../docs/core_catalog/bindings/io.lm2#L1186)

  Get a list of active fingers for a given touch device.

  **Результат:** a NULL terminated array of SDL_Finger pointers or NULL on failure;
  call SDL_GetError() for more information. This is a single
  allocation that should be freed with SDL_free() when it is no
  longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetTouchFingers(touchID := input_touchID; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_touch.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L163) · [SDL_touch.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dea12a31209940d8).

- [`io\input\OpenHaptic`](../../docs/core_catalog/bindings/io.lm2#L452)

  Open a haptic device for use.

  **Результат:** the device identifier or NULL on failure; call SDL_GetError() for
  more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\OpenHaptic(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L994) · [SDL_haptic.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1017)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24091b89c578805d).

<a id="purpose-haptic"></a>
## Тактильная обратная связь

Эффект создают с параметрами, запускают на выбранном устройстве и останавливают или освобождают после использования.

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

| Аргументы | Назначение и применение |
| --- | --- |
| `haptic`, `instance_id` | Открытое тактильное устройство или его ID для получения свойств и управления эффектами. |
| `effect`, `data` | Create/Supported читает описание SDL_HapticEffect в effect. Для Run/Stop/Destroy/Status effect — ID созданного эффекта; Update читает новое описание из data. |
| `strength`, `length`, `iterations` | Strength — сила простого rumble от 0 до 1; length — миллисекунды. Iterations — число повторов эффекта, SDL_HAPTIC_INFINITY выбирает бесконечное повторение. |
| `autocenter`, `gain` | Уровень автоматического центрирования и общий коэффициент усиления в процентах, от 0 до 100. |
| `count` | Выходная длина списка ID, возвращённого GetHaptics. |

- [`io\input\CloseHaptic`](../../docs/core_catalog/bindings/io.lm2#L2677)

  Close a haptic device previously opened with SDL_OpenHaptic().

  **Форма вызова:**

  ```lm2
  io\input\sdl\CloseHaptic(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1114) · [SDL_haptic.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_285392b2b96301fc).

- [`io\input\CreateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L1696)

  Create a new haptic effect on a specified device.

  **Результат:** the ID of the effect on success or -1 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\CreateHapticEffect(haptic := input_haptic; effect := input_effect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1201) · [SDL_haptic.h:1216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1216)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a75d9d2771bfaf47).

- [`io\input\DestroyHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L1649)

  Destroy a haptic effect on the device.

  **Форма вызова:**

  ```lm2
  io\input\sdl\DestroyHapticEffect(haptic := input_haptic; effect := input_effect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1279) · [SDL_haptic.h:1292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67711fe8d7e2826f).

- [`io\input\GetHapticEffectStatus`](../../docs/core_catalog/bindings/io.lm2#L1630)

  Get the status of the current effect on the specified haptic device.

  **Результат:** true if it is playing, false if it isn't playing or haptic status
  isn't supported.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetHapticEffectStatus(haptic := input_haptic; effect := input_effect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1294) · [SDL_haptic.h:1308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1308)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7d2ea2a93ab7a06).

- [`io\input\GetHapticFeatures`](../../docs/core_catalog/bindings/io.lm2#L2583)

  Get the haptic device's supported features in bitwise manner.

  **Результат:** a list of supported haptic features in bitwise manner (OR'd), or 0
  on failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetHapticFeatures(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1159) · [SDL_haptic.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ab5db84d8b5c7da).

- [`io\input\GetHapticFromID`](../../docs/core_catalog/bindings/io.lm2#L445)

  Get the SDL_Haptic associated with an instance ID, if it has been opened.

  **Результат:** an SDL_Haptic on success or NULL on failure or if it hasn't been
  opened yet; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetHapticFromID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1020) · [SDL_haptic.h:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1029)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48c2248d54691fbb).

- [`io\input\GetHapticID`](../../docs/core_catalog/bindings/io.lm2#L2571)

  Get the instance ID of an opened haptic device.

  **Результат:** the instance ID of the specified haptic device on success or 0 on
  failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetHapticID(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1031) · [SDL_haptic.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1040)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64c10fdf0df8a7d1).

- [`io\input\GetHapticName`](../../docs/core_catalog/bindings/io.lm2#L2641)

  Get the implementation dependent name of a haptic device.

  **Результат:** the name of the selected haptic device. If no name can be found,
  this function returns NULL; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetHapticName(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1042) · [SDL_haptic.h:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65b5745b1b38b5cb).

- [`io\input\GetHapticNameForID`](../../docs/core_catalog/bindings/io.lm2#L433)

  Get the implementation dependent name of a haptic device.

  **Результат:** the name of the selected haptic device. If no name can be found,
  this function returns NULL; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetHapticNameForID(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L977) · [SDL_haptic.h:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L992)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_694784dcc4a04800).

- [`io\input\GetHaptics`](../../docs/core_catalog/bindings/io.lm2#L2969)

  Get a list of currently connected haptic devices.

  **Результат:** a 0 terminated array of haptic device instance IDs or NULL on
  failure; call SDL_GetError() for more information. This should be
  freed with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetHaptics(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L962) · [SDL_haptic.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L975)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9931ee5c750dd881).

- [`io\input\GetMaxHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L2653)

  Get the number of effects a haptic device can store.

  **Результат:** the number of effects the haptic device can store or a negative
  error code on failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetMaxHapticEffects(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1125) · [SDL_haptic.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0555cbb375441985).

- [`io\input\GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/io.lm2#L2661)

  Get the number of effects a haptic device can play at the same time.

  **Результат:** the number of effects the haptic device can play at the same time
  or -1 on failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetMaxHapticEffectsPlaying(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1143) · [SDL_haptic.h:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1157)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cb1713200dacae8).

- [`io\input\GetNumHapticAxes`](../../docs/core_catalog/bindings/io.lm2#L2668)

  Get the number of haptic axes the device has.

  **Результат:** the number of axes on success or -1 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetNumHapticAxes(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1173) · [SDL_haptic.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_593e02531011d9ea).

- [`io\input\HapticEffectSupported`](../../docs/core_catalog/bindings/io.lm2#L1709)

  Check to see if an effect is supported by a haptic device.

  **Результат:** true if the effect is supported or false if it isn't.

  **Форма вызова:**

  ```lm2
  io\input\sdl\HapticEffectSupported(haptic := input_haptic; effect := input_effect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1187) · [SDL_haptic.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f23f865b408f231).

- [`io\input\HapticRumbleSupported`](../../docs/core_catalog/bindings/io.lm2#L2594)

  Check whether rumble is supported on a haptic device.

  **Результат:** true if the effect is supported or false if it isn't.

  **Форма вызова:**

  ```lm2
  io\input\sdl\HapticRumbleSupported(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1399) · [SDL_haptic.h:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_137e73cd06c206eb).

- [`io\input\InitHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L2601)

  Initialize a haptic device for simple rumble playback.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\InitHapticRumble(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1411) · [SDL_haptic.h:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1424)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_580111508b3dddfb).

- [`io\input\PauseHaptic`](../../docs/core_catalog/bindings/io.lm2#L2608)

  Pause a haptic device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\PauseHaptic(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1351) · [SDL_haptic.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1368)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ea5d0c1d0d6e730).

- [`io\input\PlayHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L1725)

  Run a simple rumble effect on a haptic device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\PlayHapticRumble(haptic := input_haptic; strength := input_strength; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1426) · [SDL_haptic.h:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10761a15d4011f6a).

- [`io\input\ResumeHaptic`](../../docs/core_catalog/bindings/io.lm2#L2615)

  Resume a haptic device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\ResumeHaptic(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1370) · [SDL_haptic.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1383)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a751681b640e5578).

- [`io\input\RunHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L1665)

  Run the haptic effect on its associated haptic device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\RunHapticEffect(haptic := input_haptic; effect := input_effect; iterations := input_iterations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1240) · [SDL_haptic.h:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1262)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8da82d7fdebffd84).

- [`io\input\SetHapticAutocenter`](../../docs/core_catalog/bindings/io.lm2#L1739)

  Set the global autocenter of the device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetHapticAutocenter(haptic := input_haptic; autocenter := input_autocenter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1332) · [SDL_haptic.h:1349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b7bf5611f1e56ab).

- [`io\input\SetHapticGain`](../../docs/core_catalog/bindings/io.lm2#L1752)

  Set the global gain of the specified haptic device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetHapticGain(haptic := input_haptic; gain := input_gain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1310) · [SDL_haptic.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c68448b042a02dca).

- [`io\input\StopHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L1638)

  Stop the haptic effect on its associated haptic device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\StopHapticEffect(haptic := input_haptic; effect := input_effect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1264) · [SDL_haptic.h:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea0dbd71c3b9a824).

- [`io\input\StopHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L2622)

  Stop all the currently playing effects on a haptic device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\StopHapticEffects(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1385) · [SDL_haptic.h:1397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1397)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2897dcbc1a784f1).

- [`io\input\StopHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L2629)

  Stop the simple rumble on a haptic device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\StopHapticRumble(haptic := input_haptic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1442) · [SDL_haptic.h:1453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca6b3636c66a6d00).

- [`io\input\UpdateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L1681)

  Update the properties of an effect.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\UpdateHapticEffect(haptic := input_haptic; effect := input_effect; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_haptic.h:1218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1218) · [SDL_haptic.h:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5648ddc92eeccdf).

<a id="purpose-events"></a>
## События и устройства ввода

Перечисление выбирает устройство, а события сообщают о его подключении и изменениях состояния.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `filter`, `userdata` | Обработчик SDL_EventFilter и передаваемые ему данные. Add/RemoveEventWatch регистрирует/снимает наблюдение; FilterEvents фильтрует уже стоящие в очереди события. |
| `type`, `minType`, `maxType` | Тип события либо включительный диапазон типов для запроса или удаления из очереди. |
| `event` | Poll/Wait записывает полученное событие через event; PushEvent, наоборот, читает переданное событие и добавляет его в очередь. |
| `events`, `numevents`, `action` | PeepEvents получает массив и число его элементов; ADD читает events, PEEK/GET заполняет его. RegisterEvents использует numevents как число новых типов для резервирования. |
| `timeoutMS` | Максимальное время ожидания события в миллисекундах. |

- [`io\input\AddEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1037)

  Add a callback to be triggered when an event is added to the event queue.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\AddEventWatch(filter := input_filter; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1484) · [SDL_events.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1514)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ae8a6736044ea35).

- [`io\input\EventEnabled`](../../docs/core_catalog/bindings/io.lm2#L824)

  Query the state of processing events by type.

  **Результат:** true if the event is being processed, false otherwise.

  **Форма вызова:**

  ```lm2
  io\input\sdl\EventEnabled(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1567) · [SDL_events.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_babbe865a77727f4).

- [`io\input\FilterEvents`](../../docs/core_catalog/bindings/io.lm2#L1049)

  Run a specific filter function on the current event queue, removing any events for which the filter returns false.

  **Форма вызова:**

  ```lm2
  io\input\sdl\FilterEvents(filter := input_filter; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1533) · [SDL_events.h:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1551)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54c37e9e35951ec0).

- [`io\input\FlushEvent`](../../docs/core_catalog/bindings/io.lm2#L840)

  Clear events of a specific type from the event queue.

  **Форма вызова:**

  ```lm2
  io\input\sdl\FlushEvent(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1206) · [SDL_events.h:1232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ea0394de74c562e).

- [`io\input\FlushEvents`](../../docs/core_catalog/bindings/io.lm2#L813)

  Clear events of a range of types from the event queue.

  **Форма вызова:**

  ```lm2
  io\input\sdl\FlushEvents(minType := input_minType; maxType := input_maxType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1234) · [SDL_events.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf51a0522001531f).

- [`io\input\HasEvent`](../../docs/core_catalog/bindings/io.lm2#L831)

  Check for the existence of a certain event type in the event queue.

  **Результат:** true if events matching `type` are present, or false if events
  matching `type` are not present.

  **Форма вызова:**

  ```lm2
  io\input\sdl\HasEvent(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1167) · [SDL_events.h:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_065ff86cf84b71c3).

- [`io\input\HasEvents`](../../docs/core_catalog/bindings/io.lm2#L802)

  Check for the existence of certain event types in the event queue.

  **Результат:** true if events with type >= `minType` and <= `maxType` are
  present, or false if not.

  **Форма вызова:**

  ```lm2
  io\input\sdl\HasEvents(minType := input_minType; maxType := input_maxType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1186) · [SDL_events.h:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1204)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d1fe25aee6f86df).

- [`io\input\PeepEvents`](../../docs/core_catalog/bindings/io.lm2#L1307)

  Check the event queue for messages and optionally return them.

  **Результат:** the number of events actually stored or -1 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\PeepEvents(events := input_events; numevents := input_numevents; action := input_action; minType := input_minType; maxType := input_maxType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1122) · [SDL_events.h:1164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e16c1015b65b7daa).

- [`io\input\PollEvent`](../../docs/core_catalog/bindings/io.lm2#L2356)

  Poll for currently pending events.

  **Результат:** true if this got an event or false if there are none available.

  **Форма вызова:**

  ```lm2
  io\input\sdl\PollEvent(event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.c:1548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/events/SDL_events.c#L1548) · [SDL_events.h:1261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1261)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5292c08aae2ce79).

- [`io\input\PumpEvents`](../../docs/core_catalog/bindings/io.lm2#L2299)

  Pump the event loop, gathering events from the input devices.

  **Форма вызова:**

  ```lm2
  io\input\sdl\PumpEvents()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_events.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1086) · [SDL_events.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1106)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_736c81f87746ff71).

- [`io\input\PushEvent`](../../docs/core_catalog/bindings/io.lm2#L2364)

  Add an event to the event queue.

  **Результат:** true on success, false if the event was filtered or on failure;
  call SDL_GetError() for more information. A common reason for
  error is the event queue being full.

  **Форма вызова:**

  ```lm2
  io\input\sdl\PushEvent(event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1366) · [SDL_events.h:1398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ea876a78131ed96).

- [`io\input\RegisterEvents`](../../docs/core_catalog/bindings/io.lm2#L1001)

  Allocate a set of user-defined events, and return the beginning event number for that set of events.

  **Результат:** the beginning event number, or 0 if numevents is invalid or if
  there are not enough user-defined events left.

  **Форма вызова:**

  ```lm2
  io\input\sdl\RegisterEvents(numevents := input_numevents)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1581) · [SDL_events.h:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5dab8dfc6cadd020).

- [`io\input\RemoveEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1056)

  Remove an event watch callback added with SDL_AddEventWatch().

  **Форма вызова:**

  ```lm2
  io\input\sdl\RemoveEventWatch(filter := input_filter; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1516) · [SDL_events.h:1531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ea16714a2a148ef).

- [`io\input\WaitEvent`](../../docs/core_catalog/bindings/io.lm2#L2372)

  Wait indefinitely for the next available event.

  **Результат:** true on success or false if there was an error while waiting for
  events; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  io\input\sdl\WaitEvent(event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1312) · [SDL_events.h:1334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1334)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b53ce09f63b4cb45).

- [`io\input\WaitEventTimeout`](../../docs/core_catalog/bindings/io.lm2#L1285)

  Wait until the specified timeout (in milliseconds) for the next available event.

  **Результат:** true if this got an event or false if the timeout elapsed without
  any events available.

  **Форма вызова:**

  ```lm2
  io\input\sdl\WaitEventTimeout(event := input_event; timeoutMS := input_timeoutMS)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1336) · [SDL_events.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1364)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_063d8839948c4b71).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `event`, `buf`, `buflen` | Event — входное событие. GetEventDescription записывает его описание в buf ёмкостью buflen байтов; GetWindowFromEvent возвращает связанное окно. |
| `filter`, `userdata` | Выходные указатели для установленного фильтра событий и данных, передаваемых ему. |

- [`io\input\GetEventDescription`](../../docs/core_catalog/bindings/io.lm2#L1214)

  Generate an English description of an event.

  **Результат:** number of bytes needed for the full string, not counting the
  null-terminator byte.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetEventDescription(event := input_event; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1613) · [SDL_events.h:1643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1643)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81d73f4e47f0f154).

- [`io\input\GetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1271)

  Query the current event filter.

  **Результат:** true on success or false if there is no event filter set.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetEventFilter(filter := input_filter; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1465) · [SDL_events.h:1482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c9c003237eaa239).

- [`io\input\GetWindowFromEvent`](../../docs/core_catalog/bindings/io.lm2#L879)

  Get window associated with an event.

  **Результат:** the associated window on success or NULL if there is none.

  **Форма вызова:**

  ```lm2
  io\input\sdl\GetWindowFromEvent(event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1597) · [SDL_events.h:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1611)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e890c010913ace3d).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `type`, `enabled` | Type выбирает тип события SDL; enabled включает или выключает его поступление. |
| `filter`, `userdata` | Новый фильтр событий и данные для его вызовов; фильтр решает, пропускать ли событие в очередь. |

- [`io\input\SetEventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1198)

  Set the state of processing events by type.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetEventEnabled(type := input_type; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1553) · [SDL_events.h:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1565)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7996478c1d2a781).

- [`io\input\SetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1063)

  Set up a filter to process all events before they are added to the internal event queue.

  **Форма вызова:**

  ```lm2
  io\input\sdl\SetEventFilter(filter := input_filter; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_events.h:1421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1421) · [SDL_events.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1463)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a2221456648e6dd).

[Все группы операторов](../operators.ru.md)
