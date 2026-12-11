# Устройства ввода

Устройства ввода — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io\input`.

События сообщают об изменениях ввода, а запрос состояния возвращает текущее положение, кнопку или ось. Выберите устройство, обработайте события и используйте его шкалы и идентификаторы; gamepad предоставляет стандартную раскладку поверх конкретного joystick.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L410) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`io\input\ClearComposition`](../../docs/core_catalog/bindings/io.lm2#L3403)

  Закройте окно композиции/IME, не отключая подсистему.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ClearComposition`](../../docs/core_catalog/bindings/io.lm2#L3403):**

  ```lm2
  io\input\sdl\ClearComposition(input_window)
  ```

  <a id="worked-capi_6dbbc8528d27c9c3"></a>
  **Пример на LMX · `SDL_ClearComposition`**

  Сохраним ответ `ClearComposition` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag io\input\sdl\ClearComposition(window)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StartTextInput
  са: SDL_StopTextInput

  </details>

  **Реализация C:** [SDL_video.c:5913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5913)

  Источник: [SDL_keyboard.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L520) · [SDL_keyboard.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6dbbc8528d27c9c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ClearComposition](https://wiki.libsdl.org/SDL3/SDL_ClearComposition) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

Name — текстовое имя клавиши для GetKeyFromName; key — SDL_Keycode для обратного преобразования GetKeyName.

- [`io\input\GetKeyFromName`](../../docs/core_catalog/bindings/io.lm2#L1415)

  Получите код ключа от удобочитаемого имени.

  **Результат:** код ключа или `SDLK_UNKNOWN`, если имя не распознано; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetKeyFromName`](../../docs/core_catalog/bindings/io.lm2#L1415):**

  ```lm2
  io\input\sdl\GetKeyFromName(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetKeyFromScancode
  са: SDL_GetKeyName
  са: SDL_GetScancodeFromName

  </details>

  **Реализация C:** [SDL_keymap.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keymap.c&lang=ru#line-1163)

  Источник: [SDL_keyboard.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L342) · [SDL_keyboard.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb789bddde65498a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyFromName](https://wiki.libsdl.org/SDL3/SDL_GetKeyFromName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyName`](../../docs/core_catalog/bindings/io.lm2#L975)

  Получите удобочитаемое имя для ключа.

  **Результат:** string имени ключа, закодированная UTF-8 Z.

  **Форма вызова [`SDL_GetKeyName`](../../docs/core_catalog/bindings/io.lm2#L975):**

  ```lm2
  io\input\sdl\GetKeyName(input_key)
  ```

  <a id="worked-capi_4e0b7d6bcd10dce3"></a>
  **Пример на LMX · `SDL_GetKeyName`**

  Сохраним адрес, возвращённый `GetKeyName`, и проверим его перед обращением к данным.

  ```lm2
  const_char_ptr: address io\input\sdl\GetKeyName(key)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если у ключа нет имени, эта function возвращает пустую string ("").

  Буквы будут представлены в верхнем регистре, если это применимо.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetKeyFromName
  са: SDL_GetKeyFromScancode
  са: SDL_GetScancodeFromKey

  </details>

  **Реализация C:** [SDL_keymap.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keymap.c&lang=ru#line-1105)

  Источник: [SDL_keyboard.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L322) · [SDL_keyboard.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e0b7d6bcd10dce3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyName](https://wiki.libsdl.org/SDL3/SDL_GetKeyName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Клавиши и текстовый ввод

Код клавиши и текстовый ввод имеют отдельные представления; используйте форму нужного вида события.

| Аргументы | Назначение и применение |
| --- | --- |
| `scancode`, `key`, `name` | Scancode обозначает физическую клавишу, key — SDL_Keycode. Name используется для поиска по имени или назначения имени scancode. |
| `modstate`, `key_event` | GetKeyFromScancode получает маску модификаторов и key_event: true для значения в событиях клавиатуры. GetScancodeFromKey, наоборот, записывает требуемые модификаторы через modstate. |
| `instance_id`, `numkeys`, `count` | Instance_id выбирает клавиатуру; count принимает длину списка клавиатур, numkeys — длину возвращённого массива состояний клавиш. |
| `window`, `props` | Window выбирает окно текстового ввода; props задаёт свойства StartTextInputWithProperties. Start/Stop включает и выключает ввод, Active/ScreenKeyboardShown запрашивает состояние. |
| `rect`, `cursor` | SetTextInputArea получает прямоугольник в координатах окна и смещение курсора относительно rect.x. GetTextInputArea записывает эти значения через выходные указатели rect/cursor. |

- [`io\input\GetKeyFromScancode`](../../docs/core_catalog/bindings/io.lm2#L1645)

  Получите код клавиши, соответствующий данному скан-коду, в соответствии с текущей layout клавиатуры.

  **Результат:** SDL_Keycode, соответствующий данному SDL_Scancode.

  **Форма вызова [`SDL_GetKeyFromScancode`](../../docs/core_catalog/bindings/io.lm2#L1645):**

  ```lm2
  io\input\sdl\GetKeyFromScancode(input_scancode input_modstate input_key_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы хотите получить код ключа в том виде, в котором он будет доставлен в ключевых событиях, включая параметры, указанные в SDL_HINT_KEYCODE_OPTIONS, вам следует передать `key_event` как true. В противном случае эта function просто транслирует скан-код на основе заданного состояния модификатора.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetKeyName
  са: SDL_GetScancodeFromKey

  </details>

  **Реализация C:** [SDL_keyboard.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=ru#line-491)

  Источник: [SDL_keyboard.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L216) · [SDL_keyboard.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ac0a8507096d5ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyFromScancode](https://wiki.libsdl.org/SDL3/SDL_GetKeyFromScancode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboardFocus`](../../docs/core_catalog/bindings/io.lm2#L2794)

  Запросите окно, которое в данный момент находится в фокусе клавиатуры.

  **Результат:** окно с фокусом клавиатуры.

  **Форма вызова [`SDL_GetKeyboardFocus`](../../docs/core_catalog/bindings/io.lm2#L2794):**

  ```lm2
  io\input\sdl\GetKeyboardFocus()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_keyboard.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=ru#line-327)

  Источник: [SDL_keyboard.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L117) · [SDL_keyboard.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_72b07aac0378632b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyboardFocus](https://wiki.libsdl.org/SDL3/SDL_GetKeyboardFocus) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboardNameForID`](../../docs/core_catalog/bindings/io.lm2#L953)

  Получить имя клавиатуры.

  **Результат:** имя выбранной клавиатуры или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetKeyboardNameForID`](../../docs/core_catalog/bindings/io.lm2#L953):**

  ```lm2
  io\input\sdl\GetKeyboardNameForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает "", если у клавиатуры нет имени.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetKeyboards

  </details>

  **Реализация C:** [SDL_keyboard.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=ru#line-201)

  Источник: [SDL_keyboard.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L100) · [SDL_keyboard.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_360fe4cc7c93bdcc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyboardNameForID](https://wiki.libsdl.org/SDL3/SDL_GetKeyboardNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboardState`](../../docs/core_catalog/bindings/io.lm2#L3588)

  Получите снимок текущего состояния клавиатуры.

  **Результат:** pointer на array ключевых состояний.

  **Форма вызова [`SDL_GetKeyboardState`](../../docs/core_catalog/bindings/io.lm2#L3588):**

  ```lm2
  io\input\sdl\GetKeyboardState(input_numkeys)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенный pointer является pointer на внутренний array SDL. Он будет действителен в течение всего времени существования приложения и не должен освобождаться вызывающей стороной.

  Элемент array со значением true означает, что клавиша нажата, а значение false означает, что это не так. index в этом array получаются с использованием значений SDL_Scancode.

  Используйте SDL_PumpEvents() для обновления array состояний.

  Эта function дает вам текущее состояние после обработки всех событий, поэтому, если клавиша или кнопка была нажата и отпущена до обработки событий, то нажатое состояние никогда не будет отображаться в вызовах SDL_GetKeyboardState().

  Примечание. Эта function не учитывает, была ли нажата клавиша Shift или нет.

  Обратите внимание, что эта function называется "thread safe,", поскольку вызов ее из двух thread одновременно вернет один и тот же array и что он не будет перераспределен или освобожден без предупреждения, поскольку по мере поступления новых событий содержимое этого array может измениться без предупреждения или какой-либо синхронизации thread. Для приложений, которым необходима точность, лучше использовать ключевые события в queue событий SDL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PumpEvents
  са: SDL_ResetKeyboard

  </details>

  **Реализация C:** [SDL_keyboard.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=ru#line-935)

  Источник: [SDL_keyboard.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L128) · [SDL_keyboard.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8358dbf09a9888e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyboardState](https://wiki.libsdl.org/SDL3/SDL_GetKeyboardState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboards`](../../docs/core_catalog/bindings/io.lm2#L3541)

  Получите список подключенных в данный момент клавиатур.

  **Результат:** array ID instance клавиатур, завершающийся 0, либо NULL при ошибке; дополнительные сведения можно получить вызовом SDL_GetError(). Когда array больше не нужен, его следует освободить через SDL_free().

  **Форма вызова [`SDL_GetKeyboards`](../../docs/core_catalog/bindings/io.lm2#L3541):**

  ```lm2
  io\input\sdl\GetKeyboards(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что это будет включать в себя любое устройство или виртуальный драйвер, который включает в себя функции клавиатуры, включая некоторые мыши, переключатели KVM, кнопки питания материнской платы и т. д. Вам следует дождаться ввода данных от устройства, прежде чем считать его активно используемым.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetKeyboardNameForID
  са: SDL_HasKeyboard

  </details>

  **Реализация C:** [SDL_keyboard.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=ru#line-177)

  Источник: [SDL_keyboard.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L77) · [SDL_keyboard.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df4ba46500c736ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyboards](https://wiki.libsdl.org/SDL3/SDL_GetKeyboards) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetScancodeFromKey`](../../docs/core_catalog/bindings/io.lm2#L1614)

  Получите скан-код, соответствующий данному коду клавиши, в соответствии с текущей layout клавиатуры.

  **Результат:** SDL_Scancode, соответствующий данному SDL_Keycode.

  **Форма вызова [`SDL_GetScancodeFromKey`](../../docs/core_catalog/bindings/io.lm2#L1614):**

  ```lm2
  io\input\sdl\GetScancodeFromKey(input_key input_modstate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что может быть несколько состояний скан-кода + модификатора, которые могут генерировать этот код ключа, при этом будет возвращено первое найденное.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetKeyFromScancode
  са: SDL_GetScancodeName

  </details>

  **Реализация C:** [SDL_keyboard.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=ru#line-521)

  Источник: [SDL_keyboard.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L240) · [SDL_keyboard.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6f244090084ffa0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetScancodeFromKey](https://wiki.libsdl.org/SDL3/SDL_GetScancodeFromKey) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetScancodeFromName`](../../docs/core_catalog/bindings/io.lm2#L1427)

  Получите сканкод от удобочитаемого имени.

  **Результат:** SDL_Scancode или `SDL_SCANCODE_UNKNOWN`, если имя не было распознано; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetScancodeFromName`](../../docs/core_catalog/bindings/io.lm2#L1427):**

  ```lm2
  io\input\sdl\GetScancodeFromName(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetKeyFromName
  са: SDL_GetScancodeFromKey
  са: SDL_GetScancodeName

  </details>

  **Реализация C:** [SDL_keymap.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keymap.c&lang=ru#line-1083)

  Источник: [SDL_keyboard.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L305) · [SDL_keyboard.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6431c9f46da24435).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetScancodeFromName](https://wiki.libsdl.org/SDL3/SDL_GetScancodeFromName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1123)

  Получите удобочитаемое имя для сканкода.

  **Результат:** pointer на имя сканкода. Если у скан-кода нет имени, эта function возвращает пустую string ("").

  **Форма вызова [`SDL_GetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1123):**

  ```lm2
  io\input\sdl\GetScancodeName(input_scancode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Внимание**. Возвращаемое имя по своей конструкции нестабильно на разных платформах. имя `SDL_SCANCODE_LGUI` — "Left GUI" в Linux, но «Левая Windows» в Microsoft Windows, а некоторые скан-коды, такие как `SDL_SCANCODE_NONUSBACKSLASH`, вообще не имеют никакого имени. Существуют даже сканкоды с одинаковыми именами, например. `SDL_SCANCODE_RETURN` и `SDL_SCANCODE_RETURN2` (оба называются "Return"). Поэтому эта function не подходит для создания стабильного кросс-платформенного двустороннего сопоставления между string и скан-кодами.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetScancodeFromKey
  са: SDL_GetScancodeFromName
  са: SDL_SetScancodeName

  </details>

  **Реализация C:** [SDL_keymap.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keymap.c&lang=ru#line-1066)

  Источник: [SDL_keyboard.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L279) · [SDL_keyboard.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9505d0cd4f11c22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetScancodeName](https://wiki.libsdl.org/SDL3/SDL_GetScancodeName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2574)

  Получите область, используемую для ввода текста в Юникоде.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2574):**

  ```lm2
  io\input\sdl\GetTextInputArea(input_window input_rect input_cursor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает значения, ранее установленные функцией SDL_SetTextInputArea().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetTextInputArea

  </details>

  **Реализация C:** [SDL_video.c:5900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5900)

  Источник: [SDL_keyboard.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L559) · [SDL_keyboard.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_840d8d2c71697fc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTextInputArea](https://wiki.libsdl.org/SDL3/SDL_GetTextInputArea) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2708)

  Возвращает информацию о том, подключена ли в данный момент клавиатура.

  **Результат:** true, если клавиатура подключена, в противном случае — false.

  **Форма вызова [`SDL_HasKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2708):**

  ```lm2
  io\input\sdl\HasKeyboard()
  ```

  <a id="worked-capi_7f7a1620a0dc5748"></a>
  **Пример на LMX · `SDL_HasKeyboard`**

  Сохраним ответ `HasKeyboard` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag io\input\sdl\HasKeyboard()
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetKeyboards

  </details>

  **Реализация C:** [SDL_keyboard.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=ru#line-172)

  Источник: [SDL_keyboard.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L64) · [SDL_keyboard.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f7a1620a0dc5748).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasKeyboard](https://wiki.libsdl.org/SDL3/SDL_HasKeyboard) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/io.lm2#L2722)

  Проверьте, поддерживает ли платформа экранную клавиатуру.

  **Результат:** true, если платформа поддерживает экранную клавиатуру, или false, если нет.

  **Форма вызова [`SDL_HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/io.lm2#L2722):**

  ```lm2
  io\input\sdl\HasScreenKeyboardSupport()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StartTextInput
  са: SDL_ScreenKeyboardShown

  </details>

  **Реализация C:** [SDL_video.c:5923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5923)

  Источник: [SDL_keyboard.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L580) · [SDL_keyboard.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7072fcd51df93aaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasScreenKeyboardSupport](https://wiki.libsdl.org/SDL3/SDL_HasScreenKeyboardSupport) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ResetKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2821)

  Очистите состояние клавиатуры.

  **Форма вызова [`SDL_ResetKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2821):**

  ```lm2
  io\input\sdl\ResetKeyboard()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function будет генерировать события нажатия клавиш для всех нажатых клавиш.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetKeyboardState

  </details>

  **Реализация C:** [SDL_keyboard.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=ru#line-224)

  Источник: [SDL_keyboard.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L168) · [SDL_keyboard.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c77a6b81ccfa87d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ResetKeyboard](https://wiki.libsdl.org/SDL3/SDL_ResetKeyboard) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ScreenKeyboardShown`](../../docs/core_catalog/bindings/io.lm2#L3417)

  Проверьте, отображается ли экранная клавиатура для данного окна.

  **Результат:** true, если экранная клавиатура отображается, или false, если нет.

  **Форма вызова [`SDL_ScreenKeyboardShown`](../../docs/core_catalog/bindings/io.lm2#L3417):**

  ```lm2
  io\input\sdl\ScreenKeyboardShown(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasScreenKeyboardSupport

  </details>

  **Реализация C:** [SDL_video.c:5931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5931)

  Источник: [SDL_keyboard.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L595) · [SDL_keyboard.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L607)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0ecf0161fe6a269).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ScreenKeyboardShown](https://wiki.libsdl.org/SDL3/SDL_ScreenKeyboardShown) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1660)

  Установите удобочитаемое имя для сканкода.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1660):**

  ```lm2
  io\input\sdl\SetScancodeName(input_scancode input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetScancodeName

  </details>

  **Реализация C:** [SDL_keymap.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keymap.c&lang=ru#line-1056)

  Источник: [SDL_keyboard.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L261) · [SDL_keyboard.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a09aeab3a81af3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetScancodeName](https://wiki.libsdl.org/SDL3/SDL_SetScancodeName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2591)

  Установите область, используемую для ввода текста в Юникоде.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2591):**

  ```lm2
  io\input\sdl\SetTextInputArea(input_window input_rect input_cursor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Собственные method ввода могут размещать окно с предложениями слов рядом с курсором, не закрывая вводимый текст.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTextInputArea
  са: SDL_StartTextInput

  </details>

  **Реализация C:** [SDL_video.c:5880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5880)

  Источник: [SDL_keyboard.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L536) · [SDL_keyboard.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c8d853dc1163a97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTextInputArea](https://wiki.libsdl.org/SDL3/SDL_SetTextInputArea) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StartTextInput`](../../docs/core_catalog/bindings/io.lm2#L3424)

  Начните принимать события ввода текста в формате Unicode в окне.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StartTextInput`](../../docs/core_catalog/bindings/io.lm2#L3424):**

  ```lm2
  io\input\sdl\StartTextInput(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function позволит вводить текст (события SDL_EVENT_TEXT_INPUT и SDL_EVENT_TEXT_EDITING) в указанном окне. Пожалуйста, используйте эту function в сочетании с SDL_StopTextInput().

  События ввода текста не принимаются по умолчанию.

  На некоторых платформах при использовании этой function отображается экранная клавиатура и/или активируется IME, что может предотвратить передачу некоторых событий нажатия клавиш.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetTextInputArea
  са: SDL_StartTextInputWithProperties
  са: SDL_StopTextInput
  са: SDL_TextInputActive

  </details>

  **Реализация C:** [SDL_video.c:5805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5805)

  Источник: [SDL_keyboard.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L359) · [SDL_keyboard.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5bf5495e7317546e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StartTextInput](https://wiki.libsdl.org/SDL3/SDL_StartTextInput) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StartTextInputWithProperties`](../../docs/core_catalog/bindings/io.lm2#L2530)

  Начните принимать события ввода текста в Юникоде в окне со свойствами, описывающими ввод.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StartTextInputWithProperties`](../../docs/core_catalog/bindings/io.lm2#L2530):**

  ```lm2
  io\input\sdl\StartTextInputWithProperties(input_window input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function позволит вводить текст (события SDL_EVENT_TEXT_INPUT и SDL_EVENT_TEXT_EDITING) в указанном окне. Пожалуйста, используйте эту function в сочетании с SDL_StopTextInput().

  События ввода текста не принимаются по умолчанию.

  На некоторых платформах при использовании этой function отображается экранная клавиатура и/или активируется IME, что может предотвратить передачу некоторых событий нажатия клавиш.

  Вот поддерживаемые свойства:

  - `SDL_PROP_TEXTINPUT_TYPE_NUMBER` — значение SDL_TextInputType, описывающее вводимый текст, по умолчанию — SDL_TEXTINPUT_TYPE_TEXT.
  - `SDL_PROP_TEXTINPUT_CAPITALIZATION_NUMBER` - an. Значение SDL_Capitalization, описывающее, как текст должен быть написан с заглавной буквы, по умолчанию — SDL_CAPITALIZE_SENTENCES для обычного ввода текста, SDL_CAPITALIZE_WORDS для SDL_TEXTINPUT_TYPE_TEXT_NAME, и SDL_CAPITALIZE_NONE для address электронной почты, имен пользователей и паролей.
  - `SDL_PROP_TEXTINPUT_AUTOCORRECT_BOOLEAN` — значение true для включения автозаполнения и автокоррекции, по умолчанию — true.
  - `SDL_PROP_TEXTINPUT_MULTILINE_BOOLEAN` - true, если разрешено несколько строк текста. По умолчанию это значение равно true, если SDL_HINT_RETURN_KEY_HIDES_IME равно "0" или не установлено, и по умолчанию равно false, если SDL_HINT_RETURN_KEY_HIDES_IME равно "1".

  На Android вы можете напрямую указать type ввода:

  - `SDL_PROP_TEXTINPUT_ANDROID_INPUTTYPE_NUMBER` - используемый type ввода текста, переопределяющий другие свойства. Это задокументировано в https://developer.android.com/reference/android/text/InputType.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetTextInputArea
  са: SDL_StartTextInput
  са: SDL_StopTextInput
  са: SDL_TextInputActive

  </details>

  **Реализация C:** [SDL_video.c:5810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5810)

  Источник: [SDL_keyboard.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L430) · [SDL_keyboard.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_918091dbb44f9e57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StartTextInputWithProperties](https://wiki.libsdl.org/SDL3/SDL_StartTextInputWithProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopTextInput`](../../docs/core_catalog/bindings/io.lm2#L3431)

  Прекратите получать любые события ввода текста в окне.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StopTextInput`](../../docs/core_catalog/bindings/io.lm2#L3431):**

  ```lm2
  io\input\sdl\StopTextInput(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если SDL_StartTextInput() показывал экранную клавиатуру, эта function скроет ее.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StartTextInput

  </details>

  **Реализация C:** [SDL_video.c:5859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5859)

  Источник: [SDL_keyboard.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L502) · [SDL_keyboard.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff9db53d69aa1e94).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StopTextInput](https://wiki.libsdl.org/SDL3/SDL_StopTextInput) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\TextInputActive`](../../docs/core_catalog/bindings/io.lm2#L3438)

  Проверьте, включены ли события ввода текста в Юникоде для окна.

  **Результат:** true, если события ввода текста включены, иначе false.

  **Форма вызова [`SDL_TextInputActive`](../../docs/core_catalog/bindings/io.lm2#L3438):**

  ```lm2
  io\input\sdl\TextInputActive(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StartTextInput

  </details>

  **Реализация C:** [SDL_video.c:5852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5852)

  Источник: [SDL_keyboard.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L488) · [SDL_keyboard.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd121a7dbc5c20a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_TextInputActive](https://wiki.libsdl.org/SDL3/SDL_TextInputActive) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Без аргументов. Возвращает текущую маску модификаторов клавиатуры SDL_Keymod.

- [`io\input\GetModState`](../../docs/core_catalog/bindings/io.lm2#L2670)

  Получите текущее состояние модификатора клавиши для клавиатуры.

  **Результат:** комбинация клавиш-модификаторов клавиатуры OR.

  **Форма вызова [`SDL_GetModState`](../../docs/core_catalog/bindings/io.lm2#L2670):**

  ```lm2
  io\input\sdl\GetModState()
  ```

  <a id="worked-capi_c4dd0821b877ea31"></a>
  **Пример на LMX · `SDL_GetModState`**

  Соберём входные данные для `GetModState` в одном описании метода.

  ```lm2
  ReadGetModState:
      return: io\input\sdl\SDL_Keymod
      run:
          return: io\input\sdl\GetModState()
  ```

  При вызове `run` получим значение типа `SDL_Keymod`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetKeyboardState
  са: SDL_SetModState

  </details>

  **Реализация C:** [SDL_keyboard.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=ru#line-945)

  Источник: [SDL_keyboard.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L181) · [SDL_keyboard.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4dd0821b877ea31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetModState](https://wiki.libsdl.org/SDL3/SDL_GetModState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Modstate — новая маска модификаторов SDL_Keymod, сохраняемая как текущее состояние.

- [`io\input\SetModState`](../../docs/core_catalog/bindings/io.lm2#L995)

  Установите текущее состояние модификатора клавиши для клавиатуры.

  **Форма вызова [`SDL_SetModState`](../../docs/core_catalog/bindings/io.lm2#L995):**

  ```lm2
  io\input\sdl\SetModState(input_modstate)
  ```

  <a id="worked-capi_ae0437e300527836"></a>
  **Пример на LMX · `SDL_SetModState`**

  Вызовем `SetModState` только при изменении настроек.

  ```lm2
  if: settingsChanged
      io\input\sdl\SetModState(modstate)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратный вариант SDL_GetModState(), SDL_SetModState()  позволяет вам навязывать состояния клавиш-модификаторов вашему приложению. Просто передайте желаемые состояния модификатора в `modstate`. Это значение может представлять собой поразрядную комбинацию OR значений SDL_Keymod.

  Это не меняет состояние клавиатуры, а только flag модификатора клавиши, о которых сообщает SDL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetModState

  </details>

  **Реализация C:** [SDL_keyboard.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=ru#line-952)

  Источник: [SDL_keyboard.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L195) · [SDL_keyboard.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_keyboard.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae0437e300527836).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetModState](https://wiki.libsdl.org/SDL3/SDL_SetModState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`io\input\CaptureMouse`](../../docs/core_catalog/bindings/io.lm2#L2644)

  Захват мыши и отслеживание ввода за пределами окна SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CaptureMouse`](../../docs/core_catalog/bindings/io.lm2#L2644):**

  ```lm2
  io\input\sdl\CaptureMouse(input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Захват позволяет вашему приложению получать события мыши глобально, а не только в вашем окне. Не все видеоцели поддерживают эту function. Когда захват включен, текущее окно будет получать все события мыши, но в отличие от относительного режима курсор не изменяется и не ограничивается вашим окном.

  Эта function также может запрещать ввод данных с помощью мыши в другие окна — как в вашем приложении, так и в других окнах системы — поэтому вам следует использовать эту function с осторожностью и небольшими порциями. Например, вам может потребоваться отслеживать мышь, пока пользователь что-то перетаскивает, пока пользователь не отпустит кнопку мыши. Не рекомендуется захватывать мышь в течение длительного периода времени, например, все время работы приложения. Для этого вам, вероятно, следует использовать SDL_SetWindowRelativeMouseMode() или SDL_SetWindowMouseGrab(), в зависимости от ваших целей.

  Во время захвата события мыши по-прежнему сообщают координаты относительно текущего (переднего плана) окна, но эти координаты могут находиться за пределами окна (включая отрицательные значения). Захват разрешен только для окна переднего плана. Если окно теряет фокус во время захвата, захват будет отключен автоматически.

  Пока захват включен, в текущем окне будет установлен flag `SDL_WINDOW_MOUSE_CAPTURE`.

  Обратите внимание, что SDL попытается выполнить "auto capture" мышь, пока пользователь нажимает кнопку; это сделано для того, чтобы попытаться сделать поведение мыши более согласованным на разных платформах и справиться с распространенным случаем, когда пользователь перетаскивает мышь за пределы окна. Это означает, что если вы вызываете SDL_CaptureMouse() только для того, чтобы справиться с этой ситуацией, вам не нужно этого делать (хотя это безопасно). Если это вызывает проблемы в вашем приложении, вы можете отключить автоматический захват, установив подсказку `SDL_HINT_MOUSE_AUTO_CAPTURE` на ноль.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGlobalMouseState

  </details>

  **Реализация C:** [SDL_mouse.c:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1482)

  Источник: [SDL_mouse.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L492) · [SDL_mouse.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5b64df7b2c0c91f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CaptureMouse](https://wiki.libsdl.org/SDL3/SDL_CaptureMouse) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CursorVisible`](../../docs/core_catalog/bindings/io.lm2#L2680)

  Возвращает, отображается ли курсор в данный момент.

  **Результат:** `true`, если курсор отображается, или `false`, если курсор скрыт.

  **Форма вызова [`SDL_CursorVisible`](../../docs/core_catalog/bindings/io.lm2#L2680):**

  ```lm2
  io\input\sdl\CursorVisible()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HideCursor
  са: SDL_ShowCursor

  </details>

  **Реализация C:** [SDL_mouse.c:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1951)

  Источник: [SDL_mouse.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L792) · [SDL_mouse.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97116dbd30d7627b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CursorVisible](https://wiki.libsdl.org/SDL3/SDL_CursorVisible) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasMouse`](../../docs/core_catalog/bindings/io.lm2#L2715)

  Возвращает информацию о том, подключена ли в данный момент мышь.

  **Результат:** true, если мышь подключена, в противном случае — false.

  **Форма вызова [`SDL_HasMouse`](../../docs/core_catalog/bindings/io.lm2#L2715):**

  ```lm2
  io\input\sdl\HasMouse()
  ```

  <a id="worked-capi_5bff44e04e67d691"></a>
  **Пример на LMX · `SDL_HasMouse`**

  Сохраним ответ `HasMouse` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag io\input\sdl\HasMouse()
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetMice

  </details>

  **Реализация C:** [SDL_mouse.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-393)

  Источник: [SDL_mouse.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L215) · [SDL_mouse.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5bff44e04e67d691).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasMouse](https://wiki.libsdl.org/SDL3/SDL_HasMouse) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HideCursor`](../../docs/core_catalog/bindings/io.lm2#L2729)

  Скрыть курсор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_HideCursor`](../../docs/core_catalog/bindings/io.lm2#L2729):**

  ```lm2
  io\input\sdl\HideCursor()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CursorVisible
  са: SDL_ShowCursor

  </details>

  **Реализация C:** [SDL_mouse.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1940)

  Источник: [SDL_mouse.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L777) · [SDL_mouse.h:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51f0ab7c36d43939).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HideCursor](https://wiki.libsdl.org/SDL3/SDL_HideCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ShowCursor`](../../docs/core_catalog/bindings/io.lm2#L2757)

  Покажите курсор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowCursor`](../../docs/core_catalog/bindings/io.lm2#L2757):**

  ```lm2
  io\input\sdl\ShowCursor()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CursorVisible
  са: SDL_HideCursor

  </details>

  **Реализация C:** [SDL_mouse.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1924)

  Источник: [SDL_mouse.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L762) · [SDL_mouse.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6fe18f9ca4658dcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowCursor](https://wiki.libsdl.org/SDL3/SDL_ShowCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WarpMouseGlobal`](../../docs/core_catalog/bindings/io.lm2#L1477)

  Переместите указатель мыши в заданную позицию в глобальном пространстве экрана.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_WarpMouseGlobal`](../../docs/core_catalog/bindings/io.lm2#L1477):**

  ```lm2
  io\input\sdl\WarpMouseGlobal(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function генерирует событие движения мыши.

  Сбой этой function обычно означает, что она не поддерживается платформой.

  Обратите внимание, что эта function будет работать успешно, но на самом деле не будет перемещать мышь при использовании через Microsoft Remote Desktop.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_WarpMouseInWindow

  </details>

  **Реализация C:** [SDL_mouse.c:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1347)

  Источник: [SDL_mouse.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L408) · [SDL_mouse.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8ed05408431e634).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WarpMouseGlobal](https://wiki.libsdl.org/SDL3/SDL_WarpMouseGlobal) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WarpMouseInWindow`](../../docs/core_catalog/bindings/io.lm2#L2544)

  Переместите курсор мыши в заданную позицию в окне.

  **Форма вызова [`SDL_WarpMouseInWindow`](../../docs/core_catalog/bindings/io.lm2#L2544):**

  ```lm2
  io\input\sdl\WarpMouseInWindow(input_window input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function генерирует событие движения мыши, если относительный режим не включен. Если относительный режим включен, вы можете принудительно использовать события мыши для деформации, установив подсказку SDL_HINT_MOUSE_RELATIVE_WARP_MOTION.

  Обратите внимание, что эта function будет работать успешно, но на самом деле не будет перемещать мышь при использовании через Microsoft Remote Desktop.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_WarpMouseGlobal

  </details>

  **Реализация C:** [SDL_mouse.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1339)

  Источник: [SDL_mouse.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L384) · [SDL_mouse.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a101f5e59286f219).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WarpMouseInWindow](https://wiki.libsdl.org/SDL3/SDL_WarpMouseInWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `mask`, `w`, `h` | CreateCursor читает два битовых массива на w × h пикселей: цвет data и маску mask. Ширина w кратна 8, биты упакованы по строкам. |
| `frames`, `frame_count`, `surface` | CreateColorCursor получает изображение surface. CreateAnimatedCursor читает массив frames из frame_count описаний кадров с их длительностями. |
| `hot_x`, `hot_y` | Положение активной точки внутри изображения в пикселях: 0 ≤ hot_x < ширина, 0 ≤ hot_y < высота. |
| `id` | SDL_SystemCursor выбирает стандартный системный курсор. |

- [`io\input\CreateAnimatedCursor`](../../docs/core_catalog/bindings/io.lm2#L1705)

  Создайте анимированный цветной курсор.

  **Результат:** новый курсор в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateAnimatedCursor`](../../docs/core_catalog/bindings/io.lm2#L1705):**

  ```lm2
  io\input\sdl\CreateAnimatedCursor(input_frames input_frame_count input_hot_x input_hot_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анимированные курсоры состоят из последовательного array frame, заданных как поверхности и длительности в array структур SDL_CursorFrameInfo. Координаты горячей точки универсальны для всех frame, и все frame должны иметь одинаковые размеры.

  Длительность frame указывается в миллисекундах. Длительность 0 подразумевает бесконечное время frame, и анимация остановится на этом frame. Чтобы создать однокадровую анимацию, установите продолжительность последнего frame последовательности 0.

  Если этой function передаются поверхности с альтернативными представлениями, добавленными с помощью SDL_AddSurfaceAlternateImage(), поверхности будут интерпретироваться как содержимое, которое будет использоваться для масштаба отображения 100%, а альтернативные представления будут использоваться для ситуаций с высоким DPI. Например, если исходные поверхности имеют размер 32x32, то на дисплее macOS 2x или масштабе дисплея 200% в Windows будет использоваться версия изображения 64x64, если она доступна.

  Если соответствующая версия изображения недоступна, ближайшее изображение большего размера будет уменьшено до соответствующего размера и использовано вместо него, если оно доступно. В противном случае ближайшее изображение меньшего размера будет увеличено и вместо него будет использовано.

  Если базовая платформа не поддерживает анимированные курсоры, эта function вернется к созданию статического цветного курсора, используя первый frame последовательности.

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_AddSurfaceAlternateImage
  са: SDL_CreateCursor
  са: SDL_CreateColorCursor
  са: SDL_CreateSystemCursor
  са: SDL_DestroyCursor
  са: SDL_SetCursor

  </details>

  **Реализация C:** [SDL_mouse.c:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1631)

  Источник: [SDL_mouse.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L626) · [SDL_mouse.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L672)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbc68503925a1364).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateAnimatedCursor](https://wiki.libsdl.org/SDL3/SDL_CreateAnimatedCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateColorCursor`](../../docs/core_catalog/bindings/io.lm2#L2516)

  Создайте цветной курсор.

  **Результат:** новый курсор в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateColorCursor`](../../docs/core_catalog/bindings/io.lm2#L2516):**

  ```lm2
  io\input\sdl\CreateColorCursor(input_surface input_hot_x input_hot_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если этой function передается поверхность с альтернативными представлениями, добавленными с помощью SDL_AddSurfaceAlternateImage(), поверхность будет интерпретироваться как содержимое, которое будет использоваться для масштаба отображения 100%, а альтернативные представления будут использоваться для ситуаций с высоким DPI, если SDL_HINT_MOUSE_DPI_SCALE_CURSORS включен. Например, если исходная поверхность имеет размер 32x32, то на дисплее macOS 2x или масштабе дисплея 200% в Windows будет использоваться версия изображения 64x64, если она доступна.

  Если соответствующая версия изображения недоступна, ближайшее изображение большего размера будет уменьшено до соответствующего размера и использовано вместо него, если оно доступно. В противном случае ближайшее изображение меньшего размера будет увеличено и вместо него будет использовано.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddSurfaceAlternateImage
  са: SDL_CreateAnimatedCursor
  са: SDL_CreateCursor
  са: SDL_CreateSystemCursor
  са: SDL_DestroyCursor
  са: SDL_SetCursor

  </details>

  **Реализация C:** [SDL_mouse.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1735)

  Источник: [SDL_mouse.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L590) · [SDL_mouse.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6af18f3e93d96b93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateColorCursor](https://wiki.libsdl.org/SDL3/SDL_CreateColorCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateCursor`](../../docs/core_catalog/bindings/io.lm2#L2632)

  Создайте курсор, используя указанные растровые данные и mask (в format MSB).

  **Результат:** новый курсор с указанными parameter в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateCursor`](../../docs/core_catalog/bindings/io.lm2#L2632):**

  ```lm2
  io\input\sdl\CreateCursor(input_data input_mask input_w input_h input_hot_x input_hot_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `mask` должен быть в format MSB (самый значащий bit).

  Ширина курсора (`w`) должна быть кратна bit 8.

  Курсор создается черно-белым в соответствии со следующим:

  - данные=0, mask=1: белый
  - данные=1, mask=1: черный
  - данные=0, mask=0: прозрачный
  - data=1, mask=0: инвертированный цвет, если возможно, черный, если нет.

  Курсоры, созданные с помощью этой function, необходимо освободить с помощью SDL_DestroyCursor().

  Если вы хотите иметь цветной курсор или создать курсор на основе SDL_Surface, вам следует использовать SDL_CreateColorCursor(). Альтернативно вы можете скрыть курсор и нарисовать свой собственный в рамках рендеринга игры, но он будет привязан к частоте кадров.

  Кроме того, доступен SDL_CreateSystemCursor(), который предоставляет на выбор несколько готовых системных курсоров.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateAnimatedCursor
  са: SDL_CreateColorCursor
  са: SDL_CreateSystemCursor
  са: SDL_DestroyCursor
  са: SDL_SetCursor

  </details>

  **Реализация C:** [SDL_mouse.c:1509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1509)

  Источник: [SDL_mouse.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L540) · [SDL_mouse.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9745ec2ea8f15b9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateCursor](https://wiki.libsdl.org/SDL3/SDL_CreateCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateSystemCursor`](../../docs/core_catalog/bindings/io.lm2#L1165)

  Создайте системный курсор.

  **Результат:** курсор в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateSystemCursor`](../../docs/core_catalog/bindings/io.lm2#L1165):**

  ```lm2
  io\input\sdl\CreateSystemCursor(input_id)
  ```

  <a id="worked-capi_969d47d23db58ec1"></a>
  **Пример на LMX · `SDL_CreateSystemCursor`**

  Сохраним адрес, возвращённый `CreateSystemCursor`, и проверим его перед обращением к данным.

  ```lm2
  @io\input\sdl\SDL_Cursor: address io\input\sdl\CreateSystemCursor(id)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroyCursor

  </details>

  **Реализация C:** [SDL_mouse.c:1781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1781)

  Источник: [SDL_mouse.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L677) · [SDL_mouse.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_969d47d23db58ec1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateSystemCursor](https://wiki.libsdl.org/SDL3/SDL_CreateSystemCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Cursor — созданный SDL-курсор, память которого освобождается.

- [`io\input\DestroyCursor`](../../docs/core_catalog/bindings/io.lm2#L2860)

  Освободите ранее созданный курсор.

  **Форма вызова [`SDL_DestroyCursor`](../../docs/core_catalog/bindings/io.lm2#L2860):**

  ```lm2
  io\input\sdl\DestroyCursor(input_cursor)
  ```

  <a id="worked-capi_e61edc4629b4fbe4"></a>
  **Пример на LMX · `SDL_DestroyCursor`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      io\input\sdl\DestroyCursor(cursor)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `DestroyCursor`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте эту function, чтобы освободить ресурсы курсора, созданные с помощью SDL_CreateCursor(),
  SDL_CreateColorCursor()  или SDL_CreateSystemCursor().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateAnimatedCursor
  са: SDL_CreateColorCursor
  са: SDL_CreateCursor
  са: SDL_CreateSystemCursor

  </details>

  **Реализация C:** [SDL_mouse.c:1885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1885)

  Источник: [SDL_mouse.h:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L743) · [SDL_mouse.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e61edc4629b4fbe4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyCursor](https://wiki.libsdl.org/SDL3/SDL_DestroyCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `x`, `y` | Выходные указатели. GetGlobalMouseState возвращает экранную позицию, GetMouseState — позицию в окне с фокусом, GetRelativeMouseState — накопленное смещение с предыдущего вызова. |
| `window` | Окно, у которого запрашивается относительный режим мыши. |
| `count` | Выходная длина массива ID мышей, возвращённого GetMice. |

GetCursor/GetDefaultCursor/GetMouseFocus вызываются без аргументов и возвращают текущий курсор, курсор по умолчанию или окно с фокусом мыши.

- [`io\input\GetCursor`](../../docs/core_catalog/bindings/io.lm2#L2767)

  Получите активный курсор.

  **Результат:** активный курсор или NULL, если мыши нет.

  **Форма вызова [`SDL_GetCursor`](../../docs/core_catalog/bindings/io.lm2#L2767):**

  ```lm2
  io\input\sdl\GetCursor()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает pointer на текущий курсор, принадлежащий библиотеке. Нет необходимости освобождать курсор с помощью SDL_DestroyCursor().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetCursor

  </details>

  **Реализация C:** [SDL_mouse.c:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1865)

  Источник: [SDL_mouse.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L712) · [SDL_mouse.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L726)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f524abb6fc123315).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCursor](https://wiki.libsdl.org/SDL3/SDL_GetCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetDefaultCursor`](../../docs/core_catalog/bindings/io.lm2#L2774)

  Получите курсор по умолчанию.

  **Результат:** курсор по умолчанию в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDefaultCursor`](../../docs/core_catalog/bindings/io.lm2#L2774):**

  ```lm2
  io\input\sdl\GetDefaultCursor()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вам не обязательно вызывать SDL_DestroyCursor() для return value, но это безопасно.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_mouse.c:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1875)

  Источник: [SDL_mouse.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L728) · [SDL_mouse.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L741)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_541dcd8c2b6b9899).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDefaultCursor](https://wiki.libsdl.org/SDL3/SDL_GetDefaultCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGlobalMouseState`](../../docs/core_catalog/bindings/io.lm2#L3478)

  Запросите у платформы состояние асинхронной кнопки мыши и положение курсора платформы относительно рабочего стола.

  **Результат:** bitmask состояния кнопки 32, которую можно побитово сравнить с макросом SDL_BUTTON_MASK(X).

  **Форма вызова [`SDL_GetGlobalMouseState`](../../docs/core_catalog/bindings/io.lm2#L3478):**

  ```lm2
  io\input\sdl\GetGlobalMouseState(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function немедленно запрашивает у платформы самое последнее асинхронное состояние, что обходится дороже, чем получение кэшированного состояния SDL с помощью SDL_GetMouseState().

  Передача pointer, отличных от NULL, в `x` или `y` приведет к записи пункта назначения с соответствующими координатами x или y относительно рабочего стола.

  В относительном режиме положение курсора платформы обычно противоречит положению курсора SDL, рассчитанному вручную с помощью SDL_GetMouseState() и SDL_GetWindowPosition.

  Эта function может быть полезна, если вам нужно отслеживать мышь за пределами определенного окна, а SDL_CaptureMouse() не соответствует вашим потребностям. Например, это может быть полезно, если вам нужно отслеживать мышь во время перетаскивания окна, где координаты относительно окна могут не всегда синхронизироваться.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CaptureMouse
  са: SDL_GetMouseState
  са: SDL_GetGlobalMouseState

  </details>

  **Реализация C:** [SDL_mouse.c:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1228)

  Источник: [SDL_mouse.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L312) · [SDL_mouse.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3ba5e3dcfcea516).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGlobalMouseState](https://wiki.libsdl.org/SDL3/SDL_GetGlobalMouseState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMice`](../../docs/core_catalog/bindings/io.lm2#L3553)

  Получите список подключенных в данный момент мышей.

  **Результат:** array mouse instance IDs, завершающийся 0, либо NULL при ошибке; подробности даёт SDL_GetError(). Когда array больше не нужен, его следует освободить вызовом SDL_free().

  **Форма вызова [`SDL_GetMice`](../../docs/core_catalog/bindings/io.lm2#L3553):**

  ```lm2
  io\input\sdl\GetMice(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что сюда входят любые устройства или виртуальные драйверы, поддерживающие функции мыши, включая некоторые игровые контроллеры, переключатели KVM и т. д.
  Вам следует дождаться ввода данных от устройства, прежде чем считать его активно используемым.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetMouseNameForID
  са: SDL_HasMouse

  </details>

  **Реализация C:** [SDL_mouse.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-398)

  Источник: [SDL_mouse.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L228) · [SDL_mouse.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9af0af1e71b0efb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMice](https://wiki.libsdl.org/SDL3/SDL_GetMice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMouseFocus`](../../docs/core_catalog/bindings/io.lm2#L2801)

  Получите окно, которое в данный момент находится в фокусе мыши.

  **Результат:** окно с фокусом мыши.

  **Форма вызова [`SDL_GetMouseFocus`](../../docs/core_catalog/bindings/io.lm2#L2801):**

  ```lm2
  io\input\sdl\GetMouseFocus()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_mouse.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-543)

  Источник: [SDL_mouse.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L268) · [SDL_mouse.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17e6fd41e3e61288).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMouseFocus](https://wiki.libsdl.org/SDL3/SDL_GetMouseFocus) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMouseState`](../../docs/core_catalog/bindings/io.lm2#L3488)

  Запросите cache SDL для синхронного состояния кнопки мыши и положения курсора SDL относительно окна.

  **Результат:** bitmask состояния кнопки 32, которую можно побитово сравнить с макросом SDL_BUTTON_MASK(X).

  **Форма вызова [`SDL_GetMouseState`](../../docs/core_catalog/bindings/io.lm2#L3488):**

  ```lm2
  io\input\sdl\GetMouseState(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает кэшированное синхронное состояние в том виде, в котором SDL понимает его из последней перекачки queue событий.

  Чтобы запросить у платформы немедленное асинхронное состояние, используйте SDL_GetGlobalMouseState.

  Передача pointer, отличных от NULL, в `x` или `y` запишет пункт назначения с соответствующими координатами x или y относительно сфокусированного окна.

  В относительном режиме положение курсора SDL обычно противоречит положению курсора платформы, рассчитанному вручную с помощью SDL_GetGlobalMouseState() и SDL_GetWindowPosition.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGlobalMouseState
  са: SDL_GetRelativeMouseState

  </details>

  **Реализация C:** [SDL_mouse.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1200)

  Источник: [SDL_mouse.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L279) · [SDL_mouse.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5860432ed39cff35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMouseState](https://wiki.libsdl.org/SDL3/SDL_GetMouseState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetRelativeMouseState`](../../docs/core_catalog/bindings/io.lm2#L3496)

  Запросите cache SDL на предмет синхронного состояния кнопки мыши и накопленной разницы мыши с момента последнего вызова.

  **Результат:** bitmask состояния кнопки 32, которую можно побитово сравнить с макросом SDL_BUTTON_MASK(X).

  **Форма вызова [`SDL_GetRelativeMouseState`](../../docs/core_catalog/bindings/io.lm2#L3496):**

  ```lm2
  io\input\sdl\GetRelativeMouseState(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает кэшированное синхронное состояние в том виде, в котором SDL понимает его из последней перекачки queue событий.

  Чтобы запросить у платформы немедленное асинхронное состояние, используйте SDL_GetGlobalMouseState.

  Передача pointer, отличных от NULL, в `x` или `y` запишет пункт назначения с соответствующими дельтами x или y, накопленными с момента последнего вызова этой function (или с момента инициализации события).

  Эта function полезна для снижения накладных расходов за счет обработки относительных входных данных мыши за один проход для каждого frame, а не индивидуально для каждого события, за счет потери порядка между событиями внутри frame (например, быстрое нажатие и отпускание кнопки в одном и том же frame).

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetMouseState
  са: SDL_GetGlobalMouseState

  </details>

  **Реализация C:** [SDL_mouse.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1213)

  Источник: [SDL_mouse.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L349) · [SDL_mouse.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4287e808bf873bf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRelativeMouseState](https://wiki.libsdl.org/SDL3/SDL_GetRelativeMouseState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L3410)

  Запросить, включен ли относительный режим мыши для окна.

  **Результат:** true, если относительный режим включен для окна, или false в противном случае.

  **Форма вызова [`SDL_GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L3410):**

  ```lm2
  io\input\sdl\GetWindowRelativeMouseMode(input_window)
  ```

  <a id="worked-capi_ea8cb65139f5e9b1"></a>
  **Пример на LMX · `SDL_GetWindowRelativeMouseMode`**

  Сохраним ответ `GetWindowRelativeMouseMode` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag io\input\sdl\GetWindowRelativeMouseMode(window)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowRelativeMouseMode

  </details>

  **Реализация C:** [SDL_video.c:4165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4165)

  Источник: [SDL_mouse.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L478) · [SDL_mouse.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea8cb65139f5e9b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowRelativeMouseMode](https://wiki.libsdl.org/SDL3/SDL_GetWindowRelativeMouseMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

Instance_id — SDL_MouseID мыши, имя которой запрашивается.

- [`io\input\GetMouseNameForID`](../../docs/core_catalog/bindings/io.lm2#L1027)

  Узнайте имя мышки.

  **Результат:** имя выбранной мыши или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetMouseNameForID`](../../docs/core_catalog/bindings/io.lm2#L1027):**

  ```lm2
  io\input\sdl\GetMouseNameForID(input_instance_id)
  ```

  <a id="worked-capi_3f79a00a7a5e2320"></a>
  **Пример на LMX · `SDL_GetMouseNameForID`**

  Сохраним адрес, возвращённый `GetMouseNameForID`, и проверим его перед обращением к данным.

  ```lm2
  const_char_ptr: address io\input\sdl\GetMouseNameForID(instance_id)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает "", если у мыши нет имени.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetMice

  </details>

  **Реализация C:** [SDL_mouse.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-422)

  Источник: [SDL_mouse.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L251) · [SDL_mouse.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f79a00a7a5e2320).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMouseNameForID](https://wiki.libsdl.org/SDL3/SDL_GetMouseNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Эффекты и индикация

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

Без аргументов. IsMouseHaptic проверяет поддержку тактильной обратной связи, OpenHapticFromMouse открывает устройство для управления эффектами мыши.

- [`io\input\IsMouseHaptic`](../../docs/core_catalog/bindings/io.lm2#L2736)

  Запросите, имеет ли текущая мышь тактильные возможности.

  **Результат:** true, если мышь тактильная, или false, если нет.

  **Форма вызова [`SDL_IsMouseHaptic`](../../docs/core_catalog/bindings/io.lm2#L2736):**

  ```lm2
  io\input\sdl\IsMouseHaptic()
  ```

  <a id="worked-capi_cdba7ce382addab6"></a>
  **Пример на LMX · `SDL_IsMouseHaptic`**

  Сохраним ответ `IsMouseHaptic` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag io\input\sdl\IsMouseHaptic()
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenHapticFromMouse

  </details>

  **Реализация C:** [SDL_haptic.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-281)

  Источник: [SDL_haptic.h:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1056) · [SDL_haptic.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdba7ce382addab6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsMouseHaptic](https://wiki.libsdl.org/SDL3/SDL_IsMouseHaptic) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenHapticFromMouse`](../../docs/core_catalog/bindings/io.lm2#L2784)

  Попробуйте открыть тактильное устройство с помощью текущей мыши.

  **Результат:** идентификатор тактильного устройства или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenHapticFromMouse`](../../docs/core_catalog/bindings/io.lm2#L2784):**

  ```lm2
  io\input\sdl\OpenHapticFromMouse()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseHaptic
  са: SDL_IsMouseHaptic

  </details>

  **Реализация C:** [SDL_haptic.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-289)

  Источник: [SDL_haptic.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1067) · [SDL_haptic.h:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1078)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb0ae4a57a276b22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenHapticFromMouse](https://wiki.libsdl.org/SDL3/SDL_OpenHapticFromMouse) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `cursor` | Курсор, который SetCursor делает текущим. |
| `window`, `enabled` | Window выбирает окно; enabled включает или выключает относительный режим мыши. |
| `callback`, `userdata` | Callback преобразует относительное движение мыши и получает userdata; NULL возвращает стандартное преобразование. |

- [`io\input\SetCursor`](../../docs/core_catalog/bindings/io.lm2#L2851)

  Установите активный курсор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetCursor`](../../docs/core_catalog/bindings/io.lm2#L2851):**

  ```lm2
  io\input\sdl\SetCursor(input_cursor)
  ```

  <a id="worked-capi_b18f37ac420274a8"></a>
  **Пример на LMX · `SDL_SetCursor`**

  Сохраним ответ `SetCursor` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag io\input\sdl\SetCursor(cursor)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает текущий активный курсор на указанный. Если курсор в данный момент виден, изменение будет немедленно отображено на дисплее. SDL_SetCursor(NULL)  можно использовать для принудительной перерисовки курсора, если это необходимо по какой-либо причине.

  SDL_SetCursor(NULL)  можно использовать для принудительной перерисовки курсора, если это необходимо по какой-либо причине.  Это используется при настройке видеорежима и когда окно SDL получает фокус мыши.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetCursor

  </details>

  **Реализация C:** [SDL_mouse.c:1829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1829)

  Источник: [SDL_mouse.c:1825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/events/SDL_mouse.c#L1825) · [SDL_mouse.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b18f37ac420274a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetCursor](https://wiki.libsdl.org/SDL3/SDL_SetCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetRelativeMouseTransform`](../../docs/core_catalog/bindings/io.lm2#L1629)

  Установите определяемую пользователем function для преобразования относительных входных данных мыши.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRelativeMouseTransform`](../../docs/core_catalog/bindings/io.lm2#L1629):**

  ```lm2
  io\input\sdl\SetRelativeMouseTransform(input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это отменяет относительный системный масштаб и подсказки относительной шкалы скорости.
  Должен вызываться до включения относительного режима мыши, в противном случае происходит сбой.

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_mouse.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1189)

  Источник: [SDL_mouse.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L432) · [SDL_mouse.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5958eb8d683252e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRelativeMouseTransform](https://wiki.libsdl.org/SDL3/SDL_SetRelativeMouseTransform) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L2558)

  Установите относительный режим мыши для окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L2558):**

  ```lm2
  io\input\sdl\SetWindowRelativeMouseMode(input_window input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пока окно имеет фокус и включен относительный режим мыши, курсор скрыт, положение мыши ограничено окном, и SDL будет сообщать о непрерывном относительном движении мыши, даже если мышь находится на краю окна.

  Если вы хотите сохранить фиксированное положение мыши в относительном режиме, вы можете использовать SDL_SetWindowMouseRect(). Если вы хотите, чтобы курсор находился в определенном месте после завершения относительного режима, вам следует использовать SDL_WarpMouseInWindow() перед отключением относительного режима.

  Эта function сбрасывает все ожидающие движения мыши для этого окна.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowRelativeMouseMode

  </details>

  **Реализация C:** [SDL_video.c:4134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4134)

  Источник: [SDL_mouse.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L450) · [SDL_mouse.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mouse.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b53cc282b2de6a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowRelativeMouseMode](https://wiki.libsdl.org/SDL3/SDL_SetWindowRelativeMouseMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`io\input\AddGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1404)

  Добавьте поддержку геймпадов, о которых SDL не знает, или измените binding существующего геймпада.

  **Результат:** 1, если добавляется новое сопоставление, 0, если существующее сопоставление обновляется, -1 в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AddGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1404):**

  ```lm2
  io\input\sdl\AddGamepadMapping(input_mapping)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  string сопоставления имеет format "GUID,name,mapping", где GUID — строковое значение из SDL_GUIDToString(), name — удобочитаемая string для устройства, а сопоставления — это сопоставления геймпада и джойстика. В Windows существует зарезервированный GUID или "xinput", который охватывает все устройства XInput. format отображения для джойстика:

  - `bX`: кнопка джойстика, index X
  - `hX.Y`: шляпа X со значением Y.
  - `aX`: ось X джойстика.

  Кнопки можно использовать как оси геймпада и наоборот.

  Если устройство с этим GUID уже подключено, SDL сгенерирует событие SDL_EVENT_GAMEPAD_ADDED.

  Эта string показывает пример допустимого сопоставления геймпада:

  ```c
  "341a3608000000000000504944564944,Afterglow PS3 Controller,a:b1,b:b2,y:b3,x:b0,start:b9,guide:b12,back:b8,dpup:h0.1,dpleft:h0.8,dpdown:h0.4,dpright:h0.2,leftshoulder:b4,rightshoulder:b5,leftstick:b10,rightstick:b11,leftx:a0,lefty:a1,rightx:a2,righty:a3,lefttrigger:b6,righttrigger:b7"
  ```

  Добавить или обновить запись в базе данных сопоставлений

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddGamepadMappingsFromFile
  са: SDL_AddGamepadMappingsFromIO
  са: SDL_GetGamepadMapping
  са: SDL_GetGamepadMappingForGUID
  са: SDL_HINT_GAMECONTROLLERCONFIG
  са: SDL_HINT_GAMECONTROLLERCONFIG_FILE
  са: SDL_EVENT_GAMEPAD_ADDED

  </details>

  **Реализация C:** [SDL_gamepad.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2727)

  Источник: [SDL_gamepad.c:2724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L2724) · [SDL_gamepad.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83bde5aa130dcfb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddGamepadMapping](https://wiki.libsdl.org/SDL3/SDL_AddGamepadMapping) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/io.lm2#L1392)

  Загрузите набор сопоставлений геймпада из файла.

  **Результат:** количество добавленных сопоставлений или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/io.lm2#L1392):**

  ```lm2
  io\input\sdl\AddGamepadMappingsFromFile(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При необходимости вы можете вызвать эту function несколько раз, чтобы загрузить разные файлы базы данных.

  Если для уже известного геймпада GUID загружается новое сопоставление, более поздняя версия перезапишет загруженную в данный момент.

  Любые новые сопоставления для уже подключенных контроллеров будут генерировать события SDL_EVENT_GAMEPAD_ADDED.

  Сопоставления, не принадлежащие текущей платформе или для которых не указано field платформы, будут игнорироваться (т. е. сопоставления для Linux будут игнорироваться в Windows и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddGamepadMapping
  са: SDL_AddGamepadMappingsFromIO
  са: SDL_GetGamepadMapping
  са: SDL_GetGamepadMappingForGUID
  са: SDL_HINT_GAMECONTROLLERCONFIG
  са: SDL_HINT_GAMECONTROLLERCONFIG_FILE
  са: SDL_EVENT_GAMEPAD_ADDED

  </details>

  **Реализация C:** [SDL_gamepad.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2461)

  Источник: [SDL_gamepad.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L389) · [SDL_gamepad.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a79610f93b8f855).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddGamepadMappingsFromFile](https://wiki.libsdl.org/SDL3/SDL_AddGamepadMappingsFromFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/io.lm2#L2214)

  Загрузите набор сопоставлений геймпада из SDL_IOStream.

  **Результат:** количество добавленных сопоставлений или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/io.lm2#L2214):**

  ```lm2
  io\input\sdl\AddGamepadMappingsFromIO(input_src input_closeio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При необходимости вы можете вызвать эту function несколько раз, чтобы загрузить разные файлы базы данных.

  Если новое сопоставление загружается для уже известного геймпада GUID, более поздняя версия перезапишет загруженную в данный момент.

  Любые новые сопоставления для уже подключенных контроллеров будут генерировать события SDL_EVENT_GAMEPAD_ADDED.

  Сопоставления, не принадлежащие текущей платформе или для которых не указано field платформы, будут игнорироваться (т. е. сопоставления для Linux будут игнорироваться в Windows и т. д.).

  Эта function полностью загрузит текстовую базу данных в memory перед ее обработкой, поэтому примите это во внимание, если вы находитесь в среде с ограниченной memory.

  Добавить или обновить запись в базе данных сопоставлений

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddGamepadMapping
  са: SDL_AddGamepadMappingsFromFile
  са: SDL_GetGamepadMapping
  са: SDL_GetGamepadMappingForGUID
  са: SDL_HINT_GAMECONTROLLERCONFIG
  са: SDL_HINT_GAMECONTROLLERCONFIG_FILE
  са: SDL_EVENT_GAMEPAD_ADDED

  </details>

  **Реализация C:** [SDL_gamepad.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2409)

  Источник: [SDL_gamepad.c:2406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L2406) · [SDL_gamepad.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56e7fb9e58c47b1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddGamepadMappingsFromIO](https://wiki.libsdl.org/SDL3/SDL_AddGamepadMappingsFromIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadBindings`](../../docs/core_catalog/bindings/io.lm2#L2050)

  Получите binding слоя джойстика SDL для геймпада.

  **Результат:** завершенный array pointer на binding NULL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetGamepadBindings`](../../docs/core_catalog/bindings/io.lm2#L2050):**

  ```lm2
  io\input\sdl\GetGamepadBindings(input_gamepad input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите binding слоя джойстика SDL для этого геймпада.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4229)

  Источник: [SDL_gamepad.c:4226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4226) · [SDL_gamepad.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b797b0b7f493e5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadBindings](https://wiki.libsdl.org/SDL3/SDL_GetGamepadBindings) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L3065)

  Получите текущее отображение геймпада.

  **Результат:** string, содержащая сопоставление геймпада, или NULL, если сопоставление недоступно; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L3065):**

  ```lm2
  io\input\sdl\GetGamepadMapping(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробности о сопоставлениях обсуждаются с помощью SDL_AddGamepadMapping().

  Получить string сопоставления для этого устройства.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddGamepadMapping
  са: SDL_GetGamepadMappingForID
  са: SDL_GetGamepadMappingForGUID
  са: SDL_SetGamepadMapping

  </details>

  **Реализация C:** [SDL_gamepad.c:2896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2896)

  Источник: [SDL_gamepad.c:2893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L2893) · [SDL_gamepad.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1fe038ec07478b38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadMapping](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMapping) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/io.lm2#L491)

  Получите string сопоставления геймпада для данного GUID.

  **Результат:** string сопоставления или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/io.lm2#L491):**

  ```lm2
  io\input\sdl\GetGamepadMappingForGUID(input_guid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите string сопоставления для этого GUID.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickGUIDForID
  са: SDL_GetJoystickGUID

  </details>

  **Реализация C:** [SDL_gamepad.c:2874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2874)

  Источник: [SDL_gamepad.c:2871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L2871) · [SDL_gamepad.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3b5e18172586a3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadMappingForGUID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMappingForGUID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMappingForID`](../../docs/core_catalog/bindings/io.lm2#L921)

  Получите отображение геймпада.

  **Результат:** string сопоставления. Возвращает NULL, если сопоставление недоступно. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetGamepadMappingForID`](../../docs/core_catalog/bindings/io.lm2#L921):**

  ```lm2
  io\input\sdl\GetGamepadMappingForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать перед открытием любых геймпадов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepads
  са: SDL_GetGamepadMapping

  </details>

  **Реализация C:** [SDL_gamepad.c:3186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3186)

  Источник: [SDL_gamepad.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L722) · [SDL_gamepad.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L738)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d92922e73eeb63b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadMappingForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMappingForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L3577)

  Получите текущие сопоставления геймпада.

  **Результат:** array string сопоставления, завершающийся NULL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L3577):**

  ```lm2
  io\input\sdl\GetGamepadMappings(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2795)

  Источник: [SDL_gamepad.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L437) · [SDL_gamepad.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0fa49ee585e253f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadMappings](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMappings) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ReloadGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L2750)

  Повторно инициализируйте базу данных сопоставления SDL в исходное состояние.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReloadGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L2750):**

  ```lm2
  io\input\sdl\ReloadGamepadMappings()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет генерировать события геймпада по мере необходимости, если сопоставления устройств изменятся.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2470)

  Источник: [SDL_gamepad.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L423) · [SDL_gamepad.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L435)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f229890880a27a80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReloadGamepadMappings](https://wiki.libsdl.org/SDL3/SDL_ReloadGamepadMappings) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1599)

  Установите текущее отображение джойстика или геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1599):**

  ```lm2
  io\input\sdl\SetGamepadMapping(input_instance_id input_mapping)
  ```

  <a id="worked-capi_47b98ec99688f664"></a>
  **Пример на LMX · `SDL_SetGamepadMapping`**

  Сохраним ответ `SetGamepadMapping` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag io\input\sdl\SetGamepadMapping(instance_id mapping)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробности о сопоставлениях обсуждаются с помощью SDL_AddGamepadMapping().

  Установите string сопоставления для этого устройства

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddGamepadMapping
  са: SDL_GetGamepadMapping

  </details>

  **Реализация C:** [SDL_gamepad.c:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2914)

  Источник: [SDL_gamepad.c:2911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L2911) · [SDL_gamepad.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_47b98ec99688f664).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetGamepadMapping](https://wiki.libsdl.org/SDL3/SDL_SetGamepadMapping) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `desc` | Описание виртуального joystick: органы управления и обработчики устройства для AttachVirtualJoystick. |
| `instance_id` | ID устройства для отключения виртуального joystick или проверки его вида. |
| `gamepad`, `joystick` | Открытое устройство, подключение которого проверяет Connected. |

Has*/EventsEnabled запрашивают наличие устройств и включённость событий; Update* обновляет состояние. LockJoysticks/UnlockJoysticks образуют парную блокировку доступа к joystick. Эти операции не принимают аргументов.

- [`io\input\AttachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L3462)

  Прикрепите новый виртуальный джойстик.

  **Результат:** instance джойстика ID или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AttachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L3462):**

  ```lm2
  io\input\sdl\AttachVirtualJoystick(input_desc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложения могут создавать виртуальные джойстики, которые существуют без непосредственной аппаратной поддержки и имеют программные входы. После подключения виртуальный джойстик выглядит как любой другой джойстик, к которому имеет доступ SDL. Их можно использовать для того, чтобы другие предметы выглядели как джойстики, или для обеспечения предварительно записанного ввода и т. д.

  После подключения приложение может отправлять входные данные джойстика на новый виртуальный джойстик с помощью SDL_SetJoystickVirtualAxis() и т. д.

  Когда виртуальный джойстик больше не нужен, его можно удалить, вызвав SDL_DetachVirtualJoystick().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DetachVirtualJoystick
  са: SDL_SetJoystickVirtualAxis
  са: SDL_SetJoystickVirtualButton
  са: SDL_SetJoystickVirtualBall
  са: SDL_SetJoystickVirtualHat
  са: SDL_SetJoystickVirtualTouchpad
  са: SDL_SetJoystickVirtualSensorData

  </details>

  **Реализация C:** [SDL_joystick.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1478)

  Источник: [SDL_joystick.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L508) · [SDL_joystick.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63e363e39d75d35a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AttachVirtualJoystick](https://wiki.libsdl.org/SDL3/SDL_AttachVirtualJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\DetachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L856)

  Отсоедините виртуальный джойстик.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_DetachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L856):**

  ```lm2
  io\input\sdl\DetachVirtualJoystick(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AttachVirtualJoystick

  </details>

  **Реализация C:** [SDL_joystick.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1493)

  Источник: [SDL_joystick.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L541) · [SDL_joystick.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0739d246355a0b6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DetachVirtualJoystick](https://wiki.libsdl.org/SDL3/SDL_DetachVirtualJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GamepadConnected`](../../docs/core_catalog/bindings/io.lm2#L3042)

  Проверьте, открыт ли геймпад и подключен ли он в данный момент.

  **Результат:** true, если геймпад был открыт и в данный момент подключен, или false, если нет.

  0, если не подключен, 1, если все еще присутствует.

  **Форма вызова [`SDL_GamepadConnected`](../../docs/core_catalog/bindings/io.lm2#L3042):**

  ```lm2
  io\input\sdl\GamepadConnected(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возврат, если рассматриваемый геймпад в настоящее время подключен к системе,

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4159)

  Источник: [SDL_gamepad.c:4155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4155) · [SDL_gamepad.h:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1056)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90fa50de0a477687).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadConnected](https://wiki.libsdl.org/SDL3/SDL_GamepadConnected) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2687)

  Запросить состояние обработки событий геймпада.

  **Результат:** true, если обрабатываются события геймпада, в противном случае — false.

  **Форма вызова [`SDL_GamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2687):**

  ```lm2
  io\input\sdl\GamepadEventsEnabled()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если события геймпада отключены, вы должны самостоятельно вызвать SDL_UpdateGamepads() и проверить состояние геймпада, когда вам нужна информация о геймпаде.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetGamepadEventsEnabled

  </details>

  **Реализация C:** [SDL_gamepad.c:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4485)

  Источник: [SDL_gamepad.h:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1109) · [SDL_gamepad.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19fbb77aefd90b2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadEventsEnabled](https://wiki.libsdl.org/SDL3/SDL_GamepadEventsEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasGamepad`](../../docs/core_catalog/bindings/io.lm2#L2694)

  Возвращает информацию о том, подключен ли в данный момент геймпад.

  **Результат:** true, если геймпад подключен, в противном случае — false.

  **Форма вызова [`SDL_HasGamepad`](../../docs/core_catalog/bindings/io.lm2#L2694):**

  ```lm2
  io\input\sdl\HasGamepad()
  ```

  <a id="worked-capi_22a16fe1820bb5ff"></a>
  **Пример на LMX · `SDL_HasGamepad`**

  Сохраним ответ `HasGamepad` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag io\input\sdl\HasGamepad()
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepads

  </details>

  **Реализация C:** [SDL_gamepad.c:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3055)

  Источник: [SDL_gamepad.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L511) · [SDL_gamepad.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22a16fe1820bb5ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasGamepad](https://wiki.libsdl.org/SDL3/SDL_HasGamepad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasJoystick`](../../docs/core_catalog/bindings/io.lm2#L2701)

  Возвращает информацию о том, подключен ли в данный момент джойстик.

  **Результат:** true, если джойстик подключен, в противном случае — false.

  **Форма вызова [`SDL_HasJoystick`](../../docs/core_catalog/bindings/io.lm2#L2701):**

  ```lm2
  io\input\sdl\HasJoystick()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoysticks

  </details>

  **Реализация C:** [SDL_joystick.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-923)

  Источник: [SDL_joystick.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L201) · [SDL_joystick.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30dbd3d72992f13a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasJoystick](https://wiki.libsdl.org/SDL3/SDL_HasJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\IsGamepad`](../../docs/core_catalog/bindings/io.lm2#L864)

  Проверьте, поддерживается ли данный джойстик интерфейсом геймпада.

  **Результат:** true, если данный джойстик поддерживается интерфейсом геймпада, false, если это не так или это неверный index.

  **Форма вызова [`SDL_IsGamepad`](../../docs/core_catalog/bindings/io.lm2#L864):**

  ```lm2
  io\input\sdl\IsGamepad(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращайте true, если джойстик по этому index устройства является поддерживаемым геймпадом.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoysticks
  са: SDL_OpenGamepad

  </details>

  **Реализация C:** [SDL_gamepad.c:3228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3228)

  Источник: [SDL_gamepad.c:3225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3225) · [SDL_gamepad.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32605296ba0162c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsGamepad](https://wiki.libsdl.org/SDL3/SDL_IsGamepad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\IsJoystickVirtual`](../../docs/core_catalog/bindings/io.lm2#L871)

  Запросите, является ли джойстик виртуальным.

  **Результат:** true, если джойстик виртуальный, в противном случае — false.

  **Форма вызова [`SDL_IsJoystickVirtual`](../../docs/core_catalog/bindings/io.lm2#L871):**

  ```lm2
  io\input\sdl\IsJoystickVirtual(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1507)

  Источник: [SDL_joystick.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L557) · [SDL_joystick.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e0d1ab03b47d382).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsJoystickVirtual](https://wiki.libsdl.org/SDL3/SDL_IsJoystickVirtual) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\JoystickConnected`](../../docs/core_catalog/bindings/io.lm2#L3370)

  Получить статус указанного джойстика.

  **Результат:** true, если джойстик был открыт, и false, если нет; вызовите SDL_GetError() для получения дополнительной информации.

  false, если не подключен, true, если все еще присутствует.

  **Форма вызова [`SDL_JoystickConnected`](../../docs/core_catalog/bindings/io.lm2#L3370):**

  ```lm2
  io\input\sdl\JoystickConnected(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возврат, если соответствующий джойстик в настоящее время подключен к системе,

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1872)

  Источник: [SDL_joystick.c:1868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1868) · [SDL_joystick.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc91aa5308943b50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_JoystickConnected](https://wiki.libsdl.org/SDL3/SDL_JoystickConnected) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\JoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2743)

  Запросить состояние обработки событий джойстика.

  **Результат:** true, если события джойстика обрабатываются, в противном случае — false.

  **Форма вызова [`SDL_JoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2743):**

  ```lm2
  io\input\sdl\JoystickEventsEnabled()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если события джойстика отключены, вы должны самостоятельно вызвать SDL_UpdateJoysticks() и проверить состояние джойстика, когда вам нужна информация о джойстике.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetJoystickEventsEnabled

  </details>

  **Реализация C:** [SDL_joystick.c:2846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2846)

  Источник: [SDL_joystick.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1099) · [SDL_joystick.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14d75c7fa35f8b75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_JoystickEventsEnabled](https://wiki.libsdl.org/SDL3/SDL_JoystickEventsEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\LockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2809)

  Блокировка atomic доступа к джойстику API.

  **Форма вызова [`SDL_LockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2809):**

  ```lm2
  io\input\sdl\LockJoysticks()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function джойстика SDL являются thread-safe, однако вы можете заблокировать джойстики во время обработки, чтобы гарантировать, что список джойстиков не изменится и события джойстика и геймпада не будут доставлены.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-657)

  Источник: [SDL_joystick.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L178) · [SDL_joystick.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14164905d7de74ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LockJoysticks](https://wiki.libsdl.org/SDL3/SDL_LockJoysticks) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UnlockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2827)

  Разблокировка для атомного доступа к джойстику API.

  **Форма вызова [`SDL_UnlockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2827):**

  ```lm2
  io\input\sdl\UnlockJoysticks()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: этот вызов следует вызывать из того же thread, который вызывал SDL_LockJoysticks().

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-666)

  Источник: [SDL_joystick.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L191) · [SDL_joystick.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_feaa4c7e0fdb9850).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UnlockJoysticks](https://wiki.libsdl.org/SDL3/SDL_UnlockJoysticks) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UpdateGamepads`](../../docs/core_catalog/bindings/io.lm2#L2833)

  Вручную качать обновления геймпада, если не использовать шлейф.

  **Форма вызова [`SDL_UpdateGamepads`](../../docs/core_catalog/bindings/io.lm2#L2833):**

  ```lm2
  io\input\sdl\UpdateGamepads()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вызывается автоматически event loop, если события включены. При таких обстоятельствах нет необходимости вызывать эту function.

  Вручную качать обновления геймпада.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:3408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3408)

  Источник: [SDL_gamepad.c:3405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3405) · [SDL_gamepad.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8685352cb8a52d0a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateGamepads](https://wiki.libsdl.org/SDL3/SDL_UpdateGamepads) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UpdateJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2839)

  Обновите текущее состояние открытых джойстиков.

  **Форма вызова [`SDL_UpdateJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2839):**

  ```lm2
  io\input\sdl\UpdateJoysticks()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это автоматически вызывается event loop, если включены какие-либо события джойстика.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2741)

  Источник: [SDL_joystick.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1116) · [SDL_joystick.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ef989e4fb0784ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateJoysticks](https://wiki.libsdl.org/SDL3/SDL_UpdateJoysticks) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Gamepad или joystick — открытое устройство, которое закрывает соответствующая функция.

- [`io\input\CloseGamepad`](../../docs/core_catalog/bindings/io.lm2#L3074)

  Закройте геймпад, ранее открытый с помощью SDL_OpenGamepad().

  **Форма вызова [`SDL_CloseGamepad`](../../docs/core_catalog/bindings/io.lm2#L3074):**

  ```lm2
  io\input\sdl\CloseGamepad(input_gamepad)
  ```

  <a id="worked-capi_1b6588c4d04638ee"></a>
  **Пример на LMX · `SDL_CloseGamepad`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      io\input\sdl\CloseGamepad(gamepad)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `CloseGamepad`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenGamepad

  </details>

  **Реализация C:** [SDL_gamepad.c:4303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4303)

  Источник: [SDL_gamepad.h:1605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1605) · [SDL_gamepad.h:1617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1617)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b6588c4d04638ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseGamepad](https://wiki.libsdl.org/SDL3/SDL_CloseGamepad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CloseJoystick`](../../docs/core_catalog/bindings/io.lm2#L3391)

  Закройте джойстик, ранее открытый с помощью SDL_OpenJoystick().

  **Форма вызова [`SDL_CloseJoystick`](../../docs/core_catalog/bindings/io.lm2#L3391):**

  ```lm2
  io\input\sdl\CloseJoystick(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закройте джойстик, ранее открытый с помощью SDL_OpenJoystick().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenJoystick

  </details>

  **Реализация C:** [SDL_joystick.c:2178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2178)

  Источник: [SDL_joystick.c:2175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L2175) · [SDL_joystick.h:1329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1329)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc5725e5472f41c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseJoystick](https://wiki.libsdl.org/SDL3/SDL_CloseJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Оси и направленные органы ввода

Значение оси, шара или hat описывает текущее положение соответствующего органа ввода.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `joystick` | Открытое устройство для чтения состояния; SetJoystickVirtual* получает виртуальный joystick. |
| `axis`, `str`, `ball`, `hat` | Axis у gamepad — SDL_GamepadAxis, у joystick — индекс от 0; ball и hat также выбираются индексом. Str — имя оси для преобразования из строки. |
| `state`, `dx`, `dy` | Выходы: начальное значение оси в state или относительное перемещение trackball в dx/dy. |
| `value`, `xrel`, `yrel` | Входы виртуального устройства: value задаёт значение оси Sint16 либо маску SDL_HAT_*; xrel/yrel — относительное движение trackball. |

- [`io\input\GamepadHasAxis`](../../docs/core_catalog/bindings/io.lm2#L1795)

  Запросить, имеет ли геймпад заданную ось.

  **Результат:** true, если геймпад имеет эту ось, в противном случае — false.

  **Форма вызова [`SDL_GamepadHasAxis`](../../docs/core_catalog/bindings/io.lm2#L1795):**

  ```lm2
  io\input\sdl\GamepadHasAxis(input_gamepad input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это просто сообщает, определило ли отображение геймпада эту ось, поскольку это вся информация, которую SDL имеет о физическом устройстве.

  Возвращает, имеет ли геймпад заданную ось

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GamepadHasButton
  са: SDL_GetGamepadAxis

  </details>

  **Реализация C:** [SDL_gamepad.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3417)

  Источник: [SDL_gamepad.c:3414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3414) · [SDL_gamepad.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9702b01ab60dcc28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadHasAxis](https://wiki.libsdl.org/SDL3/SDL_GamepadHasAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/io.lm2#L1782)

  Вернуть sfSymbolsName для заданной оси на геймпаде на платформах Apple.

  **Результат:** sfSymbolsName или NULL, если имя не найдено.

  **Форма вызова [`SDL_GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/io.lm2#L1782):**

  ```lm2
  io\input\sdl\GetGamepadAppleSFSymbolsNameForAxis(input_gamepad input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadAppleSFSymbolsNameForButton

  </details>

  **Реализация C:** [SDL_gamepad.c:4535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4535)

  Источник: [SDL_gamepad.h:1635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1635) · [SDL_gamepad.h:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1648)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_650fbe8c8c54c1df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadAppleSFSymbolsNameForAxis](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAppleSFSymbolsNameForAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAxis`](../../docs/core_catalog/bindings/io.lm2#L1769)

  Получите текущее состояние элемента управления осью на геймпаде.

  **Результат:** состояние оси.

  **Форма вызова [`SDL_GetGamepadAxis`](../../docs/core_catalog/bindings/io.lm2#L1769):**

  ```lm2
  io\input\sdl\GetGamepadAxis(input_gamepad input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  index осей начинаются с index 0.

  Для джойстиков состояние представляет собой значение в диапазоне от -32768 (вверх/влево) до 32767 (вниз/вправо).

  Триггеры варьируются от 0 при отпускании до 32767 при полном нажатии и никогда не возвращают отрицательное значение. Обратите внимание, что это отличается от значения, сообщаемого функцией SDL_GetJoystickAxis() нижнего уровня, которая обычно использует полный диапазон.

  Обратите внимание, что для недопустимых геймпадов или осей будет возвращен 0. Ноль также является допустимым значением при нормальной работе; обычно это означает центрированную ось.

  Получите текущее состояние элемента управления осью на геймпаде.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GamepadHasAxis
  са: SDL_GetGamepadButton

  </details>

  **Реализация C:** [SDL_gamepad.c:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3443)

  Источник: [SDL_gamepad.c:3440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3440) · [SDL_gamepad.h:1249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1249)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f3602766e462e9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadAxis](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAxisFromString`](../../docs/core_catalog/bindings/io.lm2#L1439)

  Преобразуйте string в перечисление SDL_GamepadAxis.

  **Результат:** перечисление SDL_GamepadAxis, соответствующее входной string, или `SDL_GAMEPAD_AXIS_INVALID`, если совпадение не найдено.

  **Форма вызова [`SDL_GetGamepadAxisFromString`](../../docs/core_catalog/bindings/io.lm2#L1439):**

  ```lm2
  io\input\sdl\GetGamepadAxisFromString(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вызывается внутренне для преобразования string сопоставления SDL_Gamepad для базового джойстика в согласованное сопоставление SDL_Gamepad.
  Обычно вам не нужно вызывать эту function, если вы не анализируете сопоставления SDL_Gamepad в своем собственном коде.

  Особо обратите внимание, что "righttrigger" и "lefttrigger" соответствуют `SDL_GAMEPAD_AXIS_RIGHT_TRIGGER` и `SDL_GAMEPAD_AXIS_LEFT_TRIGGER` соответственно.

  преобразовать string в ее эквивалент перечисления

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadStringForAxis

  </details>

  **Реализация C:** [SDL_gamepad.c:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-1546)

  Источник: [SDL_gamepad.c:1543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L1543) · [SDL_gamepad.h:1190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1190)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e575e86796f9b576).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadAxisFromString](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAxisFromString) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadStringForAxis`](../../docs/core_catalog/bindings/io.lm2#L524)

  Преобразование перечисления SDL_GamepadAxis в string.

  **Результат:** string для данной оси или NULL, если указана недопустимая ось. Возвращаемая string имеет format, используемый string сопоставления SDL_Gamepad.

  **Форма вызова [`SDL_GetGamepadStringForAxis`](../../docs/core_catalog/bindings/io.lm2#L524):**

  ```lm2
  io\input\sdl\GetGamepadStringForAxis(input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  преобразовать перечисление в его строковый эквивалент

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadAxisFromString

  </details>

  **Реализация C:** [SDL_gamepad.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-1569)

  Источник: [SDL_gamepad.c:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L1566) · [SDL_gamepad.h:1214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1214)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d1af9e218a67b68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadStringForAxis](https://wiki.libsdl.org/SDL3/SDL_GetGamepadStringForAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickAxis`](../../docs/core_catalog/bindings/io.lm2#L2318)

  Получите текущее состояние управления осью на джойстике.

  **Результат:** integer со знаком 16, представляющее текущее положение оси, или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickAxis`](../../docs/core_catalog/bindings/io.lm2#L2318):**

  ```lm2
  io\input\sdl\GetJoystickAxis(input_joystick input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL не дает никаких обещаний относительно того, к какой части джойстика относится та или иная ось. В вашей игре должна быть какая-то конфигурация UI, чтобы пользователи могли указать, к чему должна быть привязана каждая ось. С другой стороны, игровой контроллер API более высокого уровня SDL прилагает большие усилия, чтобы применить порядок к этому интерфейсу более низкого уровня, поэтому вы знаете, что конкретная ось — это "left thumb stick," и т. д.

  Значение, возвращаемое функцией SDL_GetJoystickAxis(), представляет собой integer со знаком (от -32768 до 32767), представляющее текущую позицию оси. Возможно, потребуется установить определенные допуски на эти значения для учета джиттера.

  Получить текущее состояние управления осью на джойстике

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumJoystickAxes

  </details>

  **Реализация C:** [SDL_joystick.c:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1747)

  Источник: [SDL_joystick.c:1744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1744) · [SDL_joystick.h:1128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3647f0463996ebc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickAxis](https://wiki.libsdl.org/SDL3/SDL_GetJoystickAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/io.lm2#L2466)

  Получите исходное состояние управления осью на джойстике.

  **Результат:** true, если эта ось имеет какое-либо начальное значение, или false, если нет.

  **Форма вызова [`SDL_GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/io.lm2#L2466):**

  ```lm2
  io\input\sdl\GetJoystickAxisInitialState(input_joystick input_axis input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Состояние представляет собой значение в диапазоне от -32768 до 32767.

  index осей начинаются с index 0.

  Получить исходное состояние управления осью на джойстике

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1770)

  Источник: [SDL_joystick.c:1767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1767) · [SDL_joystick.h:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5e0a4d9d621aa86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickAxisInitialState](https://wiki.libsdl.org/SDL3/SDL_GetJoystickAxisInitialState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickBall`](../../docs/core_catalog/bindings/io.lm2#L2484)

  Получите изменение оси шара с момента последнего опроса.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetJoystickBall`](../../docs/core_catalog/bindings/io.lm2#L2484):**

  ```lm2
  io\input\sdl\GetJoystickBall(input_joystick input_ball input_dx input_dy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Трекболы могут возвращать только относительное движение с момента последнего вызова SDL_GetJoystickBall(). Эти дельты движения помещаются в `dx` и `dy`.

  Большинство джойстиков не имеют трекболов.

  Получите изменение оси шара с момента последнего опроса

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumJoystickBalls

  </details>

  **Реализация C:** [SDL_joystick.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1819)

  Источник: [SDL_joystick.c:1816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1816) · [SDL_joystick.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f06f14dbf961ea09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickBall](https://wiki.libsdl.org/SDL3/SDL_GetJoystickBall) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickHat`](../../docs/core_catalog/bindings/io.lm2#L2344)

  Получите текущее состояние шляпы POV на джойстике.

  **Результат:** текущая позиция шляпы.

  **Форма вызова [`SDL_GetJoystickHat`](../../docs/core_catalog/bindings/io.lm2#L2344):**

  ```lm2
  io\input\sdl\GetJoystickHat(input_joystick input_hat)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращаемое значение будет одним из значений `SDL_HAT_*`.

  Получить текущее состояние шапки на джойстике

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumJoystickHats

  </details>

  **Реализация C:** [SDL_joystick.c:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1796)

  Источник: [SDL_joystick.c:1793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1793) · [SDL_joystick.h:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d3c553fc93b2d9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickHat](https://wiki.libsdl.org/SDL3/SDL_GetJoystickHat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickBalls`](../../docs/core_catalog/bindings/io.lm2#L3337)

  Получите количество трекболов на джойстике.

  **Результат:** количество трекболов в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetNumJoystickBalls`](../../docs/core_catalog/bindings/io.lm2#L3337):**

  ```lm2
  io\input\sdl\GetNumJoystickBalls(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  С трекболами-джойстиками связаны только события относительного движения, и их состояние невозможно опросить.

  Большинство джойстиков не имеют трекболов.

  Получить количество трекболов на джойстике

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickBall
  са: SDL_GetNumJoystickAxes
  са: SDL_GetNumJoystickButtons
  са: SDL_GetNumJoystickHats

  </details>

  **Реализация C:** [SDL_joystick.c:1711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1711)

  Источник: [SDL_joystick.c:1708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1708) · [SDL_joystick.h:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1022)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efafd8df971ddeb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumJoystickBalls](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickBalls) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickHats`](../../docs/core_catalog/bindings/io.lm2#L3351)

  Получите количество шляп POV на джойстике.

  **Результат:** количество шляп POV в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetNumJoystickHats`](../../docs/core_catalog/bindings/io.lm2#L3351):**

  ```lm2
  io\input\sdl\GetNumJoystickHats(input_joystick)
  ```

  <a id="worked-capi_9a6b42dd585b9d17"></a>
  **Пример на LMX · `SDL_GetNumJoystickHats`**

  Сравним результат `GetNumJoystickHats` с порогом 16, включая саму границу.

  ```lm2
  int: measured io\input\sdl\GetNumJoystickHats(joystick)
  int: atLeast16 measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите количество шляп на джойстике

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickHat
  са: SDL_GetNumJoystickAxes
  са: SDL_GetNumJoystickBalls
  са: SDL_GetNumJoystickButtons

  </details>

  **Реализация C:** [SDL_joystick.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1693)

  Источник: [SDL_joystick.c:1690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1690) · [SDL_joystick.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1045)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a6b42dd585b9d17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumJoystickHats](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickHats) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/io.lm2#L2374)

  Установите состояние оси на открытом виртуальном джойстике.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/io.lm2#L2374):**

  ```lm2
  io\input\sdl\SetJoystickVirtualAxis(input_joystick input_axis input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что установленные здесь значения не будут применяться до следующего вызова SDL_UpdateJoysticks, который можно вызвать либо напрямую, либо косвенно через различные другие API-интерфейсы SDL, включая, помимо прочего, следующие: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  . Обратите внимание, что при отправке осей триггера вы должны масштабировать значение до полного диапазона Sint16. Например, неактивный триггер будет иметь значение `SDL_JOYSTICK_AXIS_MIN`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetJoystickVirtualButton
  са: SDL_SetJoystickVirtualBall
  са: SDL_SetJoystickVirtualHat
  са: SDL_SetJoystickVirtualTouchpad
  са: SDL_SetJoystickVirtualSensorData

  </details>

  **Реализация C:** [SDL_joystick.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1528)

  Источник: [SDL_joystick.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L569) · [SDL_joystick.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae029f542c4c782c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickVirtualAxis](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualBall`](../../docs/core_catalog/bindings/io.lm2#L2392)

  Генерируйте движение мяча с помощью открытого виртуального джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickVirtualBall`](../../docs/core_catalog/bindings/io.lm2#L2392):**

  ```lm2
  io\input\sdl\SetJoystickVirtualBall(input_joystick input_ball input_xrel input_yrel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что установленные здесь значения не будут применены до следующего вызова SDL_UpdateJoysticks, который можно вызвать либо напрямую, либо косвенно через различные другие API-интерфейсы SDL, включая, помимо прочего, следующие: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetJoystickVirtualAxis
  са: SDL_SetJoystickVirtualButton
  са: SDL_SetJoystickVirtualHat
  са: SDL_SetJoystickVirtualTouchpad
  са: SDL_SetJoystickVirtualSensorData

  </details>

  **Реализация C:** [SDL_joystick.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1548)

  Источник: [SDL_joystick.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L600) · [SDL_joystick.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L626)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42603187bc387f01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickVirtualBall](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualBall) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualHat`](../../docs/core_catalog/bindings/io.lm2#L2408)

  Установите состояние шапки на открытом виртуальном джойстике.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickVirtualHat`](../../docs/core_catalog/bindings/io.lm2#L2408):**

  ```lm2
  io\input\sdl\SetJoystickVirtualHat(input_joystick input_hat input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что установленные здесь значения не будут применены до следующего вызова SDL_UpdateJoysticks, который можно вызвать либо напрямую, либо косвенно через различные другие API-интерфейсы SDL, включая, помимо прочего, следующие: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetJoystickVirtualAxis
  са: SDL_SetJoystickVirtualButton
  са: SDL_SetJoystickVirtualBall
  са: SDL_SetJoystickVirtualTouchpad
  са: SDL_SetJoystickVirtualSensorData

  </details>

  **Реализация C:** [SDL_joystick.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1588)

  Источник: [SDL_joystick.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L655) · [SDL_joystick.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5588856a84a6fd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickVirtualHat](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualHat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Кнопки и их обозначения

Функции читают состояния кнопок и связывают их идентификаторы с обозначениями.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `button`, `joystick` | Открытое устройство и выбранная кнопка. У gamepad используется SDL_GamepadButton, у joystick — индекс от 0. |
| `str`, `type` | Str — имя кнопки для преобразования; type — SDL_GamepadType для выбора обозначения кнопки по виду контроллера. |
| `down` | Новое состояние кнопки виртуального joystick: true — нажата, false — отпущена. |

- [`io\input\GamepadHasButton`](../../docs/core_catalog/bindings/io.lm2#L1835)

  Запросить, есть ли на геймпаде данная кнопка.

  **Результат:** true, если на геймпаде есть эта кнопка, в противном случае — false.

  **Форма вызова [`SDL_GamepadHasButton`](../../docs/core_catalog/bindings/io.lm2#L1835):**

  ```lm2
  io\input\sdl\GamepadHasButton(input_gamepad input_button)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это просто сообщает, определило ли сопоставление геймпада эту кнопку, поскольку это вся информация, которую SDL имеет о физическом устройстве.

  Возвращает, есть ли на геймпаде данная кнопка

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GamepadHasAxis

  </details>

  **Реализация C:** [SDL_gamepad.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3512)

  Источник: [SDL_gamepad.c:3509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3509) · [SDL_gamepad.h:1313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1313)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aaa8c3d807ac9930).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadHasButton](https://wiki.libsdl.org/SDL3/SDL_GamepadHasButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/io.lm2#L1822)

  Верните sfSymbolsName для данной кнопки на геймпаде на платформах Apple.

  **Результат:** sfSymbolsName или NULL, если имя не найдено.

  **Форма вызова [`SDL_GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/io.lm2#L1822):**

  ```lm2
  io\input\sdl\GetGamepadAppleSFSymbolsNameForButton(input_gamepad input_button)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadAppleSFSymbolsNameForAxis

  </details>

  **Реализация C:** [SDL_gamepad.c:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4518)

  Источник: [SDL_gamepad.h:1619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1619) · [SDL_gamepad.h:1633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1633)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c031962e4f6a149).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadAppleSFSymbolsNameForButton](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAppleSFSymbolsNameForButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButton`](../../docs/core_catalog/bindings/io.lm2#L1843)

  Получите текущее состояние кнопки на геймпаде.

  **Результат:** true, если кнопка нажата, в противном случае — false.

  **Форма вызова [`SDL_GetGamepadButton`](../../docs/core_catalog/bindings/io.lm2#L1843):**

  ```lm2
  io\input\sdl\GetGamepadButton(input_gamepad input_button)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить текущее состояние кнопки на геймпаде

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GamepadHasButton
  са: SDL_GetGamepadAxis

  </details>

  **Реализация C:** [SDL_gamepad.c:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3538)

  Источник: [SDL_gamepad.c:3535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3535) · [SDL_gamepad.h:1331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1331)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_905dba56ea6348ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadButton](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButtonFromString`](../../docs/core_catalog/bindings/io.lm2#L1451)

  Преобразуйте string в перечисление SDL_GamepadButton.

  **Результат:** перечисление SDL_GamepadButton, соответствующее входной string, или `SDL_GAMEPAD_BUTTON_INVALID`, если совпадение не найдено.

  **Форма вызова [`SDL_GetGamepadButtonFromString`](../../docs/core_catalog/bindings/io.lm2#L1451):**

  ```lm2
  io\input\sdl\GetGamepadButtonFromString(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вызывается внутренне для преобразования string сопоставления SDL_Gamepad для базового джойстика в согласованное сопоставление SDL_Gamepad.
  Обычно вам не нужно вызывать эту function, если вы не анализируете сопоставления SDL_Gamepad в своем собственном коде.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadStringForButton

  </details>

  **Реализация C:** [SDL_gamepad.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-1650)

  Источник: [SDL_gamepad.h:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1277) · [SDL_gamepad.h:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1295)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce9846cf21edd37c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadButtonFromString](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButtonFromString) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButtonLabel`](../../docs/core_catalog/bindings/io.lm2#L1809)

  Получите метку кнопки на геймпаде.

  **Результат:** перечисление SDL_GamepadButtonLabel, соответствующее метке кнопки.

  **Форма вызова [`SDL_GetGamepadButtonLabel`](../../docs/core_catalog/bindings/io.lm2#L1809):**

  ```lm2
  io\input\sdl\GetGamepadButtonLabel(input_gamepad input_button)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadButtonLabelForType

  </details>

  **Реализация C:** [SDL_gamepad.c:3678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3678)

  Источник: [SDL_gamepad.h:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1362) · [SDL_gamepad.h:1375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76d6664bd3d1b885).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadButtonLabel](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButtonLabel) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/io.lm2#L1585)

  Получите метку кнопки на геймпаде.

  **Результат:** перечисление SDL_GamepadButtonLabel, соответствующее метке кнопки.

  **Форма вызова [`SDL_GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/io.lm2#L1585):**

  ```lm2
  io\input\sdl\GetGamepadButtonLabelForType(input_type input_button)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadButtonLabel

  </details>

  **Реализация C:** [SDL_gamepad.c:3670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3670)

  Источник: [SDL_gamepad.h:1347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1347) · [SDL_gamepad.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1360)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2483587abd475b42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadButtonLabelForType](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButtonLabelForType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadStringForButton`](../../docs/core_catalog/bindings/io.lm2#L567)

  Преобразование перечисления SDL_GamepadButton в string.

  **Результат:** string для данной кнопки или NULL, если указана недопустимая кнопка. Возвращаемая string имеет format, используемый string сопоставления SDL_Gamepad.

  **Форма вызова [`SDL_GetGamepadStringForButton`](../../docs/core_catalog/bindings/io.lm2#L567):**

  ```lm2
  io\input\sdl\GetGamepadStringForButton(input_button)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  преобразовать перечисление в его строковый эквивалент

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadButtonFromString

  </details>

  **Реализация C:** [SDL_gamepad.c:1658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-1658)

  Источник: [SDL_gamepad.c:1655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L1655) · [SDL_gamepad.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1297)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e6add0efb903fd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadStringForButton](https://wiki.libsdl.org/SDL3/SDL_GetGamepadStringForButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickButton`](../../docs/core_catalog/bindings/io.lm2#L2331)

  Получите текущее состояние кнопки на джойстике.

  **Результат:** true, если кнопка нажата, в противном случае — false.

  **Форма вызова [`SDL_GetJoystickButton`](../../docs/core_catalog/bindings/io.lm2#L2331):**

  ```lm2
  io\input\sdl\GetJoystickButton(input_joystick input_button)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить текущее состояние кнопки на джойстике

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumJoystickButtons

  </details>

  **Реализация C:** [SDL_joystick.c:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1849)

  Источник: [SDL_joystick.c:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1846) · [SDL_joystick.h:1222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58b8d4aa4c4e2781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickButton](https://wiki.libsdl.org/SDL3/SDL_GetJoystickButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickButtons`](../../docs/core_catalog/bindings/io.lm2#L3344)

  Получите количество кнопок на джойстике.

  **Результат:** количество кнопок в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetNumJoystickButtons`](../../docs/core_catalog/bindings/io.lm2#L3344):**

  ```lm2
  io\input\sdl\GetNumJoystickButtons(input_joystick)
  ```

  <a id="worked-capi_59a1399cbfa248a7"></a>
  **Пример на LMX · `SDL_GetNumJoystickButtons`**

  Сравним результат `GetNumJoystickButtons` с порогом 16, включая саму границу.

  ```lm2
  int: measured io\input\sdl\GetNumJoystickButtons(joystick)
  int: atLeast16 measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить количество кнопок на джойстике

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickButton
  са: SDL_GetNumJoystickAxes
  са: SDL_GetNumJoystickBalls
  са: SDL_GetNumJoystickHats

  </details>

  **Реализация C:** [SDL_joystick.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1729)

  Источник: [SDL_joystick.c:1726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1726) · [SDL_joystick.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1063)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_59a1399cbfa248a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumJoystickButtons](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickButtons) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualButton`](../../docs/core_catalog/bindings/io.lm2#L2450)

  Установите состояние кнопки на открытом виртуальном джойстике.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickVirtualButton`](../../docs/core_catalog/bindings/io.lm2#L2450):**

  ```lm2
  io\input\sdl\SetJoystickVirtualButton(input_joystick input_button input_down)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что установленные здесь значения не будут применены до следующего вызова SDL_UpdateJoysticks, который можно вызвать либо напрямую, либо косвенно через различные другие API-интерфейсы SDL, включая, помимо прочего, следующие: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetJoystickVirtualAxis
  са: SDL_SetJoystickVirtualBall
  са: SDL_SetJoystickVirtualHat
  са: SDL_SetJoystickVirtualTouchpad
  са: SDL_SetJoystickVirtualSensorData

  </details>

  **Реализация C:** [SDL_joystick.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1568)

  Источник: [SDL_joystick.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L628) · [SDL_joystick.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da1440fa7a465195).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickVirtualButton](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Сенсоры и сенсорные панели

Отдельные функции получают данные сенсоров и контактов панели выбранного устройства.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `type`, `joystick`, `enabled` | Устройство и SDL_SensorType выбирают сенсор; enabled включает получение его данных. |
| `data`, `num_values`, `sensor_timestamp` | GetGamepadSensorData записывает num_values значений float в data. SendJoystickVirtualSensorData читает этот массив; sensor_timestamp задаёт время измерения в наносекундах. |
| `touchpad`, `finger` | Индексы панели и пальца выбирают контакт. |
| `down`, `x`, `y`, `pressure` | GetGamepadTouchpadFinger записывает состояние контакта; SetJoystickVirtualTouchpad получает новые значения. X/y нормированы от 0 до 1 от верхнего левого угла, pressure задаёт давление, down — наличие контакта. |

GetGamepadSensorDataRate возвращает частоту обновления сенсора в герцах.

- [`io\input\GamepadHasSensor`](../../docs/core_catalog/bindings/io.lm2#L1870)

  Возвращает информацию о том, есть ли на геймпаде определенный датчик.

  **Результат:** true, если датчик существует, и false в противном случае.

  **Форма вызова [`SDL_GamepadHasSensor`](../../docs/core_catalog/bindings/io.lm2#L1870):**

  ```lm2
  io\input\sdl\GamepadHasSensor(input_gamepad input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadSensorData
  са: SDL_GetGamepadSensorDataRate
  са: SDL_SetGamepadSensorEnabled

  </details>

  **Реализация C:** [SDL_gamepad.c:3778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3778)

  Источник: [SDL_gamepad.h:1432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1432) · [SDL_gamepad.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28e4de42b1d165a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadHasSensor](https://wiki.libsdl.org/SDL3/SDL_GamepadHasSensor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1878)

  Запросите, включена ли передача данных датчиков для геймпада.

  **Результат:** true, если датчик включен, в противном случае — false.

  **Форма вызова [`SDL_GamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1878):**

  ```lm2
  io\input\sdl\GamepadSensorEnabled(input_gamepad input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запросить, включена ли передача данных датчиков для геймпада

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetGamepadSensorEnabled

  </details>

  **Реализация C:** [SDL_gamepad.c:3880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3880)

  Источник: [SDL_gamepad.c:3877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3877) · [SDL_gamepad.h:1467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c79ba8743591248f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadSensorEnabled](https://wiki.libsdl.org/SDL3/SDL_GamepadSensorEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSensorData`](../../docs/core_catalog/bindings/io.lm2#L1912)

  Получите текущее состояние датчика геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetGamepadSensorData`](../../docs/core_catalog/bindings/io.lm2#L1912):**

  ```lm2
  io\input\sdl\GetGamepadSensorData(input_gamepad input_type input_data input_num_values)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество значений и интерпретация данных зависят от датчика.
  Подробную информацию о каждом type датчика см. в примечаниях в SDL_SensorType.

  Получите текущее состояние датчика геймпада.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3932)

  Источник: [SDL_gamepad.c:3929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3929) · [SDL_gamepad.h:1495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1495)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_054e581a0c38a1e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadSensorData](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSensorData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/io.lm2#L1857)

  Получите скорость передачи данных (количество событий в секунду) датчика геймпада.

  **Результат:** скорость передачи данных или 0.0f, если скорость передачи данных недоступна.

  **Форма вызова [`SDL_GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/io.lm2#L1857):**

  ```lm2
  io\input\sdl\GetGamepadSensorDataRate(input_gamepad input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите скорость передачи данных датчика геймпада.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:3905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3905)

  Источник: [SDL_gamepad.c:3902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3902) · [SDL_gamepad.h:1482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b15bf194634cb1fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadSensorDataRate](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSensorDataRate) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/io.lm2#L2035)

  Получите текущее состояние пальца на тачпаде геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/io.lm2#L2035):**

  ```lm2
  io\input\sdl\GetGamepadTouchpadFinger(input_gamepad input_touchpad input_finger input_down input_x input_y input_pressure)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumGamepadTouchpadFingers

  </details>

  **Реализация C:** [SDL_gamepad.c:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3736)

  Источник: [SDL_gamepad.h:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1408) · [SDL_gamepad.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1430)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_244404d7a8e73e94).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadTouchpadFinger](https://wiki.libsdl.org/SDL3/SDL_GetGamepadTouchpadFinger) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/io.lm2#L2009)

  Получите количество поддерживаемых одновременных пальцев на сенсорной панели игрового геймпада.

  **Результат:** количество поддерживаемых одновременно пальцев.

  **Форма вызова [`SDL_GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/io.lm2#L2009):**

  ```lm2
  io\input\sdl\GetNumGamepadTouchpadFingers(input_gamepad input_touchpad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите количество поддерживаемых одновременных пальцев на сенсорной панели геймпада.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadTouchpadFinger
  са: SDL_GetNumGamepadTouchpads

  </details>

  **Реализация C:** [SDL_gamepad.c:3715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3715)

  Источник: [SDL_gamepad.c:3712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3712) · [SDL_gamepad.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_242532cbb9cd3955).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumGamepadTouchpadFingers](https://wiki.libsdl.org/SDL3/SDL_GetNumGamepadTouchpadFingers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/io.lm2#L3030)

  Получите количество тачпадов на геймпаде.

  **Результат:** количество тачпадов.

  **Форма вызова [`SDL_GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/io.lm2#L3030):**

  ```lm2
  io\input\sdl\GetNumGamepadTouchpads(input_gamepad)
  ```

  <a id="worked-capi_a02158d3bbeb3ce8"></a>
  **Пример на LMX · `SDL_GetNumGamepadTouchpads`**

  Сравним результат `GetNumGamepadTouchpads` с порогом 16, включая саму границу.

  ```lm2
  int: measured io\input\sdl\GetNumGamepadTouchpads(gamepad)
  int: atLeast16 measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumGamepadTouchpadFingers

  </details>

  **Реализация C:** [SDL_gamepad.c:3696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3696)

  Источник: [SDL_gamepad.h:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1377) · [SDL_gamepad.h:1389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1389)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a02158d3bbeb3ce8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumGamepadTouchpads](https://wiki.libsdl.org/SDL3/SDL_GetNumGamepadTouchpads) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/io.lm2#L2234)

  Отправьте обновление датчика для открытого виртуального джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/io.lm2#L2234):**

  ```lm2
  io\input\sdl\SendJoystickVirtualSensorData(input_joystick input_type input_sensor_timestamp input_data input_num_values)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что установленные здесь значения не будут применены до следующего вызова SDL_UpdateJoysticks, который можно вызвать либо напрямую, либо косвенно через различные другие API-интерфейсы SDL, включая, помимо прочего, следующие: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetJoystickVirtualAxis
  са: SDL_SetJoystickVirtualButton
  са: SDL_SetJoystickVirtualBall
  са: SDL_SetJoystickVirtualHat
  са: SDL_SetJoystickVirtualTouchpad

  </details>

  **Реализация C:** [SDL_joystick.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1628)

  Источник: [SDL_joystick.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L716) · [SDL_joystick.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L744)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c14e2897ae4777e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SendJoystickVirtualSensorData](https://wiki.libsdl.org/SDL3/SDL_SendJoystickVirtualSensorData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1894)

  Установите, включена ли передача данных для датчика геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1894):**

  ```lm2
  io\input\sdl\SetGamepadSensorEnabled(input_gamepad input_type input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите, включена ли передача данных для датчика геймпада.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GamepadHasSensor
  са: SDL_GamepadSensorEnabled

  </details>

  **Реализация C:** [SDL_gamepad.c:3803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3803)

  Источник: [SDL_gamepad.c:3800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3800) · [SDL_gamepad.h:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_788329deab311638).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetGamepadSensorEnabled](https://wiki.libsdl.org/SDL3/SDL_SetGamepadSensorEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/io.lm2#L2434)

  Установите состояние пальца сенсорной панели на открытом виртуальном джойстике.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/io.lm2#L2434):**

  ```lm2
  io\input\sdl\SetJoystickVirtualTouchpad(input_joystick input_touchpad input_finger input_down input_x input_y input_pressure)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что установленные здесь значения не будут применены до следующего вызова SDL_UpdateJoysticks, который можно вызвать либо напрямую, либо косвенно через различные другие API-интерфейсы SDL, включая, помимо прочего, следующие: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetJoystickVirtualAxis
  са: SDL_SetJoystickVirtualButton
  са: SDL_SetJoystickVirtualBall
  са: SDL_SetJoystickVirtualHat
  са: SDL_SetJoystickVirtualSensorData

  </details>

  **Реализация C:** [SDL_joystick.c:1608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1608)

  Источник: [SDL_joystick.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L682) · [SDL_joystick.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3366d9eb5f114afc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickVirtualTouchpad](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualTouchpad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `joystick` | Открытое устройство для запроса соединения, питания либо связанного joystick/Steam handle. |
| `percent` | Выходной заряд в процентах; -1 означает, что оценка неизвестна. |
| `count` | Выходное число ID в возвращённом списке устройств. |

- [`io\input\GetGamepadConnectionState`](../../docs/core_catalog/bindings/io.lm2#L2919)

  Получите состояние подключения геймпада.

  **Результат:** состояние соединения в случае успеха или `SDL_JOYSTICK_CONNECTION_INVALID` в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadConnectionState`](../../docs/core_catalog/bindings/io.lm2#L2919):**

  ```lm2
  io\input\sdl\GetGamepadConnectionState(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4132)

  Источник: [SDL_gamepad.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1020) · [SDL_gamepad.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1032)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_930abfdf179803f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadConnectionState](https://wiki.libsdl.org/SDL3/SDL_GetGamepadConnectionState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadJoystick`](../../docs/core_catalog/bindings/io.lm2#L3053)

  Возьмите основной джойстик от геймпада.

  **Результат:** object SDL_Joystick или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadJoystick`](../../docs/core_catalog/bindings/io.lm2#L3053):**

  ```lm2
  io\input\sdl\GetGamepadJoystick(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function предоставит вам object SDL_Joystick, который позволит вам использовать function SDL_Joystick с object SDL_Gamepad. Это было бы полезно для получения положения джойстика в любой момент времени, даже если он не перемещался (перемещение его вызовет событие, которое будет иметь значение оси).

  Возвращенный pointer принадлежит SDL_Gamepad. Например, вам не следует вызывать для него SDL_CloseJoystick(), поскольку это, скорее всего, приведет к сбою SDL.

  Приобретите джойстик для этого геймпада

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4172)

  Источник: [SDL_gamepad.c:4169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4169) · [SDL_gamepad.h:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_475c1973e937d7d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadJoystick](https://wiki.libsdl.org/SDL3/SDL_GetGamepadJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2064)

  Получите состояние батареи геймпада.

  **Результат:** текущее состояние батареи.

  **Форма вызова [`SDL_GetGamepadPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2064):**

  ```lm2
  io\input\sdl\GetGamepadPowerInfo(input_gamepad input_percent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Никогда не следует воспринимать состояние батареи как абсолютную истину. Аккумуляторы (особенно неисправные) представляют собой хрупкое оборудование, и приведенные здесь значения являются наилучшими оценками, основанными на том, что сообщает это оборудование. Нередко старые батареи теряют запасенную мощность намного быстрее, чем сообщается, или полностью разряжаются, когда сообщается, что у них осталось 20 процентов и т. д.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4142)

  Источник: [SDL_gamepad.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1034) · [SDL_gamepad.h:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_765b74291461a701).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadPowerInfo](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPowerInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSteamHandle`](../../docs/core_catalog/bindings/io.lm2#L2985)

  Получите handle ввода Steam открытого геймпада, если он доступен.

  **Результат:** handle геймпада или 0, если он недоступен.

  **Форма вызова [`SDL_GetGamepadSteamHandle`](../../docs/core_catalog/bindings/io.lm2#L2985):**

  ```lm2
  io\input\sdl\GetGamepadSteamHandle(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает InputHandle_t для геймпада, который можно использовать с Steam Input API: https://partner.steamgames.com/doc/api/ISteamInput.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4117)

  Источник: [SDL_gamepad.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1005) · [SDL_gamepad.h:1018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1018)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_709f4852cdf0f09f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadSteamHandle](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSteamHandle) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepads`](../../docs/core_catalog/bindings/io.lm2#L3521)

  Получите список подключенных в данный момент геймпадов.

  **Результат:** array joystick instance IDs, завершающийся 0, либо NULL при ошибке; подробности даёт SDL_GetError(). Когда array больше не нужен, его следует освободить вызовом SDL_free().

  **Форма вызова [`SDL_GetGamepads`](../../docs/core_catalog/bindings/io.lm2#L3521):**

  ```lm2
  io\input\sdl\GetGamepads(input_count)
  ```

  <a id="worked-capi_2b4e49e184404af6"></a>
  **Пример на LMX · `SDL_GetGamepads`**

  Сохраним адрес, возвращённый `GetGamepads`, и проверим его перед обращением к данным.

  ```lm2
  @io\input\sdl\SDL_JoystickID: address io\input\sdl\GetGamepads(count)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasGamepad
  са: SDL_OpenGamepad

  </details>

  **Реализация C:** [SDL_gamepad.c:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3075)

  Источник: [SDL_gamepad.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L524) · [SDL_gamepad.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b4e49e184404af6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepads](https://wiki.libsdl.org/SDL3/SDL_GetGamepads) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickConnectionState`](../../docs/core_catalog/bindings/io.lm2#L3218)

  Получите состояние подключения джойстика.

  **Результат:** состояние соединения в случае успеха или `SDL_JOYSTICK_CONNECTION_INVALID` в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickConnectionState`](../../docs/core_catalog/bindings/io.lm2#L3218):**

  ```lm2
  io\input\sdl\GetJoystickConnectionState(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:3708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3708)

  Источник: [SDL_joystick.h:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1342) · [SDL_joystick.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1354)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5fec44b4bdd5310).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickConnectionState](https://wiki.libsdl.org/SDL3/SDL_GetJoystickConnectionState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2500)

  Получите состояние батареи джойстика.

  **Результат:** текущее состояние батареи или `SDL_POWERSTATE_ERROR` в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2500):**

  ```lm2
  io\input\sdl\GetJoystickPowerInfo(input_joystick input_percent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Никогда не следует воспринимать состояние батареи как абсолютную истину. Аккумуляторы (особенно неисправные) представляют собой хрупкое оборудование, и приведенные здесь значения являются наилучшими оценками, основанными на том, что сообщает это оборудование. Нередко старые батареи теряют запасенную мощность намного быстрее, чем сообщается, или полностью разряжаются, когда сообщается, что у них осталось 20 процентов и т. д.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:3723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3723)

  Источник: [SDL_joystick.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1356) · [SDL_joystick.h:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1377)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29eb16cc07134a52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickPowerInfo](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPowerInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoysticks`](../../docs/core_catalog/bindings/io.lm2#L3529)

  Получите список подключенных в данный момент джойстиков.

  **Результат:** array joystick instance IDs, завершающийся 0, либо NULL при ошибке; подробности даёт SDL_GetError(). Когда array больше не нужен, его следует освободить вызовом SDL_free().

  **Форма вызова [`SDL_GetJoysticks`](../../docs/core_catalog/bindings/io.lm2#L3529):**

  ```lm2
  io\input\sdl\GetJoysticks(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasJoystick
  са: SDL_OpenJoystick

  </details>

  **Реализация C:** [SDL_joystick.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-942)

  Источник: [SDL_joystick.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L214) · [SDL_joystick.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b99c4141ee2a0cd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoysticks](https://wiki.libsdl.org/SDL3/SDL_GetJoysticks) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `instance_id`, `joystick` | Открытое устройство или его ID для запроса имени, свойств и идентификаторов. |
| `player_index` | Номер игрока: вход при поиске устройства или назначении номера через Set*PlayerIndex. |
| `guid`, `vendor`, `product`, `version`, `crc16` | GetJoystickGUIDInfo разбирает входной GUID и записывает vendor/product/version/crc16 через выходные указатели. |
| `type`, `str` | SDL_GamepadType и его строковое имя для взаимного преобразования. |

- [`io\input\GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L2953)

  Получите версию прошивки открытого геймпада, если таковая имеется.

  **Результат:** версию прошивки геймпада или ноль, если она недоступна.

  **Форма вызова [`SDL_GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L2953):**

  ```lm2
  io\input\sdl\GetGamepadFirmwareVersion(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если версия прошивки недоступна, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4096)

  Источник: [SDL_gamepad.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L977) · [SDL_gamepad.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4e813c561acc155).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadFirmwareVersion](https://wiki.libsdl.org/SDL3/SDL_GetGamepadFirmwareVersion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadFromID`](../../docs/core_catalog/bindings/io.lm2#L883)

  Получите SDL_Gamepad, связанный с instance джойстика ID, если он был открыт.

  **Результат:** SDL_Gamepad в случае успеха или NULL в случае неудачи или если он еще не был открыт; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadFromID`](../../docs/core_catalog/bindings/io.lm2#L883):**

  ```lm2
  io\input\sdl\GetGamepadFromID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Верните SDL_Gamepad, связанный с идентификатором instance.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4190)

  Источник: [SDL_gamepad.c:4187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4187) · [SDL_gamepad.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2edb10f1eb187275).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadFromID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadFromID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1501)

  Получите SDL_Gamepad, связанный с index игрока.

  **Результат:** SDL_Gamepad, связанный с index игрока.

  **Форма вызова [`SDL_GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1501):**

  ```lm2
  io\input\sdl\GetGamepadFromPlayerIndex(input_player_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает SDL_Gamepad, связанный с index игрока.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadPlayerIndex
  са: SDL_SetGamepadPlayerIndex

  </details>

  **Реализация C:** [SDL_gamepad.c:4210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4210)

  Источник: [SDL_gamepad.c:4207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4207) · [SDL_gamepad.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L770)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e87fd199f7e5d60c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadFromPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetGamepadFromPlayerIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L704)

  Получите зависящий от реализации GUID геймпада.

  **Результат:** GUID выбранного геймпада. При вызове по недопустимому index эта function возвращает ноль GUID.

  **Форма вызова [`SDL_GetGamepadGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L704):**

  ```lm2
  io\input\sdl\GetGamepadGUIDForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать перед открытием любых геймпадов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GUIDToString
  са: SDL_GetGamepads

  </details>

  **Реализация C:** [SDL_gamepad.c:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3117)

  Источник: [SDL_gamepad.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L611) · [SDL_gamepad.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L627)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_151518aeb9006597).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadGUIDForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadGUIDForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadID`](../../docs/core_catalog/bindings/io.lm2#L2931)

  Получите instance ID открытого геймпада.

  **Результат:** instance ID указанного геймпада в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadID`](../../docs/core_catalog/bindings/io.lm2#L2931):**

  ```lm2
  io\input\sdl\GetGamepadID(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3956)

  Источник: [SDL_gamepad.h:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L820) · [SDL_gamepad.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L832)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4cbe47f7a6895aeb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadName`](../../docs/core_catalog/bindings/io.lm2#L2997)

  Получите зависящее от реализации имя открытого геймпада.

  **Результат:** имя геймпада, зависящее от реализации, или NULL, если имя отсутствует или переданный идентификатор недействителен.

  **Форма вызова [`SDL_GetGamepadName`](../../docs/core_catalog/bindings/io.lm2#L2997):**

  ```lm2
  io\input\sdl\GetGamepadName(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadNameForID

  </details>

  **Реализация C:** [SDL_gamepad.c:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3981)

  Источник: [SDL_gamepad.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L834) · [SDL_gamepad.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L848)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9513800b4c9ed4ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadName](https://wiki.libsdl.org/SDL3/SDL_GetGamepadName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadNameForID`](../../docs/core_catalog/bindings/io.lm2#L803)

  Получите имя геймпада, зависящее от реализации.

  **Результат:** имя выбранного геймпада. Если имя не найдено, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadNameForID`](../../docs/core_catalog/bindings/io.lm2#L803):**

  ```lm2
  io\input\sdl\GetGamepadNameForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать перед открытием любых геймпадов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadName
  са: SDL_GetGamepads

  </details>

  **Реализация C:** [SDL_gamepad.c:3096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3096)

  Источник: [SDL_gamepad.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L558) · [SDL_gamepad.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6cbbb24af3389397).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadNameForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPath`](../../docs/core_catalog/bindings/io.lm2#L3005)

  Получите зависящий от реализации путь для открытого геймпада.

  **Результат:** путь для геймпада, зависящий от реализации, или NULL, если путь отсутствует или переданный идентификатор недействителен.

  **Форма вызова [`SDL_GetGamepadPath`](../../docs/core_catalog/bindings/io.lm2#L3005):**

  ```lm2
  io\input\sdl\GetGamepadPath(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadPathForID

  </details>

  **Реализация C:** [SDL_gamepad.c:4001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4001)

  Источник: [SDL_gamepad.h:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L850) · [SDL_gamepad.h:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L864)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41292a49dd4520c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadPath](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPathForID`](../../docs/core_catalog/bindings/io.lm2#L811)

  Получите путь, зависящий от реализации геймпада.

  **Результат:** путь выбранного геймпада. Если путь не найден, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadPathForID`](../../docs/core_catalog/bindings/io.lm2#L811):**

  ```lm2
  io\input\sdl\GetGamepadPathForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать перед открытием любых геймпадов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadPath
  са: SDL_GetGamepads

  </details>

  **Реализация C:** [SDL_gamepad.c:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3107)

  Источник: [SDL_gamepad.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L576) · [SDL_gamepad.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1408e538a5e2ca87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadPathForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPathForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L3023)

  Получите index игрока открытого геймпада.

  **Результат:** index игрока для геймпада или -1, если он недоступен.

  **Форма вызова [`SDL_GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L3023):**

  ```lm2
  io\input\sdl\GetGamepadPlayerIndex(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для геймпадов XInput возвращается index пользователя XInput.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetGamepadPlayerIndex

  </details>

  **Реализация C:** [SDL_gamepad.c:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4042)

  Источник: [SDL_gamepad.h:896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L896) · [SDL_gamepad.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L910)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_726b475d4a6986ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPlayerIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L838)

  Получите index игрока геймпада.

  **Результат:** index игрока геймпада или -1, если он недоступен.

  **Форма вызова [`SDL_GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L838):**

  ```lm2
  io\input\sdl\GetGamepadPlayerIndexForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать перед открытием любых геймпадов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadPlayerIndex
  са: SDL_GetGamepads

  </details>

  **Реализация C:** [SDL_gamepad.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3112)

  Источник: [SDL_gamepad.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L594) · [SDL_gamepad.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_028c2d1ce4f9c813).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadPlayerIndexForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPlayerIndexForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProduct`](../../docs/core_catalog/bindings/io.lm2#L2960)

  Получите продукт USB ID открытого геймпада, если таковой имеется.

  **Результат:** продукт USB ID или ноль, если он недоступен.

  **Форма вызова [`SDL_GetGamepadProduct`](../../docs/core_catalog/bindings/io.lm2#L2960):**

  ```lm2
  io\input\sdl\GetGamepadProduct(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если продукт ID недоступен, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadProductForID

  </details>

  **Реализация C:** [SDL_gamepad.c:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4076)

  Источник: [SDL_gamepad.h:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L945) · [SDL_gamepad.h:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L959)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_970fbbedf7a2bd85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadProduct](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProduct) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProductForID`](../../docs/core_catalog/bindings/io.lm2#L753)

  Приобретите продукт USB ID для геймпада, если он доступен.

  **Результат:** продукт USB ID выбранного геймпада. При вызове по недопустимому index эта function возвращает ноль.

  **Форма вызова [`SDL_GetGamepadProductForID`](../../docs/core_catalog/bindings/io.lm2#L753):**

  ```lm2
  io\input\sdl\GetGamepadProductForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать перед открытием любых геймпадов. Если продукт ID недоступен, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadProduct
  са: SDL_GetGamepads

  </details>

  **Реализация C:** [SDL_gamepad.c:3127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3127)

  Источник: [SDL_gamepad.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L648) · [SDL_gamepad.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L665)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aeb77d18af120d70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadProductForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProductForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProductVersion`](../../docs/core_catalog/bindings/io.lm2#L2967)

  Получите версию продукта открытого геймпада, если она доступна.

  **Результат:** версию продукта USB или ноль, если она недоступна.

  **Форма вызова [`SDL_GetGamepadProductVersion`](../../docs/core_catalog/bindings/io.lm2#L2967):**

  ```lm2
  io\input\sdl\GetGamepadProductVersion(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если версия продукта недоступна, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadProductVersionForID

  </details>

  **Реализация C:** [SDL_gamepad.c:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4086)

  Источник: [SDL_gamepad.h:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L961) · [SDL_gamepad.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L975)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55583181dbbd01ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadProductVersion](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProductVersion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L760)

  Получите версию геймпада, если таковая имеется.

  **Результат:** версию продукта выбранного геймпада. При вызове по недопустимому index эта function возвращает ноль.

  **Форма вызова [`SDL_GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L760):**

  ```lm2
  io\input\sdl\GetGamepadProductVersionForID(input_instance_id)
  ```

  <a id="worked-capi_0e0c3d330834a544"></a>
  **Пример на LMX · `SDL_GetGamepadProductVersionForID`**

  Соберём входные данные для `GetGamepadProductVersionForID` в одном описании метода.

  ```lm2
  ReadGetGamepadProductVersionForID:
      io\input\sdl\SDL_JoystickID: instance_id
      return: io\input\sdl\Uint16
      run:
          return: io\input\sdl\GetGamepadProductVersionForID(instance_id)
  ```

  При вызове `run` получим значение типа `Uint16`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать перед открытием любых геймпадов. Если версия продукта недоступна, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadProductVersion
  са: SDL_GetGamepads

  </details>

  **Реализация C:** [SDL_gamepad.c:3132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3132)

  Источник: [SDL_gamepad.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L667) · [SDL_gamepad.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L684)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0e0c3d330834a544).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadProductVersionForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProductVersionForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProperties`](../../docs/core_catalog/bindings/io.lm2#L2942)

  Получите свойства, связанные с открытым геймпадом.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadProperties`](../../docs/core_catalog/bindings/io.lm2#L2942):**

  ```lm2
  io\input\sdl\GetGamepadProperties(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти свойства используются совместно с базовым object джойстика.

  Следующие свойства, доступные read-only, предоставляются SDL:

  - `SDL_PROP_GAMEPAD_CAP_MONO_LED_BOOLEAN`: true, если этот геймпад оснащен LED с регулируемой яркостью.
  - `SDL_PROP_GAMEPAD_CAP_RGB_LED_BOOLEAN`: верно, если этот геймпад оснащен LED с регулируемым цветом.
  - `SDL_PROP_GAMEPAD_CAP_PLAYER_LED_BOOLEAN`: true, если на этом геймпаде есть игрок. LED
  - `SDL_PROP_GAMEPAD_CAP_RUMBLE_BOOLEAN`:  true, если на этом геймпаде есть грохот влево/вправо.
  - `SDL_PROP_GAMEPAD_CAP_TRIGGER_RUMBLE_BOOLEAN`: верно, если этот геймпад имеет простой звук триггера.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:3966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3966)

  Источник: [SDL_gamepad.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L785) · [SDL_gamepad.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9146e86fd1084567).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadProperties](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSerial`](../../docs/core_catalog/bindings/io.lm2#L3012)

  Получите серийный номер открытого геймпада, если таковой имеется.

  **Результат:** серийный номер или NULL, если он недоступен.

  **Форма вызова [`SDL_GetGamepadSerial`](../../docs/core_catalog/bindings/io.lm2#L3012):**

  ```lm2
  io\input\sdl\GetGamepadSerial(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает серийный номер геймпада или NULL, если он недоступен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4106)

  Источник: [SDL_gamepad.h:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L991) · [SDL_gamepad.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1003)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_936ce95f1cae951d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadSerial](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSerial) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadStringForType`](../../docs/core_catalog/bindings/io.lm2#L590)

  Преобразование перечисления SDL_GamepadType в string.

  **Результат:** string для данного type или NULL, если указан недопустимый type. Возвращаемая string имеет format, используемый string сопоставления SDL_Gamepad.

  **Форма вызова [`SDL_GetGamepadStringForType`](../../docs/core_catalog/bindings/io.lm2#L590):**

  ```lm2
  io\input\sdl\GetGamepadStringForType(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  преобразовать перечисление в его строковый эквивалент

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadTypeFromString

  </details>

  **Реализация C:** [SDL_gamepad.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-1525)

  Источник: [SDL_gamepad.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L1522) · [SDL_gamepad.h:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db1c4cdf04365c9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadStringForType](https://wiki.libsdl.org/SDL3/SDL_GetGamepadStringForType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2900)

  Получите type открытого геймпада.

  **Результат:** type геймпада или SDL_GAMEPAD_TYPE_UNKNOWN, если он недоступен.

  **Форма вызова [`SDL_GetGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2900):**

  ```lm2
  io\input\sdl\GetGamepadType(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadTypeForID

  </details>

  **Реализация C:** [SDL_gamepad.c:4011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4011)

  Источник: [SDL_gamepad.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L866) · [SDL_gamepad.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f36e161bed262fad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadType](https://wiki.libsdl.org/SDL3/SDL_GetGamepadType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L723)

  Получите type геймпада.

  **Результат:** type геймпада.

  **Форма вызова [`SDL_GetGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L723):**

  ```lm2
  io\input\sdl\GetGamepadTypeForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать перед открытием любых геймпадов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadType
  са: SDL_GetGamepads
  са: SDL_GetRealGamepadTypeForID

  </details>

  **Реализация C:** [SDL_gamepad.c:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3137)

  Источник: [SDL_gamepad.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L686) · [SDL_gamepad.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ee764e1d8c2b7f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadTypeForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadTypeFromString`](../../docs/core_catalog/bindings/io.lm2#L1463)

  Преобразуйте string в перечисление SDL_GamepadType.

  **Результат:** перечисление SDL_GamepadType, соответствующее входной string, или `SDL_GAMEPAD_TYPE_UNKNOWN`, если совпадение не найдено.

  **Форма вызова [`SDL_GetGamepadTypeFromString`](../../docs/core_catalog/bindings/io.lm2#L1463):**

  ```lm2
  io\input\sdl\GetGamepadTypeFromString(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вызывается внутренне для преобразования string сопоставления SDL_Gamepad для базового джойстика в согласованное сопоставление SDL_Gamepad.
  Обычно вам не нужно вызывать эту function, если вы не анализируете сопоставления SDL_Gamepad в своем собственном коде.

  преобразовать string в ее эквивалент перечисления

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadStringForType

  </details>

  **Реализация C:** [SDL_gamepad.c:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-1502)

  Источник: [SDL_gamepad.c:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L1499) · [SDL_gamepad.h:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f4ca1aa973d80ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadTypeFromString](https://wiki.libsdl.org/SDL3/SDL_GetGamepadTypeFromString) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadVendor`](../../docs/core_catalog/bindings/io.lm2#L2974)

  Получите USB поставщика ID открытого геймпада, если таковой имеется.

  **Результат:** поставщик USB ID или ноль, если он недоступен.

  **Форма вызова [`SDL_GetGamepadVendor`](../../docs/core_catalog/bindings/io.lm2#L2974):**

  ```lm2
  io\input\sdl\GetGamepadVendor(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если поставщик ID недоступен, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadVendorForID

  </details>

  **Реализация C:** [SDL_gamepad.c:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4066)

  Источник: [SDL_gamepad.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L929) · [SDL_gamepad.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L943)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e054f6aefa8c70eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadVendor](https://wiki.libsdl.org/SDL3/SDL_GetGamepadVendor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadVendorForID`](../../docs/core_catalog/bindings/io.lm2#L767)

  Получите геймпад USB от производителя ID, если таковой имеется.

  **Результат:** поставщик USB ID выбранного геймпада. При вызове по недопустимому index эта function возвращает ноль.

  **Форма вызова [`SDL_GetGamepadVendorForID`](../../docs/core_catalog/bindings/io.lm2#L767):**

  ```lm2
  io\input\sdl\GetGamepadVendorForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать перед открытием любых геймпадов. Если поставщик ID недоступен, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadVendor
  са: SDL_GetGamepads

  </details>

  **Реализация C:** [SDL_gamepad.c:3122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3122)

  Источник: [SDL_gamepad.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L629) · [SDL_gamepad.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L646)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd38e97f01577cad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadVendorForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadVendorForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L3263)

  Получите версию прошивки открытого джойстика, если таковая имеется.

  **Результат:** версию прошивки выбранного джойстика или 0, если она недоступна.

  **Форма вызова [`SDL_GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L3263):**

  ```lm2
  io\input\sdl\GetJoystickFirmwareVersion(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если версия прошивки недоступна, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3638)

  Источник: [SDL_joystick.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L909) · [SDL_joystick.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L922)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ed7afb14ca56aea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickFirmwareVersion](https://wiki.libsdl.org/SDL3/SDL_GetJoystickFirmwareVersion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickFromID`](../../docs/core_catalog/bindings/io.lm2#L902)

  Получите SDL_Joystick, связанный с instance ID, если он был открыт.

  **Результат:** SDL_Joystick в случае успеха или NULL в случае неудачи или если он еще не был открыт; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickFromID`](../../docs/core_catalog/bindings/io.lm2#L902):**

  ```lm2
  io\input\sdl\GetJoystickFromID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Верните SDL_Joystick, связанный с идентификатором instance.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1908)

  Источник: [SDL_joystick.c:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1905) · [SDL_joystick.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0919ad7206e2ddb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickFromID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickFromID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1512)

  Получите SDL_Joystick, связанный с index игрока.

  **Результат:** SDL_Joystick в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1512):**

  ```lm2
  io\input\sdl\GetJoystickFromPlayerIndex(input_player_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает SDL_Joystick, связанный с index игрока.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickPlayerIndex
  са: SDL_SetJoystickPlayerIndex

  </details>

  **Реализация C:** [SDL_joystick.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1925)

  Источник: [SDL_joystick.c:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1922) · [SDL_joystick.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67e8863861195a1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickFromPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetJoystickFromPlayerIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickGUID`](../../docs/core_catalog/bindings/io.lm2#L3206)

  Получите зависящий от реализации GUID для джойстика.

  **Результат:** GUID данного джойстика. При вызове по недопустимому index эта function возвращает ноль GUID; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickGUID`](../../docs/core_catalog/bindings/io.lm2#L3206):**

  ```lm2
  io\input\sdl\GetJoystickGUID(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этой function требуется открытый джойстик.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickGUIDForID
  са: SDL_GUIDToString

  </details>

  **Реализация C:** [SDL_joystick.c:3566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3566)

  Источник: [SDL_joystick.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L842) · [SDL_joystick.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88b29367da767372).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickGUID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickGUID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L712)

  Получите зависящий от реализации GUID джойстика.

  **Результат:** GUID выбранного джойстика. При вызове с недопустимым instance_id эта function возвращает ноль GUID.

  **Форма вызова [`SDL_GetJoystickGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L712):**

  ```lm2
  io\input\sdl\GetJoystickGUIDForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия каких-либо джойстиков.

  вернуть руководство для этого index

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickGUID
  са: SDL_GUIDToString

  </details>

  **Реализация C:** [SDL_joystick.c:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3488)

  Источник: [SDL_joystick.c:3487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L3487) · [SDL_joystick.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36809819eab90aea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickGUIDForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickGUIDForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/io.lm2#L1571)

  Получите информацию об устройстве, закодированную в structure SDL_GUID.

  **Форма вызова [`SDL_GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/io.lm2#L1571):**

  ```lm2
  io\input\sdl\GetJoystickGUIDInfo(input_guid input_vendor input_product input_version input_crc16)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickGUIDForID

  </details>

  **Реализация C:** [SDL_joystick.c:2860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2860)

  Источник: [SDL_joystick.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L953) · [SDL_joystick.h:972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L972)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad3fd57330e52007).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickGUIDInfo](https://wiki.libsdl.org/SDL3/SDL_GetJoystickGUIDInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickID`](../../docs/core_catalog/bindings/io.lm2#L3230)

  Получите instance ID открытого джойстика.

  **Результат:** instance ID указанного джойстика в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickID`](../../docs/core_catalog/bindings/io.lm2#L3230):**

  ```lm2
  io\input\sdl\GetJoystickID(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите идентификатор instance для этого открытого джойстика.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:1890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1890)

  Источник: [SDL_joystick.c:1887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1887) · [SDL_joystick.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2daaea183ea944ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickName`](../../docs/core_catalog/bindings/io.lm2#L3296)

  Получите имя джойстика, зависящее от реализации.

  **Результат:** имя выбранного джойстика. Если имя не найдено, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickName`](../../docs/core_catalog/bindings/io.lm2#L3296):**

  ```lm2
  io\input\sdl\GetJoystickName(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить понятное имя этого джойстика

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickNameForID

  </details>

  **Реализация C:** [SDL_joystick.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1965)

  Источник: [SDL_joystick.c:1962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1962) · [SDL_joystick.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9719d5a4182d669).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickName](https://wiki.libsdl.org/SDL3/SDL_GetJoystickName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickNameForID`](../../docs/core_catalog/bindings/io.lm2#L819)

  Получите имя джойстика, зависящее от реализации.

  **Результат:** имя выбранного джойстика. Если имя не найдено, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickNameForID`](../../docs/core_catalog/bindings/io.lm2#L819):**

  ```lm2
  io\input\sdl\GetJoystickNameForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия каких-либо джойстиков.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickName
  са: SDL_GetJoysticks

  </details>

  **Реализация C:** [SDL_joystick.c:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1040)

  Источник: [SDL_joystick.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L232) · [SDL_joystick.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e20500eb80cdd01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickNameForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPath`](../../docs/core_catalog/bindings/io.lm2#L3304)

  Получите путь джойстика, зависящий от реализации.

  **Результат:** путь выбранного джойстика. Если путь не найден, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickPath`](../../docs/core_catalog/bindings/io.lm2#L3304):**

  ```lm2
  io\input\sdl\GetJoystickPath(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите путь, зависящий от реализации этого джойстика.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickPathForID

  </details>

  **Реализация C:** [SDL_joystick.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1989)

  Источник: [SDL_joystick.c:1986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1986) · [SDL_joystick.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L793)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f9ebbf63a0f1c75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickPath](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPathForID`](../../docs/core_catalog/bindings/io.lm2#L827)

  Получите путь джойстика, зависящий от реализации.

  **Результат:** путь выбранного джойстика. Если путь не найден, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickPathForID`](../../docs/core_catalog/bindings/io.lm2#L827):**

  ```lm2
  io\input\sdl\GetJoystickPathForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия каких-либо джойстиков.

  Получить путь джойстика, зависящий от реализации

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickPath
  са: SDL_GetJoysticks

  </details>

  **Реализация C:** [SDL_joystick.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1054)

  Источник: [SDL_joystick.c:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1051) · [SDL_joystick.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16340c53e5703ec5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickPathForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPathForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L3322)

  Получите index игрока открытого джойстика.

  **Результат:** index игрока или -1, если он недоступен.

  **Форма вызова [`SDL_GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L3322):**

  ```lm2
  io\input\sdl\GetJoystickPlayerIndex(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для контроллеров XInput возвращается index пользователя XInput. Многие джойстики не смогут предоставить эту информацию.

  Получите index игрока открытого джойстика или -1, если он недоступен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetJoystickPlayerIndex

  </details>

  **Реализация C:** [SDL_joystick.c:2012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2012)

  Источник: [SDL_joystick.c:2009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L2009) · [SDL_joystick.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe8da8cc9ea6ad4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPlayerIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L845)

  Получите index игрока джойстика.

  **Результат:** номер игрока джойстика или -1, если он недоступен.

  **Форма вызова [`SDL_GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L845):**

  ```lm2
  io\input\sdl\GetJoystickPlayerIndexForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия каких-либо джойстиков.

  Получите index игрока джойстика или -1, если он недоступен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickPlayerIndex
  са: SDL_GetJoysticks

  </details>

  **Реализация C:** [SDL_joystick.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1075)

  Источник: [SDL_joystick.c:1072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1072) · [SDL_joystick.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_212293911eb1dec0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickPlayerIndexForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPlayerIndexForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProduct`](../../docs/core_catalog/bindings/io.lm2#L3270)

  Получите продукт USB ID открытого джойстика, если таковой имеется.

  **Результат:** продукт USB ID выбранного джойстика или 0, если он недоступен.

  **Форма вызова [`SDL_GetJoystickProduct`](../../docs/core_catalog/bindings/io.lm2#L3270):**

  ```lm2
  io\input\sdl\GetJoystickProduct(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если продукт ID недоступен, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickProductForID

  </details>

  **Реализация C:** [SDL_joystick.c:3606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3606)

  Источник: [SDL_joystick.h:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L877) · [SDL_joystick.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f122b33d8f32e12d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickProduct](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProduct) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProductForID`](../../docs/core_catalog/bindings/io.lm2#L775)

  Приобретите джойстик USB ID, если таковой имеется.

  **Результат:** продукт USB ID выбранного джойстика. При вызове с недопустимым instance_id эта function возвращает 0.

  **Форма вызова [`SDL_GetJoystickProductForID`](../../docs/core_catalog/bindings/io.lm2#L775):**

  ```lm2
  io\input\sdl\GetJoystickProductForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия каких-либо джойстиков. Если продукт ID недоступен, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickProduct
  са: SDL_GetJoysticks

  </details>

  **Реализация C:** [SDL_joystick.c:3524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3524)

  Источник: [SDL_joystick.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L322) · [SDL_joystick.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29982f6cafcfc69d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickProductForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProductForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProductVersion`](../../docs/core_catalog/bindings/io.lm2#L3277)

  Получите версию продукта открытого джойстика, если она доступна.

  **Результат:** версию продукта выбранного джойстика или 0, если она недоступна.

  **Форма вызова [`SDL_GetJoystickProductVersion`](../../docs/core_catalog/bindings/io.lm2#L3277):**

  ```lm2
  io\input\sdl\GetJoystickProductVersion(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если версия продукта недоступна, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickProductVersionForID

  </details>

  **Реализация C:** [SDL_joystick.c:3629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3629)

  Источник: [SDL_joystick.h:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L893) · [SDL_joystick.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L907)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91de7357981f4899).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickProductVersion](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProductVersion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L783)

  Получите версию джойстика, если она доступна.

  **Результат:** версию продукта выбранного джойстика. При вызове с недопустимым instance_id эта function возвращает 0.

  **Форма вызова [`SDL_GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L783):**

  ```lm2
  io\input\sdl\GetJoystickProductVersionForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия каких-либо джойстиков. Если версия продукта недоступна, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickProductVersion
  са: SDL_GetJoysticks

  </details>

  **Реализация C:** [SDL_joystick.c:3543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3543)

  Источник: [SDL_joystick.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L341) · [SDL_joystick.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2876610c4ca4894e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickProductVersionForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProductVersionForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProperties`](../../docs/core_catalog/bindings/io.lm2#L3252)

  Получите свойства, связанные с джойстиком.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickProperties`](../../docs/core_catalog/bindings/io.lm2#L3252):**

  ```lm2
  io\input\sdl\GetJoystickProperties(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие свойства, доступные read-only, предоставляются SDL:

  - `SDL_PROP_JOYSTICK_CAP_MONO_LED_BOOLEAN`: : true, если этот джойстик оснащен LED с регулируемой яркостью.
  - `SDL_PROP_JOYSTICK_CAP_RGB_LED_BOOLEAN`: true, если этот джойстик оснащен LED с регулируемым цветом.
  - `SDL_PROP_JOYSTICK_CAP_PLAYER_LED_BOOLEAN`: true, если на этом джойстике есть плеер. LED
  - `SDL_PROP_JOYSTICK_CAP_RUMBLE_BOOLEAN`:  true, если на этом джойстике есть грохот влево/вправо.
  - `SDL_PROP_JOYSTICK_CAP_TRIGGER_RUMBLE_BOOLEAN`: верно, если этот джойстик имеет простой звук триггера.

  Получить свойства, связанные с джойстиком

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1944)

  Источник: [SDL_joystick.c:1941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1941) · [SDL_joystick.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L746)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5dc73301a26505d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickProperties](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickSerial`](../../docs/core_catalog/bindings/io.lm2#L3311)

  Получите серийный номер открытого джойстика, если таковой имеется.

  **Результат:** серийный номер выбранного джойстика или NULL, если он недоступен.

  **Форма вызова [`SDL_GetJoystickSerial`](../../docs/core_catalog/bindings/io.lm2#L3311):**

  ```lm2
  io\input\sdl\GetJoystickSerial(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает серийный номер джойстика или NULL, если он недоступен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:3653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3653)

  Источник: [SDL_joystick.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L924) · [SDL_joystick.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L937)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03a0efe22766d595).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickSerial](https://wiki.libsdl.org/SDL3/SDL_GetJoystickSerial) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickType`](../../docs/core_catalog/bindings/io.lm2#L3241)

  Получить type открытого джойстика.

  **Результат:** SDL_JoystickType выбранного джойстика.

  **Форма вызова [`SDL_GetJoystickType`](../../docs/core_catalog/bindings/io.lm2#L3241):**

  ```lm2
  io\input\sdl\GetJoystickType(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickTypeForID

  </details>

  **Реализация C:** [SDL_joystick.c:3668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3668)

  Источник: [SDL_joystick.h:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L939) · [SDL_joystick.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L951)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fecb2efbedfa4200).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickType](https://wiki.libsdl.org/SDL3/SDL_GetJoystickType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickTypeForID`](../../docs/core_catalog/bindings/io.lm2#L742)

  Получите type джойстика, если он доступен.

  **Результат:** SDL_JoystickType выбранного джойстика. При вызове с недопустимым instance_id эта function возвращает `SDL_JOYSTICK_TYPE_UNKNOWN`.

  **Форма вызова [`SDL_GetJoystickTypeForID`](../../docs/core_catalog/bindings/io.lm2#L742):**

  ```lm2
  io\input\sdl\GetJoystickTypeForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия каких-либо джойстиков.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickType
  са: SDL_GetJoysticks

  </details>

  **Реализация C:** [SDL_joystick.c:3552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3552)

  Источник: [SDL_joystick.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L360) · [SDL_joystick.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4220d07413e7df9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickTypeForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickVendor`](../../docs/core_catalog/bindings/io.lm2#L3284)

  Получите у поставщика USB ID открытого джойстика, если таковой имеется.

  **Результат:** поставщик USB ID выбранного джойстика или 0, если он недоступен.

  **Форма вызова [`SDL_GetJoystickVendor`](../../docs/core_catalog/bindings/io.lm2#L3284):**

  ```lm2
  io\input\sdl\GetJoystickVendor(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если поставщик ID недоступен, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickVendorForID

  </details>

  **Реализация C:** [SDL_joystick.c:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3583)

  Источник: [SDL_joystick.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L861) · [SDL_joystick.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L875)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a852fb263630303b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickVendor](https://wiki.libsdl.org/SDL3/SDL_GetJoystickVendor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickVendorForID`](../../docs/core_catalog/bindings/io.lm2#L791)

  Приобретите джойстик USB у поставщика ID, если таковой имеется.

  **Результат:** поставщик USB ID выбранного джойстика. При вызове с недопустимым instance_id эта function возвращает 0.

  **Форма вызова [`SDL_GetJoystickVendorForID`](../../docs/core_catalog/bindings/io.lm2#L791):**

  ```lm2
  io\input\sdl\GetJoystickVendorForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия каких-либо джойстиков. Если поставщик ID недоступен, эта function возвращает 0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickVendor
  са: SDL_GetJoysticks

  </details>

  **Реализация C:** [SDL_joystick.c:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3505)

  Источник: [SDL_joystick.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L303) · [SDL_joystick.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b761b66e8ffee13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickVendorForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickVendorForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickAxes`](../../docs/core_catalog/bindings/io.lm2#L3330)

  Получите количество элементов управления общей осью на джойстике.

  **Результат:** количество элементов управления осями/количество осей в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetNumJoystickAxes`](../../docs/core_catalog/bindings/io.lm2#L3330):**

  ```lm2
  io\input\sdl\GetNumJoystickAxes(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Часто джойстик на игровом контроллере будет выглядеть либо как отдельные кнопки 4, либо как шляпа POV, а не как оси, но все это зависит от устройства и платформы.

  Получите количество элементов управления многомерной осью на джойстике.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickAxis
  са: SDL_GetNumJoystickBalls
  са: SDL_GetNumJoystickButtons
  са: SDL_GetNumJoystickHats

  </details>

  **Реализация C:** [SDL_joystick.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1675)

  Источник: [SDL_joystick.c:1672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1672) · [SDL_joystick.h:1000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5938cd522dc608fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumJoystickAxes](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickAxes) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetRealGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2907)

  Получите type открытого геймпада, игнорируя любые переопределения сопоставления.

  **Результат:** type геймпада или SDL_GAMEPAD_TYPE_UNKNOWN, если он недоступен.

  **Форма вызова [`SDL_GetRealGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2907):**

  ```lm2
  io\input\sdl\GetRealGamepadType(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRealGamepadTypeForID

  </details>

  **Реализация C:** [SDL_gamepad.c:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4032)

  Источник: [SDL_gamepad.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L881) · [SDL_gamepad.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L894)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0edb0043a8111fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRealGamepadType](https://wiki.libsdl.org/SDL3/SDL_GetRealGamepadType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L730)

  Получите type геймпада, игнорируя любые переопределения сопоставления.

  **Результат:** type геймпада.

  **Форма вызова [`SDL_GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L730):**

  ```lm2
  io\input\sdl\GetRealGamepadTypeForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать перед открытием любых геймпадов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadTypeForID
  са: SDL_GetGamepads
  са: SDL_GetRealGamepadType

  </details>

  **Реализация C:** [SDL_gamepad.c:3167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3167)

  Источник: [SDL_gamepad.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L704) · [SDL_gamepad.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L720)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94ed8509d0675649).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRealGamepadTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetRealGamepadTypeForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1996)

  Установите index игрока открытого геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1996):**

  ```lm2
  io\input\sdl\SetGamepadPlayerIndex(input_gamepad input_player_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить index игрока открытого геймпада

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGamepadPlayerIndex

  </details>

  **Реализация C:** [SDL_gamepad.c:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4055)

  Источник: [SDL_gamepad.c:4052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L4052) · [SDL_gamepad.h:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L912)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3780d3a1e7ef9100).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetGamepadPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_SetGamepadPlayerIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2358)

  Установите index игрока открытого джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2358):**

  ```lm2
  io\input\sdl\SetJoystickPlayerIndex(input_joystick input_player_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить index игрока открытого джойстика

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetJoystickPlayerIndex

  </details>

  **Реализация C:** [SDL_joystick.c:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2030)

  Источник: [SDL_joystick.c:2027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L2027) · [SDL_joystick.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L825)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_600927a9c87561df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_SetJoystickPlayerIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Эффекты и индикация

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

| Аргументы | Назначение и применение |
| --- | --- |
| `joystick`, `gamepad` | Открытое устройство, которому отправляются эффекты или цвет LED. |
| `low_frequency_rumble`, `high_frequency_rumble`, `duration_ms`, `left_rumble`, `right_rumble` | Сила соответствующих моторов задаётся Uint16 от 0 до 65535, длительность — в миллисекундах. Нулевые силы останавливают вибрацию. |
| `data`, `size` | Send*Effect читает описание эффекта из входного буфера на size байтов; формат зависит от устройства. |
| `red`, `green`, `blue` | Входные компоненты LED от 0 до 255. |

- [`io\input\IsJoystickHaptic`](../../docs/core_catalog/bindings/io.lm2#L3362)

  Запросите, есть ли у джойстика тактильные функции.

  **Результат:** true, если джойстик тактильный, или false, если нет.

  **Форма вызова [`SDL_IsJoystickHaptic`](../../docs/core_catalog/bindings/io.lm2#L3362):**

  ```lm2
  io\input\sdl\IsJoystickHaptic(input_joystick)
  ```

  <a id="worked-capi_38c0711c98c8cdf9"></a>
  **Пример на LMX · `SDL_IsJoystickHaptic`**

  Сохраним ответ `IsJoystickHaptic` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag io\input\sdl\IsJoystickHaptic(joystick)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenHapticFromJoystick

  </details>

  **Реализация C:** [SDL_haptic.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-303)

  Источник: [SDL_haptic.h:1080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1080) · [SDL_haptic.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1090)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38c0711c98c8cdf9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsJoystickHaptic](https://wiki.libsdl.org/SDL3/SDL_IsJoystickHaptic) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenHapticFromJoystick`](../../docs/core_catalog/bindings/io.lm2#L3382)

  Откройте тактильное устройство для использования с джойстика.

  **Результат:** действительный идентификатор тактильного устройства в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenHapticFromJoystick`](../../docs/core_catalog/bindings/io.lm2#L3382):**

  ```lm2
  io\input\sdl\OpenHapticFromJoystick(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вам все равно придется закрывать тактильное устройство отдельно. Джойстиком он не закроется.

  При открытии с помощью джойстика необходимо сначала закрыть тактильное устройство, а затем закрыть джойстик. В противном случае в некоторых реализациях тактильное устройство также станет нераспределенным, и вы не сможете использовать обратную связь по принуждению на этом устройстве.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseHaptic
  са: SDL_IsJoystickHaptic

  </details>

  **Реализация C:** [SDL_haptic.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-324)

  Источник: [SDL_haptic.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1092) · [SDL_haptic.h:1112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1112)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bb58242c8fe1733).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenHapticFromJoystick](https://wiki.libsdl.org/SDL3/SDL_OpenHapticFromJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleGamepad`](../../docs/core_catalog/bindings/io.lm2#L1947)

  Запустите эффект грохота на геймпаде.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RumbleGamepad`](../../docs/core_catalog/bindings/io.lm2#L1947):**

  ```lm2
  io\input\sdl\RumbleGamepad(input_gamepad input_low_frequency_rumble input_high_frequency_rumble input_duration_ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждый вызов этой function отменяет любой предыдущий эффект грохота, а вызов ее с интенсивностью 0 останавливает любой грохот.

  Эта function требует, чтобы вы обработали события SDL или вызвали SDL_UpdateJoysticks() для обновления состояния грохота.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4263)

  Источник: [SDL_gamepad.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1514) · [SDL_gamepad.h:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_133c339339da6643).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RumbleGamepad](https://wiki.libsdl.org/SDL3/SDL_RumbleGamepad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleGamepadTriggers`](../../docs/core_catalog/bindings/io.lm2#L1930)

  Запустите эффект грохота в триггерах геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RumbleGamepadTriggers`](../../docs/core_catalog/bindings/io.lm2#L1930):**

  ```lm2
  io\input\sdl\RumbleGamepadTriggers(input_gamepad input_left_rumble input_right_rumble input_duration_ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждый вызов этой function отменяет любой предыдущий эффект грохота триггера, а вызов ее с интенсивностью 0 останавливает любой грохот.

  Обратите внимание, что это урчание _triggers_, а не геймпада в целом. В настоящее время это поддерживается только на геймпадах Xbox One. Если вам нужен (более распространенный) грохот всего геймпада, используйте вместо этого SDL_RumbleGamepad().

  Эта function требует от вас обработки событий SDL или вызова SDL_UpdateJoysticks() для обновления состояния грохота.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RumbleGamepad

  </details>

  **Реализация C:** [SDL_gamepad.c:4273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4273)

  Источник: [SDL_gamepad.h:1538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1538) · [SDL_gamepad.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1566)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff5f82670245eaa3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RumbleGamepadTriggers](https://wiki.libsdl.org/SDL3/SDL_RumbleGamepadTriggers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleJoystick`](../../docs/core_catalog/bindings/io.lm2#L2269)

  Запустите эффект грохота.

  **Результат:** true или false, если этот джойстик не поддерживает функцию Rumble.

  **Форма вызова [`SDL_RumbleJoystick`](../../docs/core_catalog/bindings/io.lm2#L2269):**

  ```lm2
  io\input\sdl\RumbleJoystick(input_joystick input_low_frequency_rumble input_high_frequency_rumble input_duration_ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждый вызов этой function отменяет любой предыдущий эффект грохота, а вызов ее с интенсивностью 0 останавливает любой грохот.

  Эта function требует, чтобы вы обработали события SDL или вызвали SDL_UpdateJoysticks() для обновления состояния грохота.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2045)

  Источник: [SDL_joystick.h:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1238) · [SDL_joystick.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0975cf82240c5c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RumbleJoystick](https://wiki.libsdl.org/SDL3/SDL_RumbleJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleJoystickTriggers`](../../docs/core_catalog/bindings/io.lm2#L2252)

  Запустите эффект грохота в триггерах джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RumbleJoystickTriggers`](../../docs/core_catalog/bindings/io.lm2#L2252):**

  ```lm2
  io\input\sdl\RumbleJoystickTriggers(input_joystick input_left_rumble input_right_rumble input_duration_ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждый вызов этой function отменяет любой предыдущий эффект грохота триггера, а вызов ее с интенсивностью 0 останавливает любой грохот.

  Обратите внимание, что это урчание _triggers_, а не игрового контроллера в целом. В настоящее время это поддерживается только на контроллерах Xbox One. Если вам нужен (более распространенный) грохот всего контроллера, используйте вместо этого SDL_RumbleJoystick().

  Эта function требует от вас обработки событий SDL или вызова SDL_UpdateJoysticks() для обновления состояния грохота.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RumbleJoystick

  </details>

  **Реализация C:** [SDL_joystick.c:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2089)

  Источник: [SDL_joystick.h:1261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1261) · [SDL_joystick.h:1290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13974f2aa8917344).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RumbleJoystickTriggers](https://wiki.libsdl.org/SDL3/SDL_RumbleJoystickTriggers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SendGamepadEffect`](../../docs/core_catalog/bindings/io.lm2#L1981)

  Отправьте packet эффектов, специфичный для геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SendGamepadEffect`](../../docs/core_catalog/bindings/io.lm2#L1981):**

  ```lm2
  io\input\sdl\SendGamepadEffect(input_gamepad input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4293)

  Источник: [SDL_gamepad.h:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1590) · [SDL_gamepad.h:1603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f422bde2c52a61ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SendGamepadEffect](https://wiki.libsdl.org/SDL3/SDL_SendGamepadEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SendJoystickEffect`](../../docs/core_catalog/bindings/io.lm2#L2303)

  Отправьте packet эффектов, специфичный для джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SendJoystickEffect`](../../docs/core_catalog/bindings/io.lm2#L2303):**

  ```lm2
  io\input\sdl\SendJoystickEffect(input_joystick input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:2160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2160)

  Источник: [SDL_joystick.h:1314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1314) · [SDL_joystick.h:1327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1327)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5c220499288a176).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SendJoystickEffect](https://wiki.libsdl.org/SDL3/SDL_SendJoystickEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadLED`](../../docs/core_catalog/bindings/io.lm2#L1965)

  Обновите цвет LED геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetGamepadLED`](../../docs/core_catalog/bindings/io.lm2#L1965):**

  ```lm2
  io\input\sdl\SetGamepadLED(input_gamepad input_red input_green input_blue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примером джойстика LED является индикатор на задней панели контроллера DualShock 4 PlayStation 4.

  Для геймпадов с одним цветом LED в качестве яркости LED будет использоваться максимальное из значений RGB.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4283)

  Источник: [SDL_gamepad.h:1568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1568) · [SDL_gamepad.h:1588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5bc03635a40680af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetGamepadLED](https://wiki.libsdl.org/SDL3/SDL_SetGamepadLED) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickLED`](../../docs/core_catalog/bindings/io.lm2#L2287)

  Обновите цвет LED джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickLED`](../../docs/core_catalog/bindings/io.lm2#L2287):**

  ```lm2
  io\input\sdl\SetJoystickLED(input_joystick input_red input_green input_blue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примером джойстика LED является индикатор на задней панели контроллера DualShock 4 PlayStation 4.

  Для джойстиков с одноцветным LED в качестве яркости LED будет использоваться максимальное из значений RGB.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2129)

  Источник: [SDL_joystick.h:1292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1292) · [SDL_joystick.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1312)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81e79a5898f90c5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickLED](https://wiki.libsdl.org/SDL3/SDL_SetJoystickLED) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Instance_id — SDL_JoystickID устройства; Open возвращает открытый gamepad или joystick для следующих операций.

- [`io\input\OpenGamepad`](../../docs/core_catalog/bindings/io.lm2#L890)

  Откройте геймпад для использования.

  **Результат:** идентификатор геймпада или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenGamepad`](../../docs/core_catalog/bindings/io.lm2#L890):**

  ```lm2
  io\input\sdl\OpenGamepad(input_instance_id)
  ```

  <a id="worked-capi_af464113b3c0a0a6"></a>
  **Пример на LMX · `SDL_OpenGamepad`**

  Сохраним адрес, возвращённый `OpenGamepad`, и проверим его перед обращением к данным.

  ```lm2
  @io\input\sdl\SDL_Gamepad: address io\input\sdl\OpenGamepad(instance_id)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте геймпад для использования

  Эта function возвращает идентификатор геймпада или NULL, если произошла ошибка.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseGamepad
  са: SDL_IsGamepad

  </details>

  **Реализация C:** [SDL_gamepad.c:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3326)

  Источник: [SDL_gamepad.c:3321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_gamepad.c#L3321) · [SDL_gamepad.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L740)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af464113b3c0a0a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenGamepad](https://wiki.libsdl.org/SDL3/SDL_OpenGamepad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenJoystick`](../../docs/core_catalog/bindings/io.lm2#L909)

  Откройте джойстик для использования.

  **Результат:** идентификатор джойстика или NULL в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenJoystick`](../../docs/core_catalog/bindings/io.lm2#L909):**

  ```lm2
  io\input\sdl\OpenJoystick(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подсистему джойстика необходимо инициализировать, прежде чем джойстик можно будет открыть для использования.

  Откройте джойстик для использования — index, передаваемый в качестве argument, относится к N-му джойстику в системе.  Этот index представляет собой значение, которое будет идентифицировать этот джойстик в будущих событиях с джойстиком.

  Эта function возвращает идентификатор джойстика или NULL, если произошла ошибка.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseJoystick

  </details>

  **Реализация C:** [SDL_joystick.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1330)

  Источник: [SDL_joystick.c:1323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/joystick/SDL_joystick.c#L1323) · [SDL_joystick.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3aea13bbcf7d101f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenJoystick](https://wiki.libsdl.org/SDL3/SDL_OpenJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Enabled включает или выключает события gamepad либо joystick.

- [`io\input\SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2653)

  Установите состояние обработки событий геймпада.

  **Форма вызова [`SDL_SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2653):**

  ```lm2
  io\input\sdl\SetGamepadEventsEnabled(input_enabled)
  ```

  <a id="worked-capi_0c671e049c82e9ff"></a>
  **Пример на LMX · `SDL_SetGamepadEventsEnabled`**

  Вызовем `SetGamepadEventsEnabled` только при изменении настроек.

  ```lm2
  if: settingsChanged
      io\input\sdl\SetGamepadEventsEnabled(enabled)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если события геймпада отключены, вы должны самостоятельно вызвать SDL_UpdateGamepads() и проверить состояние геймпада, когда вам нужна информация о геймпаде.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GamepadEventsEnabled
  са: SDL_UpdateGamepads

  </details>

  **Реализация C:** [SDL_gamepad.c:4476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4476)

  Источник: [SDL_gamepad.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1092) · [SDL_gamepad.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gamepad.h#L1107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c671e049c82e9ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetGamepadEventsEnabled](https://wiki.libsdl.org/SDL3/SDL_SetGamepadEventsEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2659)

  Установите состояние обработки событий джойстика.

  **Форма вызова [`SDL_SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2659):**

  ```lm2
  io\input\sdl\SetJoystickEventsEnabled(input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если события джойстика отключены, вы должны самостоятельно вызвать SDL_UpdateJoysticks() и проверить состояние джойстика, когда вам нужна информация о джойстике.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_JoystickEventsEnabled
  са: SDL_UpdateJoysticks

  </details>

  **Реализация C:** [SDL_joystick.c:2837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2837)

  Источник: [SDL_joystick.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1081) · [SDL_joystick.h:1097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_joystick.h#L1097)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28a219371b774ad7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickEventsEnabled](https://wiki.libsdl.org/SDL3/SDL_SetJoystickEventsEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-touch"></a>
## Сенсорный ввод и перо

Контакт или перо имеет идентификатор и координаты; дополнительные свойства зависят от устройства.

| Аргументы | Назначение и применение |
| --- | --- |
| `instance_id` | SDL_PenID для запроса вида пера либо SDL_HapticID для открытия тактильного устройства. |
| `touchID` | Сенсорное устройство для запроса имени, типа или текущих контактов. |
| `count` | Выходное число устройств или пальцев в возвращённом массиве. |

- [`io\input\GetPenDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1070)

  Получите type устройства данного пера.

  **Результат:** type устройства данного пера или SDL_PEN_DEVICE_TYPE_INVALID в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetPenDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1070):**

  ```lm2
  io\input\sdl\GetPenDeviceType(input_instance_id)
  ```

  <a id="worked-capi_f884441ba237fe30"></a>
  **Пример на LMX · `SDL_GetPenDeviceType`**

  Соберём входные данные для `GetPenDeviceType` в одном описании метода.

  ```lm2
  ReadGetPenDeviceType:
      io\input\sdl\SDL_PenID: instance_id
      return: io\input\sdl\SDL_PenDeviceType
      run:
          return: io\input\sdl\GetPenDeviceType(instance_id)
  ```

  При вызове `run` получим значение типа `SDL_PenDeviceType`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Многие платформы не предоставляют эту информацию, поэтому приложение всегда должно быть готово к получению результата SDL_PEN_DEVICE_TYPE_UNKNOWN.

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_pen.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_pen.c&lang=ru#line-231)

  Источник: [SDL_pen.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pen.h#L175) · [SDL_pen.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pen.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f884441ba237fe30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPenDeviceType](https://wiki.libsdl.org/SDL3/SDL_GetPenDeviceType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchDeviceName`](../../docs/core_catalog/bindings/io.lm2#L1208)

  Получите имя сенсорного устройства, сообщенное драйвером.

  **Результат:** коснитесь имени устройства или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetTouchDeviceName`](../../docs/core_catalog/bindings/io.lm2#L1208):**

  ```lm2
  io\input\sdl\GetTouchDeviceName(input_touchID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_touch.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_touch.c&lang=ru#line-148)

  Источник: [SDL_touch.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L142) · [SDL_touch.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1a71271f71b8bf9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сенсорный экран](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BD%D1%81%D0%BE%D1%80%D0%BD%D1%8B%D0%B9_%D1%8D%D0%BA%D1%80%D0%B0%D0%BD) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTouchDeviceName](https://wiki.libsdl.org/SDL3/SDL_GetTouchDeviceName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1197)

  Получить type данного сенсорного устройства.

  **Результат:** type сенсорного устройства.

  **Форма вызова [`SDL_GetTouchDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1197):**

  ```lm2
  io\input\sdl\GetTouchDeviceType(input_touchID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_touch.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_touch.c&lang=ru#line-164)

  Источник: [SDL_touch.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L153) · [SDL_touch.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78c6b92fdee32699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сенсорный экран](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BD%D1%81%D0%BE%D1%80%D0%BD%D1%8B%D0%B9_%D1%8D%D0%BA%D1%80%D0%B0%D0%BD) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTouchDeviceType](https://wiki.libsdl.org/SDL3/SDL_GetTouchDeviceType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchDevices`](../../docs/core_catalog/bindings/io.lm2#L3565)

  Получите список зарегистрированных сенсорных устройств.

  **Результат:** Array ID touch device, завершающийся 0, либо NULL при ошибке; для подробностей вызовите SDL_GetError(). Когда array больше не нужен, освободите его с помощью SDL_free().

  **Форма вызова [`SDL_GetTouchDevices`](../../docs/core_catalog/bindings/io.lm2#L3565):**

  ```lm2
  io\input\sdl\GetTouchDevices(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На некоторых платформах SDL сначала видит сенсорное устройство, если оно действительно использовалось.
  Поэтому возвращаемый список может быть пустым, хотя устройства доступны.
  После использования всех устройств хотя бы один раз номер будет верным.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_touch.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_touch.c&lang=ru#line-86)

  Источник: [SDL_touch.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L125) · [SDL_touch.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_511c2baf8f868b93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сенсорный экран](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BD%D1%81%D0%BE%D1%80%D0%BD%D1%8B%D0%B9_%D1%8D%D0%BA%D1%80%D0%B0%D0%BD) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTouchDevices](https://wiki.libsdl.org/SDL3/SDL_GetTouchDevices) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchFingers`](../../docs/core_catalog/bindings/io.lm2#L1675)

  Получите список активных пальцев для данного сенсорного устройства.

  **Результат:** завершенный array pointer NULL SDL_Finger или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetTouchFingers`](../../docs/core_catalog/bindings/io.lm2#L1675):**

  ```lm2
  io\input\sdl\GetTouchFingers(input_touchID input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_touch.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_touch.c&lang=ru#line-204)

  Источник: [SDL_touch.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L163) · [SDL_touch.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_touch.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dea12a31209940d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сенсорный экран](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BD%D1%81%D0%BE%D1%80%D0%BD%D1%8B%D0%B9_%D1%8D%D0%BA%D1%80%D0%B0%D0%BD) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTouchFingers](https://wiki.libsdl.org/SDL3/SDL_GetTouchFingers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenHaptic`](../../docs/core_catalog/bindings/io.lm2#L652)

  Откройте тактильное устройство для использования.

  **Результат:** идентификатор устройства или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenHaptic`](../../docs/core_catalog/bindings/io.lm2#L652):**

  ```lm2
  io\input\sdl\OpenHaptic(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  index, переданный в качестве argument, относится к N-му тактильному устройству в этой системе.

  При открытии тактильного устройства его усиление будет установлено на максимум, а автоцентр отключен. Чтобы изменить эти значения, используйте SDL_SetHapticGain() и SDL_SetHapticAutocenter().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseHaptic
  са: SDL_GetHaptics
  са: SDL_OpenHapticFromJoystick
  са: SDL_OpenHapticFromMouse
  са: SDL_SetHapticAutocenter
  са: SDL_SetHapticGain

  </details>

  **Реализация C:** [SDL_haptic.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-190)

  Источник: [SDL_haptic.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L994) · [SDL_haptic.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1017)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24091b89c578805d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenHaptic](https://wiki.libsdl.org/SDL3/SDL_OpenHaptic) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`io\input\CloseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3193)

  Закройте тактильное устройство, ранее открытое с помощью SDL_OpenHaptic().

  **Форма вызова [`SDL_CloseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3193):**

  ```lm2
  io\input\sdl\CloseHaptic(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenHaptic

  </details>

  **Реализация C:** [SDL_haptic.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-419)

  Источник: [SDL_haptic.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1114) · [SDL_haptic.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_285392b2b96301fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseHaptic](https://wiki.libsdl.org/SDL3/SDL_CloseHaptic) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2187)

  Создайте новый тактильный эффект на указанном устройстве.

  **Результат:** ID — эффект в случае успеха или -1 — в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2187):**

  ```lm2
  io\input\sdl\CreateHapticEffect(input_haptic input_effect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroyHapticEffect
  са: SDL_RunHapticEffect
  са: SDL_UpdateHapticEffect

  </details>

  **Реализация C:** [SDL_haptic.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-525)

  Источник: [SDL_haptic.h:1201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1201) · [SDL_haptic.h:1216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1216)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a75d9d2771bfaf47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateHapticEffect](https://wiki.libsdl.org/SDL3/SDL_CreateHapticEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\DestroyHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2097)

  Уничтожьте тактильный эффект на устройстве.

  **Форма вызова [`SDL_DestroyHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2097):**

  ```lm2
  io\input\sdl\DestroyHapticEffect(input_haptic input_effect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это остановит эффект, если он запущен. Эффекты автоматически уничтожаются при закрытии устройства.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateHapticEffect

  </details>

  **Реализация C:** [SDL_haptic.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-653)

  Источник: [SDL_haptic.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1279) · [SDL_haptic.h:1292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67711fe8d7e2826f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyHapticEffect](https://wiki.libsdl.org/SDL3/SDL_DestroyHapticEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticEffectStatus`](../../docs/core_catalog/bindings/io.lm2#L2078)

  Получите статус текущего эффекта на указанном тактильном устройстве.

  **Результат:** true, если он играет, false, если он не воспроизводится или тактильный статус не поддерживается.

  **Форма вызова [`SDL_GetHapticEffectStatus`](../../docs/core_catalog/bindings/io.lm2#L2078):**

  ```lm2
  io\input\sdl\GetHapticEffectStatus(input_haptic input_effect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устройство должно поддерживать функцию SDL_HAPTIC_STATUS.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetHapticFeatures

  </details>

  **Реализация C:** [SDL_haptic.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-676)

  Источник: [SDL_haptic.h:1294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1294) · [SDL_haptic.h:1308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1308)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7d2ea2a93ab7a06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticEffectStatus](https://wiki.libsdl.org/SDL3/SDL_GetHapticEffectStatus) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticFeatures`](../../docs/core_catalog/bindings/io.lm2#L3099)

  Получите побитовую информацию о поддерживаемых функциях тактильного устройства.

  **Результат:** список поддерживаемых тактильных функций в поразрядном виде (OR) или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetHapticFeatures`](../../docs/core_catalog/bindings/io.lm2#L3099):**

  ```lm2
  io\input\sdl\GetHapticFeatures(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HapticEffectSupported
  са: SDL_GetMaxHapticEffects

  </details>

  **Реализация C:** [SDL_haptic.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-497)

  Источник: [SDL_haptic.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1159) · [SDL_haptic.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ab5db84d8b5c7da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticFeatures](https://wiki.libsdl.org/SDL3/SDL_GetHapticFeatures) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticFromID`](../../docs/core_catalog/bindings/io.lm2#L645)

  Получите SDL_Haptic, связанный с instance ID, если он был открыт.

  **Результат:** SDL_Haptic в случае успеха или NULL в случае неудачи или если он еще не был открыт; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetHapticFromID`](../../docs/core_catalog/bindings/io.lm2#L645):**

  ```lm2
  io\input\sdl\GetHapticFromID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_haptic.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-255)

  Источник: [SDL_haptic.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1020) · [SDL_haptic.h:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1029)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48c2248d54691fbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticFromID](https://wiki.libsdl.org/SDL3/SDL_GetHapticFromID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticID`](../../docs/core_catalog/bindings/io.lm2#L3087)

  Получите instance ID открытого тактильного устройства.

  **Результат:** instance ID указанного тактильного устройства в случае успеха или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetHapticID`](../../docs/core_catalog/bindings/io.lm2#L3087):**

  ```lm2
  io\input\sdl\GetHapticID(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_haptic.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-267)

  Источник: [SDL_haptic.h:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1031) · [SDL_haptic.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1040)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64c10fdf0df8a7d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticID](https://wiki.libsdl.org/SDL3/SDL_GetHapticID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticName`](../../docs/core_catalog/bindings/io.lm2#L3111)

  Получите имя тактильного устройства, зависящее от реализации.

  **Результат:** имя выбранного тактильного устройства. Если имя не найдено, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetHapticName`](../../docs/core_catalog/bindings/io.lm2#L3111):**

  ```lm2
  io\input\sdl\GetHapticName(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetHapticNameForID

  </details>

  **Реализация C:** [SDL_haptic.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-274)

  Источник: [SDL_haptic.h:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1042) · [SDL_haptic.h:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65b5745b1b38b5cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticName](https://wiki.libsdl.org/SDL3/SDL_GetHapticName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticNameForID`](../../docs/core_catalog/bindings/io.lm2#L633)

  Получите имя тактильного устройства, зависящее от реализации.

  **Результат:** имя выбранного тактильного устройства. Если имя не найдено, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetHapticNameForID`](../../docs/core_catalog/bindings/io.lm2#L633):**

  ```lm2
  io\input\sdl\GetHapticNameForID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно вызвать до открытия любых тактильных устройств.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetHapticName
  са: SDL_OpenHaptic

  </details>

  **Реализация C:** [SDL_haptic.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-179)

  Источник: [SDL_haptic.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L977) · [SDL_haptic.h:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L992)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_694784dcc4a04800).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticNameForID](https://wiki.libsdl.org/SDL3/SDL_GetHapticNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHaptics`](../../docs/core_catalog/bindings/io.lm2#L3509)

  Получите список подключенных в данный момент тактильных устройств.

  **Результат:** array ID instance haptic devices, завершающийся 0, либо NULL при ошибке; дополнительные сведения можно получить вызовом SDL_GetError(). Когда array больше не нужен, его следует освободить через SDL_free().

  **Форма вызова [`SDL_GetHaptics`](../../docs/core_catalog/bindings/io.lm2#L3509):**

  ```lm2
  io\input\sdl\GetHaptics(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenHaptic

  </details>

  **Реализация C:** [SDL_haptic.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-150)

  Источник: [SDL_haptic.h:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L962) · [SDL_haptic.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L975)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9931ee5c750dd881).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHaptics](https://wiki.libsdl.org/SDL3/SDL_GetHaptics) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMaxHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3123)

  Получите количество эффектов, которые может сохранить тактильное устройство.

  **Результат:** количество эффектов, которые тактильное устройство может сохранить, или отрицательный error code в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetMaxHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3123):**

  ```lm2
  io\input\sdl\GetMaxHapticEffects(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На некоторых платформах это поддерживается не полностью и поэтому является приблизительным. Всегда проверяйте, действительно ли созданный вами эффект был создан, и не полагайтесь исключительно на SDL_GetMaxHapticEffects().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetMaxHapticEffectsPlaying
  са: SDL_GetHapticFeatures

  </details>

  **Реализация C:** [SDL_haptic.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-483)

  Источник: [SDL_haptic.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1125) · [SDL_haptic.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0555cbb375441985).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMaxHapticEffects](https://wiki.libsdl.org/SDL3/SDL_GetMaxHapticEffects) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/io.lm2#L3131)

  Получите количество эффектов, которые тактильное устройство может воспроизводить одновременно.

  **Результат:** количество эффектов, которые тактильное устройство может воспроизводить одновременно, или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/io.lm2#L3131):**

  ```lm2
  io\input\sdl\GetMaxHapticEffectsPlaying(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это поддерживается не на всех платформах, но всегда возвращает значение.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetMaxHapticEffects
  са: SDL_GetHapticFeatures

  </details>

  **Реализация C:** [SDL_haptic.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-490)

  Источник: [SDL_haptic.h:1143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1143) · [SDL_haptic.h:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1157)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6cb1713200dacae8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMaxHapticEffectsPlaying](https://wiki.libsdl.org/SDL3/SDL_GetMaxHapticEffectsPlaying) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumHapticAxes`](../../docs/core_catalog/bindings/io.lm2#L3138)

  Получите количество тактильных осей, которые имеет устройство.

  **Результат:** количество осей в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetNumHapticAxes`](../../docs/core_catalog/bindings/io.lm2#L3138):**

  ```lm2
  io\input\sdl\GetNumHapticAxes(input_haptic)
  ```

  <a id="worked-capi_593e02531011d9ea"></a>
  **Пример на LMX · `SDL_GetNumHapticAxes`**

  Для эффекта с направлением на плоскости нужны хотя бы две оси. Проверим открытое устройство обратной связи.

  ```lm2
  int: axes io\input\sdl\GetNumHapticAxes(device)
  int: enoughAxes axes >= 2
  int: failed axes < 0
  ```

  Значения 0 и 1 означают, что осей мало. При −1 запрос завершился ошибкой и число осей неизвестно.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество тактильных осей может быть полезно при работе с эффектом SDL_HapticDirection.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_haptic.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-504)

  Источник: [SDL_haptic.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1173) · [SDL_haptic.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_593e02531011d9ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumHapticAxes](https://wiki.libsdl.org/SDL3/SDL_GetNumHapticAxes) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HapticEffectSupported`](../../docs/core_catalog/bindings/io.lm2#L2200)

  Проверьте, поддерживается ли эффект тактильным устройством.

  **Результат:** true, если эффект поддерживается, или false, если нет.

  **Форма вызова [`SDL_HapticEffectSupported`](../../docs/core_catalog/bindings/io.lm2#L2200):**

  ```lm2
  io\input\sdl\HapticEffectSupported(input_haptic input_effect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateHapticEffect
  са: SDL_GetHapticFeatures

  </details>

  **Реализация C:** [SDL_haptic.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-511)

  Источник: [SDL_haptic.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1187) · [SDL_haptic.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f23f865b408f231).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HapticEffectSupported](https://wiki.libsdl.org/SDL3/SDL_HapticEffectSupported) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HapticRumbleSupported`](../../docs/core_catalog/bindings/io.lm2#L3149)

  Проверьте, поддерживается ли вибрация на тактильном устройстве.

  **Результат:** true, если эффект поддерживается, или false, если нет.

  **Форма вызова [`SDL_HapticRumbleSupported`](../../docs/core_catalog/bindings/io.lm2#L3149):**

  ```lm2
  io\input\sdl\HapticRumbleSupported(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_InitHapticRumble

  </details>

  **Реализация C:** [SDL_haptic.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-809)

  Источник: [SDL_haptic.h:1399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1399) · [SDL_haptic.h:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_137e73cd06c206eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HapticRumbleSupported](https://wiki.libsdl.org/SDL3/SDL_HapticRumbleSupported) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\InitHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3156)

  Инициализируйте тактильное устройство для простого воспроизведения грохота.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_InitHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3156):**

  ```lm2
  io\input\sdl\InitHapticRumble(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PlayHapticRumble
  са: SDL_StopHapticRumble
  са: SDL_HapticRumbleSupported

  </details>

  **Реализация C:** [SDL_haptic.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-817)

  Источник: [SDL_haptic.h:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1411) · [SDL_haptic.h:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1424)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_580111508b3dddfb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_InitHapticRumble](https://wiki.libsdl.org/SDL3/SDL_InitHapticRumble) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PauseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3163)

  Приостановите тактильное устройство.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_PauseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3163):**

  ```lm2
  io\input\sdl\PauseHaptic(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устройство должно поддерживать функцию `SDL_HAPTIC_PAUSE`. Вызовите SDL_ResumeHaptic(), чтобы возобновить воспроизведение.

  Не изменяйте эффекты и не добавляйте новые, пока устройство находится на паузе. Это может вызвать всевозможные странные ошибки.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ResumeHaptic

  </details>

  **Реализация C:** [SDL_haptic.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-762)

  Источник: [SDL_haptic.h:1351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1351) · [SDL_haptic.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1368)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ea5d0c1d0d6e730).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PauseHaptic](https://wiki.libsdl.org/SDL3/SDL_PauseHaptic) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PlayHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L2145)

  Запустите простой эффект грохота на тактильном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_PlayHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L2145):**

  ```lm2
  io\input\sdl\PlayHapticRumble(input_haptic input_strength input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_InitHapticRumble
  са: SDL_StopHapticRumble

  </details>

  **Реализация C:** [SDL_haptic.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-853)

  Источник: [SDL_haptic.h:1426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1426) · [SDL_haptic.h:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10761a15d4011f6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PlayHapticRumble](https://wiki.libsdl.org/SDL3/SDL_PlayHapticRumble) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ResumeHaptic`](../../docs/core_catalog/bindings/io.lm2#L3170)

  Возобновите работу тактильного устройства.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ResumeHaptic`](../../docs/core_catalog/bindings/io.lm2#L3170):**

  ```lm2
  io\input\sdl\ResumeHaptic(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызов для возобновления паузы после SDL_PauseHaptic().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PauseHaptic

  </details>

  **Реализация C:** [SDL_haptic.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-779)

  Источник: [SDL_haptic.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1370) · [SDL_haptic.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1383)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a751681b640e5578).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ResumeHaptic](https://wiki.libsdl.org/SDL3/SDL_ResumeHaptic) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RunHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2113)

  Запустите тактильный эффект на связанном с ним тактильном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RunHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2113):**

  ```lm2
  io\input\sdl\RunHapticEffect(input_haptic input_effect input_iterations)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтобы повторять эффект снова и снова, установите для `iterations` значение `SDL_HAPTIC_INFINITY`. (Повторяет огибающую - атаку и затухание.) Чтобы один instance эффекта длился неопределенно долго (чтобы эффект не исчезал), вместо этого установите для `length` эффекта в его structure/объединении значение `SDL_HAPTIC_INFINITY`.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetHapticEffectStatus
  са: SDL_StopHapticEffect
  са: SDL_StopHapticEffects

  </details>

  **Реализация C:** [SDL_haptic.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-609)

  Источник: [SDL_haptic.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1240) · [SDL_haptic.h:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1262)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8da82d7fdebffd84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RunHapticEffect](https://wiki.libsdl.org/SDL3/SDL_RunHapticEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetHapticAutocenter`](../../docs/core_catalog/bindings/io.lm2#L2159)

  Установите глобальный автоцентр устройства.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetHapticAutocenter`](../../docs/core_catalog/bindings/io.lm2#L2159):**

  ```lm2
  io\input\sdl\SetHapticAutocenter(input_haptic input_autocenter)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Автоцентр должен находиться между 0 и 100. Установка значения 0 отключит автоцентрирование.

  Устройство должно поддерживать функцию SDL_HAPTIC_AUTOCENTER.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetHapticFeatures

  </details>

  **Реализация C:** [SDL_haptic.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-741)

  Источник: [SDL_haptic.h:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1332) · [SDL_haptic.h:1349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b7bf5611f1e56ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetHapticAutocenter](https://wiki.libsdl.org/SDL3/SDL_SetHapticAutocenter) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetHapticGain`](../../docs/core_catalog/bindings/io.lm2#L2172)

  Установите глобальное усиление указанного тактильного устройства.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetHapticGain`](../../docs/core_catalog/bindings/io.lm2#L2172):**

  ```lm2
  io\input\sdl\SetHapticGain(input_haptic input_gain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устройство должно поддерживать функцию SDL_HAPTIC_GAIN.

  Пользователь может указать максимальный коэффициент усиления, установив переменную среды `SDL_HAPTIC_GAIN_MAX`, которая должна находиться в диапазоне от 0 до 100. Все вызовы SDL_SetHapticGain() будут масштабироваться линейно, используя `SDL_HAPTIC_GAIN_MAX` как максимум.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetHapticFeatures

  </details>

  **Реализация C:** [SDL_haptic.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-699)

  Источник: [SDL_haptic.h:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1310) · [SDL_haptic.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c68448b042a02dca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetHapticGain](https://wiki.libsdl.org/SDL3/SDL_SetHapticGain) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2086)

  Остановите тактильный эффект на связанном с ним тактильном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StopHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2086):**

  ```lm2
  io\input\sdl\StopHapticEffect(input_haptic input_effect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RunHapticEffect
  са: SDL_StopHapticEffects

  </details>

  **Реализация C:** [SDL_haptic.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-631)

  Источник: [SDL_haptic.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1264) · [SDL_haptic.h:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea0dbd71c3b9a824).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StopHapticEffect](https://wiki.libsdl.org/SDL3/SDL_StopHapticEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3177)

  Остановите все воспроизводимые в данный момент эффекты на тактильном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StopHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3177):**

  ```lm2
  io\input\sdl\StopHapticEffects(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RunHapticEffect
  са: SDL_StopHapticEffect

  </details>

  **Реализация C:** [SDL_haptic.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-796)

  Источник: [SDL_haptic.h:1385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1385) · [SDL_haptic.h:1397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1397)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2897dcbc1a784f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StopHapticEffects](https://wiki.libsdl.org/SDL3/SDL_StopHapticEffects) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3184)

  Остановите простой грохот на тактильном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StopHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3184):**

  ```lm2
  io\input\sdl\StopHapticRumble(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PlayHapticRumble

  </details>

  **Реализация C:** [SDL_haptic.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-890)

  Источник: [SDL_haptic.h:1442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1442) · [SDL_haptic.h:1453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca6b3636c66a6d00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StopHapticRumble](https://wiki.libsdl.org/SDL3/SDL_StopHapticRumble) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UpdateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2129)

  Обновите свойства эффекта.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_UpdateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2129):**

  ```lm2
  io\input\sdl\UpdateHapticEffect(input_haptic input_effect input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Может использоваться динамически, хотя поведение при динамическом изменении направления может быть странным. В частности, эффект может повторно загрузиться и начать воспроизведение с самого начала. Вы также не можете изменить type при запуске SDL_UpdateHapticEffect().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateHapticEffect
  са: SDL_RunHapticEffect

  </details>

  **Реализация C:** [SDL_haptic.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-576)

  Источник: [SDL_haptic.h:1218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1218) · [SDL_haptic.h:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_haptic.h#L1238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5648ddc92eeccdf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateHapticEffect](https://wiki.libsdl.org/SDL3/SDL_UpdateHapticEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`io\input\AddEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1526)

  Добавьте callback, который будет запускаться при добавлении события в queue событий.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_AddEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1526):**

  ```lm2
  io\input\sdl\AddEventWatch(input_filter input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `filter` будет вызываться при возникновении события, а его return value игнорируется.

  **предупреждение**: будьте очень осторожны с тем, что вы делаете в function фильтра событий, поскольку она может выполняться в другом thread!

  Если событие выхода генерируется сигналом (например, SIGINT), оно обойдет внутреннюю queue и будет немедленно доставлено в callback наблюдения и попадет в следующий опрос событий.

  Примечание: callback вызывается для событий, опубликованных пользователем через
  SDL_PushEvent(), но не для отключенных событий, а также для событий с помощью callback фильтра, установленного с помощью SDL_SetEventFilter(), а также для событий, опубликованных пользователем через SDL_PeepEvents().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RemoveEventWatch
  са: SDL_SetEventFilter

  </details>

  **Реализация C:** [SDL_events.c:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1868)

  Источник: [SDL_events.h:1484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1484) · [SDL_events.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1514)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ae8a6736044ea35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddEventWatch](https://wiki.libsdl.org/SDL3/SDL_AddEventWatch) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\EventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1294)

  Запросить состояние обработки событий по type.

  **Результат:** true, если событие обрабатывается, в противном случае — false.

  **Форма вызова [`SDL_EventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1294):**

  ```lm2
  io\input\sdl\EventEnabled(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetEventEnabled

  </details>

  **Реализация C:** [SDL_events.c:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1953)

  Источник: [SDL_events.h:1567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1567) · [SDL_events.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_babbe865a77727f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EventEnabled](https://wiki.libsdl.org/SDL3/SDL_EventEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\FilterEvents`](../../docs/core_catalog/bindings/io.lm2#L1538)

  Запустите определенную function фильтра в текущей queue событий, удалив все события, для которых фильтр возвращает false.

  **Форма вызова [`SDL_FilterEvents`](../../docs/core_catalog/bindings/io.lm2#L1538):**

  ```lm2
  io\input\sdl\FilterEvents(input_filter input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. SDL_SetEventFilter() для получения дополнительной информации. В отличие от SDL_SetEventFilter(), эта function не меняет фильтр навсегда, она использует предоставленный фильтр только до тех пор, пока эта function не вернет свой результат.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetEventFilter
  са: SDL_SetEventFilter

  </details>

  **Реализация C:** [SDL_events.c:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1878)

  Источник: [SDL_events.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1533) · [SDL_events.h:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1551)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54c37e9e35951ec0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FilterEvents](https://wiki.libsdl.org/SDL3/SDL_FilterEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\FlushEvent`](../../docs/core_catalog/bindings/io.lm2#L1310)

  Удалить события определенного type из queue событий.

  **Форма вызова [`SDL_FlushEvent`](../../docs/core_catalog/bindings/io.lm2#L1310):**

  ```lm2
  io\input\sdl\FlushEvent(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это безоговорочно удалит из queue все события, соответствующие `type`. Если вам нужно удалить диапазон type событий, используйте вместо этого SDL_FlushEvents().

  Также нормально просто игнорировать события, которые вас не интересуют в event loop, не вызывая эту function.

  Эта function влияет только на события, находящиеся в queue в настоящий момент. Если вы хотите убедиться, что все ожидающие события OS сброшены, вы можете вызвать SDL_PumpEvents() в main thread непосредственно перед вызовом сброса.

  Если у вас есть пользовательские события с пользовательскими данными, которые необходимо освободить, вам следует использовать SDL_PeepEvents() для удаления и очистки этих событий перед вызовом этой function.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_FlushEvents

  </details>

  **Реализация C:** [SDL_events.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1250)

  Источник: [SDL_events.h:1206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1206) · [SDL_events.h:1232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ea0394de74c562e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FlushEvent](https://wiki.libsdl.org/SDL3/SDL_FlushEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\FlushEvents`](../../docs/core_catalog/bindings/io.lm2#L1283)

  Удаление событий различных type из queue событий.

  **Форма вызова [`SDL_FlushEvents`](../../docs/core_catalog/bindings/io.lm2#L1283):**

  ```lm2
  io\input\sdl\FlushEvents(input_minType input_maxType)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это безоговорочно удалит из queue любые события, находящиеся в диапазоне от `minType` до `maxType` включительно. Если вам нужно удалить один type события, используйте вместо него SDL_FlushEvent().

  Также нормально просто игнорировать события, которые вас не интересуют в event loop, не вызывая эту function.

  Эта function влияет только на события, находящиеся в queue в данный момент. Если вы хотите убедиться, что все ожидающие события OS сброшены, вы можете вызвать SDL_PumpEvents() в main thread непосредственно перед вызовом сброса.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_FlushEvent

  </details>

  **Реализация C:** [SDL_events.c:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1255)

  Источник: [SDL_events.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1234) · [SDL_events.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf51a0522001531f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FlushEvents](https://wiki.libsdl.org/SDL3/SDL_FlushEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasEvent`](../../docs/core_catalog/bindings/io.lm2#L1301)

  Проверьте наличие определенного type событий в queue событий.

  **Результат:** true, если события, соответствующие `type`, присутствуют, или false, если события, соответствующие `type`, отсутствуют.

  **Форма вызова [`SDL_HasEvent`](../../docs/core_catalog/bindings/io.lm2#L1301):**

  ```lm2
  io\input\sdl\HasEvent(input_type)
  ```

  <a id="worked-capi_065ff86cf84b71c3"></a>
  **Пример на LMX · `SDL_HasEvent`**

  Сохраним ответ `HasEvent` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag io\input\sdl\HasEvent(givenType)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вам нужно проверить диапазон type событий, используйте вместо этого SDL_HasEvents().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasEvents

  </details>

  **Реализация C:** [SDL_events.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1224)

  Источник: [SDL_events.h:1167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1167) · [SDL_events.h:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_065ff86cf84b71c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasEvent](https://wiki.libsdl.org/SDL3/SDL_HasEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasEvents`](../../docs/core_catalog/bindings/io.lm2#L1272)

  Проверьте наличие определенных type событий в queue событий.

  **Результат:** true, если присутствуют события type >= `minType` и <= `maxType`, или false, если нет.

  **Форма вызова [`SDL_HasEvents`](../../docs/core_catalog/bindings/io.lm2#L1272):**

  ```lm2
  io\input\sdl\HasEvents(input_minType input_maxType)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вам нужно проверить один type события, используйте вместо него SDL_HasEvent().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasEvents

  </details>

  **Реализация C:** [SDL_events.c:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1229)

  Источник: [SDL_events.h:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1186) · [SDL_events.h:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1204)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d1fe25aee6f86df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasEvents](https://wiki.libsdl.org/SDL3/SDL_HasEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PeepEvents`](../../docs/core_catalog/bindings/io.lm2#L1755)

  Проверьте queue событий на наличие сообщений и при необходимости верните их.

  **Результат:** количество фактически сохраненных событий или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_PeepEvents`](../../docs/core_catalog/bindings/io.lm2#L1755):**

  ```lm2
  io\input\sdl\PeepEvents(input_events input_numevents input_action input_minType input_maxType)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `action` может быть любым из следующих:

  - `SDL_ADDEVENT`: события до `numevents` будут добавлены в конец queue событий.
  - События `SDL_PEEKEVENT`: `numevents`  в начале queue событий в пределах указанного минимального и максимального type будут возвращены вызывающей стороне, а _not_ будет удален из queue. Если вы передадите NULL вместо `events`, то `numevents` игнорируется и будет возвращено общее количество совпадающих событий.
  - `SDL_GETEVENT`: события до `numevents` в начале queue событий в пределах указанного минимального и максимального type будут возвращены вызывающей стороне и удалены из queue.

  Возможно, вам придется вызвать SDL_PumpEvents() перед вызовом этой function.
  В противном случае события могут быть не готовы к фильтрации при вызове SDL_PeepEvents().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PollEvent
  са: SDL_PumpEvents
  са: SDL_PushEvent

  </details>

  **Реализация C:** [SDL_events.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1218)

  Источник: [SDL_events.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1122) · [SDL_events.h:1164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e16c1015b65b7daa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PeepEvents](https://wiki.libsdl.org/SDL3/SDL_PeepEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PollEvent`](../../docs/core_catalog/bindings/io.lm2#L2872)

  Опрос на предстоящие события.

  **Результат:** true, если произошло событие, или false, если таковых нет.

  **Форма вызова [`SDL_PollEvent`](../../docs/core_catalog/bindings/io.lm2#L2872):**

  ```lm2
  io\input\sdl\PollEvent(input_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `event` не NULL, следующее событие удаляется из queue и сохраняется в structure SDL_Event, на которую указывает `event`.

  Если `event` — это NULL, он просто возвращает true, если в queue есть событие, но не удаляет его из queue.

  Поскольку эта function может неявно вызывать SDL_PumpEvents(), вы можете вызывать эту function только в thread, который инициализировал видеоподсистему.

  SDL_PollEvent() — это предпочтительный способ получения системных событий, поскольку его можно выполнить из основного цикла и он не приостанавливает основной цикл во время ожидания отправки события.

  Обычной практикой является полная обработка queue событий один раз в каждом frame, обычно в качестве первого шага перед обновлением состояния игры:

  ```c
  while (game_is_still_running) {
  SDL_Event event;
  while (SDL_PollEvent(&event)) {  // poll until all events are handled!
  // decide what to do with this event.
  }

  // update game state, draw the current frame
  }
  ```

  Обратите внимание, что Windows (и, возможно, другие платформы) имеет особенность обработки событий при перетаскивании/изменении размера окна, что может привести к блокировке этой function на значительное время. Технические пояснения и решения обсуждаются на вики:

  https://wiki.libsdl.org/SDL3/AppFreezeDuringDrag

  Общественные function

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PushEvent
  са: SDL_WaitEvent
  са: SDL_WaitEventTimeout

  </details>

  **Реализация C:** [SDL_events.c:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1550)

  Источник: [SDL_events.c:1548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/events/SDL_events.c#L1548) · [SDL_events.h:1261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1261)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5292c08aae2ce79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PollEvent](https://wiki.libsdl.org/SDL3/SDL_PollEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PumpEvents`](../../docs/core_catalog/bindings/io.lm2#L2815)

  Прокачивайте event loop, собирая события с устройств ввода.

  **Форма вызова [`SDL_PumpEvents`](../../docs/core_catalog/bindings/io.lm2#L2815):**

  ```lm2
  io\input\sdl\PumpEvents()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function обновляет queue событий и состояние внутреннего устройства ввода.

  SDL_PumpEvents() собирает всю ожидающую входную информацию от устройств и помещает ее в queue событий. Без вызовов SDL_PumpEvents() никакие события никогда не были бы помещены в queue. Часто необходимость вызова SDL_PumpEvents() скрыта от пользователя, поскольку SDL_PollEvent() и SDL_WaitEvent() неявно вызывают SDL_PumpEvents(). Однако если вы не опрашиваете и не ожидаете событий (например, фильтруете их), вам необходимо вызвать SDL_PumpEvents(), чтобы принудительно обновить queue событий.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PollEvent
  са: SDL_WaitEvent

  </details>

  **Реализация C:** [SDL_events.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1543)

  Источник: [SDL_events.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1086) · [SDL_events.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1106)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_736c81f87746ff71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PumpEvents](https://wiki.libsdl.org/SDL3/SDL_PumpEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PushEvent`](../../docs/core_catalog/bindings/io.lm2#L2880)

  Добавьте событие в queue событий.

  **Результат:** true в случае успеха, false, если событие было отфильтровано или в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Распространенной причиной ошибки является переполнение queue событий.

  **Форма вызова [`SDL_PushEvent`](../../docs/core_catalog/bindings/io.lm2#L2880):**

  ```lm2
  io\input\sdl\PushEvent(input_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  queue событий фактически может использоваться как двусторонний канал связи.
  События могут не только считываться из queue, но и пользователь может помещать в нее свои собственные события. `event` — это pointer на structure событий, которую вы хотите поместить в queue. Событие копируется в queue, и вызывающая сторона может освободить указанную memory после возврата SDL_PushEvent().

  Примечание. Помещение событий ввода устройства в queue не изменяет состояние устройства в SDL.

  Примечание. События, помещенные в queue с помощью SDL_PushEvent(), проходят через фильтр событий, а события, добавленные с помощью SDL_PeepEvents(), — нет.

  Для отправки событий, специфичных для приложения, используйте SDL_RegisterEvents(), чтобы получить type события, который не конфликтует с другим кодом, которому также нужны собственные type событий.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PeepEvents
  са: SDL_PollEvent
  са: SDL_RegisterEvents

  </details>

  **Реализация C:** [SDL_events.c:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1806)

  Источник: [SDL_events.h:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1366) · [SDL_events.h:1398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ea876a78131ed96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PushEvent](https://wiki.libsdl.org/SDL3/SDL_PushEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RegisterEvents`](../../docs/core_catalog/bindings/io.lm2#L1490)

  Выделите набор пользовательских событий и верните начальный номер события для этого набора событий.

  **Результат:** номер начального события или 0, если число событий недопустимо или если осталось недостаточно пользовательских событий.

  **Форма вызова [`SDL_RegisterEvents`](../../docs/core_catalog/bindings/io.lm2#L1490):**

  ```lm2
  io\input\sdl\RegisterEvents(input_numevents)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PushEvent

  </details>

  **Реализация C:** [SDL_events.c:1966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1966)

  Источник: [SDL_events.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1581) · [SDL_events.h:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5dab8dfc6cadd020).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RegisterEvents](https://wiki.libsdl.org/SDL3/SDL_RegisterEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RemoveEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1545)

  Удалите callback наблюдения за событиями, добавленный с помощью SDL_AddEventWatch().

  **Форма вызова [`SDL_RemoveEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1545):**

  ```lm2
  io\input\sdl\RemoveEventWatch(input_filter input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function принимает те же входные данные, что и SDL_AddEventWatch(), для идентификации и удаления соответствующего callback.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddEventWatch

  </details>

  **Реализация C:** [SDL_events.c:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1873)

  Источник: [SDL_events.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1516) · [SDL_events.h:1531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ea16714a2a148ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RemoveEventWatch](https://wiki.libsdl.org/SDL3/SDL_RemoveEventWatch) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WaitEvent`](../../docs/core_catalog/bindings/io.lm2#L2888)

  Подождите бесконечно до следующего доступного события.

  **Результат:** true в случае успеха или false, если во время ожидания событий произошла ошибка; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitEvent`](../../docs/core_catalog/bindings/io.lm2#L2888):**

  ```lm2
  io\input\sdl\WaitEvent(input_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `event` не NULL, следующее событие удаляется из queue и сохраняется в structure SDL_Event, на которую указывает `event`.

  Поскольку эта function может неявно вызывать SDL_PumpEvents(), вы можете вызывать эту function только в thread, который инициализировал видеоподсистему.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PollEvent
  са: SDL_PushEvent
  са: SDL_WaitEventTimeout

  </details>

  **Реализация C:** [SDL_events.c:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1663)

  Источник: [SDL_events.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1312) · [SDL_events.h:1334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1334)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b53ce09f63b4cb45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WaitEvent](https://wiki.libsdl.org/SDL3/SDL_WaitEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WaitEventTimeout`](../../docs/core_catalog/bindings/io.lm2#L1733)

  Дождитесь указанного timeout (в миллисекундах) для следующего доступного события.

  **Результат:** true, если произошло событие, или false, если timeout истек, а событий нет.

  **Форма вызова [`SDL_WaitEventTimeout`](../../docs/core_catalog/bindings/io.lm2#L1733):**

  ```lm2
  io\input\sdl\WaitEventTimeout(input_event input_timeoutMS)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `event` не NULL, следующее событие удаляется из queue и сохраняется в structure SDL_Event, на которую указывает `event`.

  Поскольку эта function может неявно вызывать SDL_PumpEvents(), вы можете вызвать эту function только в thread, который инициализировал видеоподсистему.

  timeout не гарантируется, фактическое timeout может быть больше из-за системного планирования.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PollEvent
  са: SDL_PushEvent
  са: SDL_WaitEvent

  </details>

  **Реализация C:** [SDL_events.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1668)

  Источник: [SDL_events.h:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1336) · [SDL_events.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1364)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_063d8839948c4b71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WaitEventTimeout](https://wiki.libsdl.org/SDL3/SDL_WaitEventTimeout) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `event`, `buf`, `buflen` | Event — входное событие. GetEventDescription записывает его описание в buf ёмкостью buflen байтов; GetWindowFromEvent возвращает связанное окно. |
| `filter`, `userdata` | Выходные указатели для установленного фильтра событий и данных, передаваемых ему. |

- [`io\input\GetEventDescription`](../../docs/core_catalog/bindings/io.lm2#L2607)

  Создайте описание события на английском языке.

  **Результат:** количество byte, необходимых для полной string, не считая byte нулевого терминатора.

  **Форма вызова [`SDL_GetEventDescription`](../../docs/core_catalog/bindings/io.lm2#L2607):**

  ```lm2
  io\input\sdl\GetEventDescription(input_event input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это заполнит `buf` string с нулевым завершением, которая может выглядеть примерно так:

  ```
  SDL_EVENT_MOUSE_MOTION (timestamp=1140256324 windowid=2 which=0 state=0 x=492.99 y=139.09 xrel=52 yrel=6)
  ```

  Точный format string не гарантируется; он предназначен для целей регистрации, чтобы его мог читать человек, а не анализировать компьютер.

  Возвращаемое значение подчиняется тем же правилам, что и SDL_snprintf(): `buf` , оно всегда будет завершаться NULL (если только `buflen` не равно нулю) и будет усекаться, если `buflen` слишком мало. Код возврата — это количество byte, необходимое для полной string, не считая терминатора NULL, независимо от того, была ли string усечена или нет. Однако в отличие от SDL_snprintf() эта function никогда не возвращает -1.

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_events.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-447)

  Источник: [SDL_events.h:1613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1613) · [SDL_events.h:1643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1643)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81d73f4e47f0f154).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetEventDescription](https://wiki.libsdl.org/SDL3/SDL_GetEventDescription) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1719)

  Запросить текущий фильтр событий.

  **Результат:** true в случае успеха или false, если фильтр событий не установлен.

  **Форма вызова [`SDL_GetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1719):**

  ```lm2
  io\input\sdl\GetEventFilter(input_filter input_userdata)
  ```

  <a id="worked-capi_3c9c003237eaa239"></a>
  **Пример на LMX · `SDL_GetEventFilter`**

  Сохраним ответ `GetEventFilter` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag io\input\sdl\GetEventFilter(filter userdata)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно использовать для фильтров "chain", сохранив существующий фильтр перед заменой его function, которая вызовет этот сохраненный фильтр.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetEventFilter

  </details>

  **Реализация C:** [SDL_events.c:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1849)

  Источник: [SDL_events.h:1465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1465) · [SDL_events.h:1482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c9c003237eaa239).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetEventFilter](https://wiki.libsdl.org/SDL3/SDL_GetEventFilter) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetWindowFromEvent`](../../docs/core_catalog/bindings/io.lm2#L3450)

  Получить окно, связанное с событием.

  **Результат:** соответствующее окно об успехе или NULL, если его нет.

  **Форма вызова [`SDL_GetWindowFromEvent`](../../docs/core_catalog/bindings/io.lm2#L3450):**

  ```lm2
  io\input\sdl\GetWindowFromEvent(input_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PollEvent
  са: SDL_WaitEvent
  са: SDL_WaitEventTimeout

  </details>

  **Реализация C:** [SDL_categories.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_categories.c&lang=ru#line-192)

  Источник: [SDL_events.h:1597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1597) · [SDL_events.h:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1611)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e890c010913ace3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowFromEvent](https://wiki.libsdl.org/SDL3/SDL_GetWindowFromEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `type`, `enabled` | Type выбирает тип события SDL; enabled включает или выключает его поступление. |
| `filter`, `userdata` | Новый фильтр событий и данные для его вызовов; фильтр решает, пропускать ли событие в очередь. |

- [`io\input\SetEventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1687)

  Установите состояние обработки событий по type.

  **Форма вызова [`SDL_SetEventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1687):**

  ```lm2
  io\input\sdl\SetEventEnabled(input_type input_enabled)
  ```

  <a id="worked-capi_c7996478c1d2a781"></a>
  **Пример на LMX · `SDL_SetEventEnabled`**

  Вызовем `SetEventEnabled` только при изменении настроек.

  ```lm2
  if: settingsChanged
      io\input\sdl\SetEventEnabled(givenType enabled)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_EventEnabled

  </details>

  **Реализация C:** [SDL_events.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1893)

  Источник: [SDL_events.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1553) · [SDL_events.h:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1565)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7996478c1d2a781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetEventEnabled](https://wiki.libsdl.org/SDL3/SDL_SetEventEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1552)

  Настройте фильтр для обработки всех событий перед их добавлением во внутреннюю queue событий.

  **Форма вызова [`SDL_SetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1552):**

  ```lm2
  io\input\sdl\SetEventFilter(input_filter input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы просто хотите видеть события, не изменяя их и не предотвращая их постановку в queue, вместо этого вам следует использовать SDL_AddEventWatch().

  Если function фильтра при вызове возвращает true, событие будет добавлено во внутреннюю queue. Если он вернет false, событие будет удалено из queue, но внутреннее состояние все равно будет обновлено. Это позволяет выборочно фильтровать динамически поступающие события.

  **предупреждение**: будьте очень осторожны с тем, что вы делаете в function фильтра событий.
  поскольку он может работать в другом thread! Исключением является обработка SDL_EVENT_WINDOW_EXPOSED, которая гарантированно будет отправлена ​​из OS в main thread, и ожидается, что вы перерисуете свое окно в ответ на это событие.

  На платформах, которые его поддерживают, если событие выхода генерируется сигналом прерывания (например, нажатием Ctrl-C), оно будет доставлено приложению при следующем опросе событий.

  Примечание. Отключенные события никогда не попадают в function фильтра событий; см. SDL_SetEventEnabled().

  Примечание. События, помещенные в queue с помощью SDL_PushEvent(), проходят через фильтр событий, а события, помещенные в queue с помощью SDL_PeepEvents(), — нет.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddEventWatch
  са: SDL_SetEventEnabled
  са: SDL_GetEventFilter
  са: SDL_PeepEvents
  са: SDL_PushEvent

  </details>

  **Реализация C:** [SDL_events.c:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1824)

  Источник: [SDL_events.h:1421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1421) · [SDL_events.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_events.h#L1463)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a2221456648e6dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetEventFilter](https://wiki.libsdl.org/SDL3/SDL_SetEventFilter) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md)
