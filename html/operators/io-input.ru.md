# Устройства ввода

Устройства ввода — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io\input`.

События сообщают об изменениях ввода, а запрос состояния возвращает текущее положение, кнопку или ось. Выберите устройство, обработайте события и используйте его шкалы и идентификаторы; gamepad предоставляет стандартную раскладку поверх конкретного joystick.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L409) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`io\input\ClearComposition`](../../docs/core_catalog/bindings/io.lm2#L3342)

  Закройте окно композиции/IME, не отключая подсистему.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ClearComposition`](../../docs/core_catalog/bindings/io.lm2#L3342):**

  ```lm2
  io\input\sdl\ClearComposition(input_window)
  ```

  <a id="worked-capi_6dbbc8528d27c9c3"></a>
  **Пример на LMX · `SDL_ClearComposition`**

  Сохраним ответ `ClearComposition` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\ClearComposition(window)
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

  Источник: [SDL_keyboard.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-520) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335) · [SDL_keyboard.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-534) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6dbbc8528d27c9c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ClearComposition](https://wiki.libsdl.org/SDL3/SDL_ClearComposition) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

Name — текстовое имя клавиши для GetKeyFromName; key — SDL_Keycode для обратного преобразования GetKeyName.

- [`io\input\GetKeyFromName`](../../docs/core_catalog/bindings/io.lm2#L1383)

  Получите код ключа от удобочитаемого имени.

  **Результат:** код ключа или `SDLK_UNKNOWN`, если имя не распознано; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetKeyFromName`](../../docs/core_catalog/bindings/io.lm2#L1383):**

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

  Источник: [SDL_keyboard.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-342) · [Адаптер LMX: io.lm2:1376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1376) · [SDL_keyboard.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-357) · [Адаптер LMX: io.lm2:1376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1376)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb789bddde65498a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyFromName](https://wiki.libsdl.org/SDL3/SDL_GetKeyFromName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyName`](../../docs/core_catalog/bindings/io.lm2#L1215)

  Получите удобочитаемое имя для ключа.

  **Результат:** string имени ключа, закодированная UTF-8 Z.

  **Форма вызова [`SDL_GetKeyName`](../../docs/core_catalog/bindings/io.lm2#L1215):**

  ```lm2
  io\input\sdl\GetKeyName(input_key)
  ```

  <a id="worked-capi_4e0b7d6bcd10dce3"></a>
  **Пример на LMX · `SDL_GetKeyName`**

  Сохраним адрес, возвращённый `GetKeyName`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char io\input\sdl\GetKeyName(key)
  hasAddress :int (address != 0)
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

  Источник: [SDL_keyboard.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-322) · [Адаптер LMX: io.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1208) · [SDL_keyboard.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-340) · [Адаптер LMX: io.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1208)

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

- [`io\input\GetKeyFromScancode`](../../docs/core_catalog/bindings/io.lm2#L1609)

  Получите код клавиши, соответствующий данному скан-коду, в соответствии с текущей layout клавиатуры.

  **Результат:** SDL_Keycode, соответствующий данному SDL_Scancode.

  **Форма вызова [`SDL_GetKeyFromScancode`](../../docs/core_catalog/bindings/io.lm2#L1609):**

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

  Источник: [SDL_keyboard.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-216) · [Адаптер LMX: io.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1598) · [SDL_keyboard.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-238) · [Адаптер LMX: io.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ac0a8507096d5ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyFromScancode](https://wiki.libsdl.org/SDL3/SDL_GetKeyFromScancode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboardFocus`](../../docs/core_catalog/bindings/io.lm2#L2733)

  Запросите окно, которое в данный момент находится в фокусе клавиатуры.

  **Результат:** окно с фокусом клавиатуры.

  **Форма вызова [`SDL_GetKeyboardFocus`](../../docs/core_catalog/bindings/io.lm2#L2733):**

  ```lm2
  io\input\sdl\GetKeyboardFocus()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_keyboard.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=ru#line-327)

  Источник: [SDL_keyboard.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-117) · [Адаптер LMX: io.lm2:2726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2726) · [SDL_keyboard.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-126) · [Адаптер LMX: io.lm2:2726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2726)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_72b07aac0378632b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyboardFocus](https://wiki.libsdl.org/SDL3/SDL_GetKeyboardFocus) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboardNameForID`](../../docs/core_catalog/bindings/io.lm2#L1203)

  Получить имя клавиатуры.

  **Результат:** имя выбранной клавиатуры или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetKeyboardNameForID`](../../docs/core_catalog/bindings/io.lm2#L1203):**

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

  Источник: [SDL_keyboard.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-100) · [Адаптер LMX: io.lm2:1196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1196) · [SDL_keyboard.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-115) · [Адаптер LMX: io.lm2:1196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1196)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_360fe4cc7c93bdcc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyboardNameForID](https://wiki.libsdl.org/SDL3/SDL_GetKeyboardNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboardState`](../../docs/core_catalog/bindings/io.lm2#L3526)

  Получите снимок текущего состояния клавиатуры.

  **Результат:** pointer на array ключевых состояний.

  **Форма вызова [`SDL_GetKeyboardState`](../../docs/core_catalog/bindings/io.lm2#L3526):**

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

  Источник: [SDL_keyboard.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-128) · [Адаптер LMX: io.lm2:3519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3519) · [SDL_keyboard.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-166) · [Адаптер LMX: io.lm2:3519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3519)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8358dbf09a9888e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyboardState](https://wiki.libsdl.org/SDL3/SDL_GetKeyboardState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboards`](../../docs/core_catalog/bindings/io.lm2#L3479)

  Получите список подключенных в данный момент клавиатур.

  **Результат:** array ID instance клавиатур, завершающийся 0, либо NULL при ошибке; дополнительные сведения можно получить вызовом SDL_GetError(). Когда array больше не нужен, его следует освободить через SDL_free().

  **Форма вызова [`SDL_GetKeyboards`](../../docs/core_catalog/bindings/io.lm2#L3479):**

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

  Источник: [SDL_keyboard.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-77) · [Адаптер LMX: io.lm2:3471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3471) · [SDL_keyboard.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-98) · [Адаптер LMX: io.lm2:3471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df4ba46500c736ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetKeyboards](https://wiki.libsdl.org/SDL3/SDL_GetKeyboards) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetScancodeFromKey`](../../docs/core_catalog/bindings/io.lm2#L1578)

  Получите скан-код, соответствующий данному коду клавиши, в соответствии с текущей layout клавиатуры.

  **Результат:** SDL_Scancode, соответствующий данному SDL_Keycode.

  **Форма вызова [`SDL_GetScancodeFromKey`](../../docs/core_catalog/bindings/io.lm2#L1578):**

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

  Источник: [SDL_keyboard.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-240) · [Адаптер LMX: io.lm2:1568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1568) · [SDL_keyboard.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-259) · [Адаптер LMX: io.lm2:1568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1568)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6f244090084ffa0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetScancodeFromKey](https://wiki.libsdl.org/SDL3/SDL_GetScancodeFromKey) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetScancodeFromName`](../../docs/core_catalog/bindings/io.lm2#L1395)

  Получите сканкод от удобочитаемого имени.

  **Результат:** SDL_Scancode или `SDL_SCANCODE_UNKNOWN`, если имя не было распознано; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetScancodeFromName`](../../docs/core_catalog/bindings/io.lm2#L1395):**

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

  Источник: [SDL_keyboard.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-305) · [Адаптер LMX: io.lm2:1387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1387) · [SDL_keyboard.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-320) · [Адаптер LMX: io.lm2:1387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1387)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6431c9f46da24435).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetScancodeFromName](https://wiki.libsdl.org/SDL3/SDL_GetScancodeFromName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1263)

  Получите удобочитаемое имя для сканкода.

  **Результат:** pointer на имя сканкода. Если у скан-кода нет имени, эта function возвращает пустую string ("").

  **Форма вызова [`SDL_GetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1263):**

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

  Источник: [SDL_keyboard.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-279) · [Адаптер LMX: io.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1255) · [SDL_keyboard.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-303) · [Адаптер LMX: io.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1255)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9505d0cd4f11c22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetScancodeName](https://wiki.libsdl.org/SDL3/SDL_GetScancodeName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2517)

  Получите область, используемую для ввода текста в Юникоде.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2517):**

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

  Источник: [SDL_keyboard.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-559) · [Адаптер LMX: io.lm2:2506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2506) · [SDL_keyboard.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-578) · [Адаптер LMX: io.lm2:2506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2506)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_840d8d2c71697fc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTextInputArea](https://wiki.libsdl.org/SDL3/SDL_GetTextInputArea) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2647)

  Возвращает информацию о том, подключена ли в данный момент клавиатура.

  **Результат:** true, если клавиатура подключена, в противном случае — false.

  **Форма вызова [`SDL_HasKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2647):**

  ```lm2
  io\input\sdl\HasKeyboard()
  ```

  <a id="worked-capi_7f7a1620a0dc5748"></a>
  **Пример на LMX · `SDL_HasKeyboard`**

  Сохраним ответ `HasKeyboard` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\HasKeyboard()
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

  Источник: [SDL_keyboard.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-64) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_keyboard.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-75) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f7a1620a0dc5748).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasKeyboard](https://wiki.libsdl.org/SDL3/SDL_HasKeyboard) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/io.lm2#L2661)

  Проверьте, поддерживает ли платформа экранную клавиатуру.

  **Результат:** true, если платформа поддерживает экранную клавиатуру, или false, если нет.

  **Форма вызова [`SDL_HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/io.lm2#L2661):**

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

  Источник: [SDL_keyboard.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-580) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_keyboard.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-593) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7072fcd51df93aaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasScreenKeyboardSupport](https://wiki.libsdl.org/SDL3/SDL_HasScreenKeyboardSupport) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ResetKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2760)

  Очистите состояние клавиатуры.

  **Форма вызова [`SDL_ResetKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2760):**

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

  Источник: [SDL_keyboard.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-168) · [Адаптер LMX: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2743) · [SDL_keyboard.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-179) · [Адаптер LMX: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2743)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c77a6b81ccfa87d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ResetKeyboard](https://wiki.libsdl.org/SDL3/SDL_ResetKeyboard) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ScreenKeyboardShown`](../../docs/core_catalog/bindings/io.lm2#L3356)

  Проверьте, отображается ли экранная клавиатура для данного окна.

  **Результат:** true, если экранная клавиатура отображается, или false, если нет.

  **Форма вызова [`SDL_ScreenKeyboardShown`](../../docs/core_catalog/bindings/io.lm2#L3356):**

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

  Источник: [SDL_keyboard.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-595) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335) · [SDL_keyboard.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-607) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0ecf0161fe6a269).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная клавиатура](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BA%D0%BB%D0%B0%D0%B2%D0%B8%D0%B0%D1%82%D1%83%D1%80%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ScreenKeyboardShown](https://wiki.libsdl.org/SDL3/SDL_ScreenKeyboardShown) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1624)

  Установите удобочитаемое имя для сканкода.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1624):**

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

  Источник: [SDL_keyboard.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-261) · [Адаптер LMX: io.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1614) · [SDL_keyboard.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-277) · [Адаптер LMX: io.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a09aeab3a81af3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetScancodeName](https://wiki.libsdl.org/SDL3/SDL_SetScancodeName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2534)

  Установите область, используемую для ввода текста в Юникоде.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2534):**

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

  Источник: [SDL_keyboard.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-536) · [Адаптер LMX: io.lm2:2522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2522) · [SDL_keyboard.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-557) · [Адаптер LMX: io.lm2:2522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c8d853dc1163a97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTextInputArea](https://wiki.libsdl.org/SDL3/SDL_SetTextInputArea) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StartTextInput`](../../docs/core_catalog/bindings/io.lm2#L3363)

  Начните принимать события ввода текста в формате Unicode в окне.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StartTextInput`](../../docs/core_catalog/bindings/io.lm2#L3363):**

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

  Источник: [SDL_keyboard.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-359) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335) · [SDL_keyboard.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-385) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5bf5495e7317546e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StartTextInput](https://wiki.libsdl.org/SDL3/SDL_StartTextInput) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StartTextInputWithProperties`](../../docs/core_catalog/bindings/io.lm2#L2474)

  Начните принимать события ввода текста в Юникоде в окне со свойствами, описывающими ввод.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StartTextInputWithProperties`](../../docs/core_catalog/bindings/io.lm2#L2474):**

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

  Источник: [SDL_keyboard.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-430) · [Адаптер LMX: io.lm2:2465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2465) · [SDL_keyboard.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-480) · [Адаптер LMX: io.lm2:2465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2465)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_918091dbb44f9e57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StartTextInputWithProperties](https://wiki.libsdl.org/SDL3/SDL_StartTextInputWithProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopTextInput`](../../docs/core_catalog/bindings/io.lm2#L3370)

  Прекратите получать любые события ввода текста в окне.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StopTextInput`](../../docs/core_catalog/bindings/io.lm2#L3370):**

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

  Источник: [SDL_keyboard.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-502) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335) · [SDL_keyboard.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-518) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff9db53d69aa1e94).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StopTextInput](https://wiki.libsdl.org/SDL3/SDL_StopTextInput) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\TextInputActive`](../../docs/core_catalog/bindings/io.lm2#L3377)

  Проверьте, включены ли события ввода текста в Юникоде для окна.

  **Результат:** true, если события ввода текста включены, иначе false.

  **Форма вызова [`SDL_TextInputActive`](../../docs/core_catalog/bindings/io.lm2#L3377):**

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

  Источник: [SDL_keyboard.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-488) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335) · [SDL_keyboard.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-500) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd121a7dbc5c20a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_TextInputActive](https://wiki.libsdl.org/SDL3/SDL_TextInputActive) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Без аргументов. Возвращает текущую маску модификаторов клавиатуры SDL_Keymod.

- [`io\input\GetModState`](../../docs/core_catalog/bindings/io.lm2#L2609)

  Получите текущее состояние модификатора клавиши для клавиатуры.

  **Результат:** комбинация клавиш-модификаторов клавиатуры OR.

  **Форма вызова [`SDL_GetModState`](../../docs/core_catalog/bindings/io.lm2#L2609):**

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

  Источник: [SDL_keyboard.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-181) · [Адаптер LMX: io.lm2:2602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2602) · [SDL_keyboard.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-193) · [Адаптер LMX: io.lm2:2602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2602)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4dd0821b877ea31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetModState](https://wiki.libsdl.org/SDL3/SDL_GetModState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Modstate — новая маска модификаторов SDL_Keymod, сохраняемая как текущее состояние.

- [`io\input\SetModState`](../../docs/core_catalog/bindings/io.lm2#L1225)

  Установите текущее состояние модификатора клавиши для клавиатуры.

  **Форма вызова [`SDL_SetModState`](../../docs/core_catalog/bindings/io.lm2#L1225):**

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

  Источник: [SDL_keyboard.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-195) · [Адаптер LMX: io.lm2:1220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1220) · [SDL_keyboard.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=ru#line-214) · [Адаптер LMX: io.lm2:1220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1220)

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

- [`io\input\CaptureMouse`](../../docs/core_catalog/bindings/io.lm2#L2583)

  Захват мыши и отслеживание ввода за пределами окна SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CaptureMouse`](../../docs/core_catalog/bindings/io.lm2#L2583):**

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

  Источник: [SDL_mouse.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-492) · [Адаптер LMX: io.lm2:2576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2576) · [SDL_mouse.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-538) · [Адаптер LMX: io.lm2:2576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2576)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5b64df7b2c0c91f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CaptureMouse](https://wiki.libsdl.org/SDL3/SDL_CaptureMouse) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CursorVisible`](../../docs/core_catalog/bindings/io.lm2#L2619)

  Возвращает, отображается ли курсор в данный момент.

  **Результат:** `true`, если курсор отображается, или `false`, если курсор скрыт.

  **Форма вызова [`SDL_CursorVisible`](../../docs/core_catalog/bindings/io.lm2#L2619):**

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

  Источник: [SDL_mouse.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-792) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_mouse.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-805) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97116dbd30d7627b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CursorVisible](https://wiki.libsdl.org/SDL3/SDL_CursorVisible) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasMouse`](../../docs/core_catalog/bindings/io.lm2#L2654)

  Возвращает информацию о том, подключена ли в данный момент мышь.

  **Результат:** true, если мышь подключена, в противном случае — false.

  **Форма вызова [`SDL_HasMouse`](../../docs/core_catalog/bindings/io.lm2#L2654):**

  ```lm2
  io\input\sdl\HasMouse()
  ```

  <a id="worked-capi_5bff44e04e67d691"></a>
  **Пример на LMX · `SDL_HasMouse`**

  Сохраним ответ `HasMouse` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\HasMouse()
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

  Источник: [SDL_mouse.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-215) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_mouse.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-226) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5bff44e04e67d691).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasMouse](https://wiki.libsdl.org/SDL3/SDL_HasMouse) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HideCursor`](../../docs/core_catalog/bindings/io.lm2#L2668)

  Скрыть курсор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_HideCursor`](../../docs/core_catalog/bindings/io.lm2#L2668):**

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

  Источник: [SDL_mouse.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-777) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_mouse.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-790) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51f0ab7c36d43939).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HideCursor](https://wiki.libsdl.org/SDL3/SDL_HideCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ShowCursor`](../../docs/core_catalog/bindings/io.lm2#L2696)

  Покажите курсор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowCursor`](../../docs/core_catalog/bindings/io.lm2#L2696):**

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

  Источник: [SDL_mouse.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-762) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_mouse.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-775) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6fe18f9ca4658dcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowCursor](https://wiki.libsdl.org/SDL3/SDL_ShowCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WarpMouseGlobal`](../../docs/core_catalog/bindings/io.lm2#L1444)

  Переместите указатель мыши в заданную позицию в глобальном пространстве экрана.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_WarpMouseGlobal`](../../docs/core_catalog/bindings/io.lm2#L1444):**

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

  Источник: [SDL_mouse.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-408) · [Адаптер LMX: io.lm2:1436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1436) · [SDL_mouse.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-430) · [Адаптер LMX: io.lm2:1436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1436)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8ed05408431e634).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WarpMouseGlobal](https://wiki.libsdl.org/SDL3/SDL_WarpMouseGlobal) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WarpMouseInWindow`](../../docs/core_catalog/bindings/io.lm2#L2487)

  Переместите курсор мыши в заданную позицию в окне.

  **Форма вызова [`SDL_WarpMouseInWindow`](../../docs/core_catalog/bindings/io.lm2#L2487):**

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

  Источник: [SDL_mouse.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-384) · [Адаптер LMX: io.lm2:2479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2479) · [SDL_mouse.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-405) · [Адаптер LMX: io.lm2:2479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2479)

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

- [`io\input\CreateAnimatedCursor`](../../docs/core_catalog/bindings/io.lm2#L1667)

  Создайте анимированный цветной курсор.

  **Результат:** новый курсор в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateAnimatedCursor`](../../docs/core_catalog/bindings/io.lm2#L1667):**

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

  Источник: [SDL_mouse.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-626) · [Адаптер LMX: io.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1656) · [SDL_mouse.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-672) · [Адаптер LMX: io.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1656)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbc68503925a1364).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateAnimatedCursor](https://wiki.libsdl.org/SDL3/SDL_CreateAnimatedCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateColorCursor`](../../docs/core_catalog/bindings/io.lm2#L2460)

  Создайте цветной курсор.

  **Результат:** новый курсор в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateColorCursor`](../../docs/core_catalog/bindings/io.lm2#L2460):**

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

  Источник: [SDL_mouse.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-590) · [Адаптер LMX: io.lm2:2450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2450) · [SDL_mouse.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-622) · [Адаптер LMX: io.lm2:2450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2450)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6af18f3e93d96b93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateColorCursor](https://wiki.libsdl.org/SDL3/SDL_CreateColorCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateCursor`](../../docs/core_catalog/bindings/io.lm2#L2571)

  Создайте курсор, используя указанные растровые данные и mask (в format MSB).

  **Результат:** новый курсор с указанными parameter в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateCursor`](../../docs/core_catalog/bindings/io.lm2#L2571):**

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

  Источник: [SDL_mouse.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-540) · [Адаптер LMX: io.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2555) · [SDL_mouse.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-585) · [Адаптер LMX: io.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2555)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9745ec2ea8f15b9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateCursor](https://wiki.libsdl.org/SDL3/SDL_CreateCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateSystemCursor`](../../docs/core_catalog/bindings/io.lm2#L1275)

  Создайте системный курсор.

  **Результат:** курсор в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateSystemCursor`](../../docs/core_catalog/bindings/io.lm2#L1275):**

  ```lm2
  io\input\sdl\CreateSystemCursor(input_id)
  ```

  <a id="worked-capi_969d47d23db58ec1"></a>
  **Пример на LMX · `SDL_CreateSystemCursor`**

  Сохраним адрес, возвращённый `CreateSystemCursor`, и проверим его перед обращением к данным.

  ```lm2
  address :@io\input\sdl\SDL_Cursor io\input\sdl\CreateSystemCursor(id)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroyCursor

  </details>

  **Реализация C:** [SDL_mouse.c:1781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1781)

  Источник: [SDL_mouse.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-677) · [Адаптер LMX: io.lm2:1268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1268) · [SDL_mouse.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-690) · [Адаптер LMX: io.lm2:1268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1268)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_969d47d23db58ec1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateSystemCursor](https://wiki.libsdl.org/SDL3/SDL_CreateSystemCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Cursor — созданный SDL-курсор, память которого освобождается.

- [`io\input\DestroyCursor`](../../docs/core_catalog/bindings/io.lm2#L2799)

  Освободите ранее созданный курсор.

  **Форма вызова [`SDL_DestroyCursor`](../../docs/core_catalog/bindings/io.lm2#L2799):**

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

  Источник: [SDL_mouse.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-743) · [Адаптер LMX: io.lm2:2794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2794) · [SDL_mouse.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-760) · [Адаптер LMX: io.lm2:2794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2794)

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

- [`io\input\GetCursor`](../../docs/core_catalog/bindings/io.lm2#L2706)

  Получите активный курсор.

  **Результат:** активный курсор или NULL, если мыши нет.

  **Форма вызова [`SDL_GetCursor`](../../docs/core_catalog/bindings/io.lm2#L2706):**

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

  Источник: [SDL_mouse.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-712) · [Адаптер LMX: io.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2699) · [SDL_mouse.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-726) · [Адаптер LMX: io.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2699)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f524abb6fc123315).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCursor](https://wiki.libsdl.org/SDL3/SDL_GetCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetDefaultCursor`](../../docs/core_catalog/bindings/io.lm2#L2713)

  Получите курсор по умолчанию.

  **Результат:** курсор по умолчанию в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDefaultCursor`](../../docs/core_catalog/bindings/io.lm2#L2713):**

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

  Источник: [SDL_mouse.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-728) · [Адаптер LMX: io.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2699) · [SDL_mouse.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-741) · [Адаптер LMX: io.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2699)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_541dcd8c2b6b9899).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDefaultCursor](https://wiki.libsdl.org/SDL3/SDL_GetDefaultCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGlobalMouseState`](../../docs/core_catalog/bindings/io.lm2#L3416)

  Запросите у платформы состояние асинхронной кнопки мыши и положение курсора платформы относительно рабочего стола.

  **Результат:** bitmask состояния кнопки 32, которую можно побитово сравнить с макросом SDL_BUTTON_MASK(X).

  **Форма вызова [`SDL_GetGlobalMouseState`](../../docs/core_catalog/bindings/io.lm2#L3416):**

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

  Источник: [SDL_mouse.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-312) · [Адаптер LMX: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3406) · [SDL_mouse.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-347) · [Адаптер LMX: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3406)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3ba5e3dcfcea516).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGlobalMouseState](https://wiki.libsdl.org/SDL3/SDL_GetGlobalMouseState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMice`](../../docs/core_catalog/bindings/io.lm2#L3491)

  Получите список подключенных в данный момент мышей.

  **Результат:** array mouse instance IDs, завершающийся 0, либо NULL при ошибке; подробности даёт SDL_GetError(). Когда array больше не нужен, его следует освободить вызовом SDL_free().

  **Форма вызова [`SDL_GetMice`](../../docs/core_catalog/bindings/io.lm2#L3491):**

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

  Источник: [SDL_mouse.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-228) · [Адаптер LMX: io.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3483) · [SDL_mouse.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-249) · [Адаптер LMX: io.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3483)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9af0af1e71b0efb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMice](https://wiki.libsdl.org/SDL3/SDL_GetMice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMouseFocus`](../../docs/core_catalog/bindings/io.lm2#L2740)

  Получите окно, которое в данный момент находится в фокусе мыши.

  **Результат:** окно с фокусом мыши.

  **Форма вызова [`SDL_GetMouseFocus`](../../docs/core_catalog/bindings/io.lm2#L2740):**

  ```lm2
  io\input\sdl\GetMouseFocus()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_mouse.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-543)

  Источник: [SDL_mouse.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-268) · [Адаптер LMX: io.lm2:2726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2726) · [SDL_mouse.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-277) · [Адаптер LMX: io.lm2:2726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2726)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17e6fd41e3e61288).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMouseFocus](https://wiki.libsdl.org/SDL3/SDL_GetMouseFocus) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMouseState`](../../docs/core_catalog/bindings/io.lm2#L3426)

  Запросите cache SDL для синхронного состояния кнопки мыши и положения курсора SDL относительно окна.

  **Результат:** bitmask состояния кнопки 32, которую можно побитово сравнить с макросом SDL_BUTTON_MASK(X).

  **Форма вызова [`SDL_GetMouseState`](../../docs/core_catalog/bindings/io.lm2#L3426):**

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

  Источник: [SDL_mouse.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-279) · [Адаптер LMX: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3406) · [SDL_mouse.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-310) · [Адаптер LMX: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3406)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5860432ed39cff35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMouseState](https://wiki.libsdl.org/SDL3/SDL_GetMouseState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetRelativeMouseState`](../../docs/core_catalog/bindings/io.lm2#L3434)

  Запросите cache SDL на предмет синхронного состояния кнопки мыши и накопленной разницы мыши с момента последнего вызова.

  **Результат:** bitmask состояния кнопки 32, которую можно побитово сравнить с макросом SDL_BUTTON_MASK(X).

  **Форма вызова [`SDL_GetRelativeMouseState`](../../docs/core_catalog/bindings/io.lm2#L3434):**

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

  Источник: [SDL_mouse.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-349) · [Адаптер LMX: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3406) · [SDL_mouse.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-382) · [Адаптер LMX: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3406)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4287e808bf873bf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRelativeMouseState](https://wiki.libsdl.org/SDL3/SDL_GetRelativeMouseState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L3349)

  Запросить, включен ли относительный режим мыши для окна.

  **Результат:** true, если относительный режим включен для окна, или false в противном случае.

  **Форма вызова [`SDL_GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L3349):**

  ```lm2
  io\input\sdl\GetWindowRelativeMouseMode(input_window)
  ```

  <a id="worked-capi_ea8cb65139f5e9b1"></a>
  **Пример на LMX · `SDL_GetWindowRelativeMouseMode`**

  Сохраним ответ `GetWindowRelativeMouseMode` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\GetWindowRelativeMouseMode(window)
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

  Источник: [SDL_mouse.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-478) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335) · [SDL_mouse.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-490) · [Адаптер LMX: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea8cb65139f5e9b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowRelativeMouseMode](https://wiki.libsdl.org/SDL3/SDL_GetWindowRelativeMouseMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

Instance_id — SDL_MouseID мыши, имя которой запрашивается.

- [`io\input\GetMouseNameForID`](../../docs/core_catalog/bindings/io.lm2#L1237)

  Узнайте имя мышки.

  **Результат:** имя выбранной мыши или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetMouseNameForID`](../../docs/core_catalog/bindings/io.lm2#L1237):**

  ```lm2
  io\input\sdl\GetMouseNameForID(input_instance_id)
  ```

  <a id="worked-capi_3f79a00a7a5e2320"></a>
  **Пример на LMX · `SDL_GetMouseNameForID`**

  Сохраним адрес, возвращённый `GetMouseNameForID`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char io\input\sdl\GetMouseNameForID(instance_id)
  hasAddress :int (address != 0)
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

  Источник: [SDL_mouse.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-251) · [Адаптер LMX: io.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1230) · [SDL_mouse.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-266) · [Адаптер LMX: io.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f79a00a7a5e2320).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMouseNameForID](https://wiki.libsdl.org/SDL3/SDL_GetMouseNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Эффекты и индикация

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

Без аргументов. IsMouseHaptic проверяет поддержку тактильной обратной связи, OpenHapticFromMouse открывает устройство для управления эффектами мыши.

- [`io\input\IsMouseHaptic`](../../docs/core_catalog/bindings/io.lm2#L2675)

  Запросите, имеет ли текущая мышь тактильные возможности.

  **Результат:** true, если мышь тактильная, или false, если нет.

  **Форма вызова [`SDL_IsMouseHaptic`](../../docs/core_catalog/bindings/io.lm2#L2675):**

  ```lm2
  io\input\sdl\IsMouseHaptic()
  ```

  <a id="worked-capi_cdba7ce382addab6"></a>
  **Пример на LMX · `SDL_IsMouseHaptic`**

  Сохраним ответ `IsMouseHaptic` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\IsMouseHaptic()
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

  Источник: [SDL_haptic.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1056) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_haptic.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1065) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdba7ce382addab6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsMouseHaptic](https://wiki.libsdl.org/SDL3/SDL_IsMouseHaptic) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenHapticFromMouse`](../../docs/core_catalog/bindings/io.lm2#L2723)

  Попробуйте открыть тактильное устройство с помощью текущей мыши.

  **Результат:** идентификатор тактильного устройства или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenHapticFromMouse`](../../docs/core_catalog/bindings/io.lm2#L2723):**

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

  Источник: [SDL_haptic.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1067) · [Адаптер LMX: io.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2716) · [SDL_haptic.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1078) · [Адаптер LMX: io.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2716)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb0ae4a57a276b22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenHapticFromMouse](https://wiki.libsdl.org/SDL3/SDL_OpenHapticFromMouse) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `cursor` | Курсор, который SetCursor делает текущим. |
| `window`, `enabled` | Window выбирает окно; enabled включает или выключает относительный режим мыши. |
| `callback`, `userdata` | Callback преобразует относительное движение мыши и получает userdata; NULL возвращает стандартное преобразование. |

- [`io\input\SetCursor`](../../docs/core_catalog/bindings/io.lm2#L2790)

  Установите активный курсор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetCursor`](../../docs/core_catalog/bindings/io.lm2#L2790):**

  ```lm2
  io\input\sdl\SetCursor(input_cursor)
  ```

  <a id="worked-capi_b18f37ac420274a8"></a>
  **Пример на LMX · `SDL_SetCursor`**

  Сохраним ответ `SetCursor` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\SetCursor(cursor)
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

  Источник: [SDL_mouse.c:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=ru#line-1825) · [SDL_mouse.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-692) · [Адаптер LMX: io.lm2:2783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2783)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b18f37ac420274a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetCursor](https://wiki.libsdl.org/SDL3/SDL_SetCursor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetRelativeMouseTransform`](../../docs/core_catalog/bindings/io.lm2#L1593)

  Установите определяемую пользователем function для преобразования относительных входных данных мыши.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRelativeMouseTransform`](../../docs/core_catalog/bindings/io.lm2#L1593):**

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

  Источник: [SDL_mouse.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-432) · [Адаптер LMX: io.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1583) · [SDL_mouse.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-448) · [Адаптер LMX: io.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1583)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5958eb8d683252e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Компьютерная мышь](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%BC%D1%8B%D1%88%D1%8C) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRelativeMouseTransform](https://wiki.libsdl.org/SDL3/SDL_SetRelativeMouseTransform) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L2501)

  Установите относительный режим мыши для окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L2501):**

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

  Источник: [SDL_mouse.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-450) · [Адаптер LMX: io.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2492) · [SDL_mouse.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=ru#line-476) · [Адаптер LMX: io.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2492)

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

- [`io\input\AddGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1372)

  Добавьте поддержку геймпадов, о которых SDL не знает, или измените binding существующего геймпада.

  **Результат:** 1, если добавляется новое сопоставление, 0, если существующее сопоставление обновляется, -1 в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AddGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1372):**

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

  Источник: [SDL_gamepad.c:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2724) · [SDL_gamepad.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-306) · [Адаптер LMX: io.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1364)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83bde5aa130dcfb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddGamepadMapping](https://wiki.libsdl.org/SDL3/SDL_AddGamepadMapping) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/io.lm2#L1360)

  Загрузите набор сопоставлений геймпада из файла.

  **Результат:** количество добавленных сопоставлений или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/io.lm2#L1360):**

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

  Источник: [SDL_gamepad.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-389) · [Адаптер LMX: io.lm2:1353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1353) · [SDL_gamepad.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-421) · [Адаптер LMX: io.lm2:1353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1353)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a79610f93b8f855).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddGamepadMappingsFromFile](https://wiki.libsdl.org/SDL3/SDL_AddGamepadMappingsFromFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/io.lm2#L2168)

  Загрузите набор сопоставлений геймпада из SDL_IOStream.

  **Результат:** количество добавленных сопоставлений или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/io.lm2#L2168):**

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

  Источник: [SDL_gamepad.c:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2406) · [SDL_gamepad.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-349) · [Адаптер LMX: io.lm2:2159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56e7fb9e58c47b1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddGamepadMappingsFromIO](https://wiki.libsdl.org/SDL3/SDL_AddGamepadMappingsFromIO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadBindings`](../../docs/core_catalog/bindings/io.lm2#L2004)

  Получите binding слоя джойстика SDL для геймпада.

  **Результат:** завершенный array pointer на binding NULL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetGamepadBindings`](../../docs/core_catalog/bindings/io.lm2#L2004):**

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

  Источник: [SDL_gamepad.c:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4226) · [SDL_gamepad.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1125) · [Адаптер LMX: io.lm2:1994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1994)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b797b0b7f493e5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadBindings](https://wiki.libsdl.org/SDL3/SDL_GetGamepadBindings) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L3004)

  Получите текущее отображение геймпада.

  **Результат:** string, содержащая сопоставление геймпада, или NULL, если сопоставление недоступно; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L3004):**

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

  Источник: [SDL_gamepad.c:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2893) · [SDL_gamepad.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-470) · [Адаптер LMX: io.lm2:2996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1fe038ec07478b38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadMapping](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMapping) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/io.lm2#L891)

  Получите string сопоставления геймпада для данного GUID.

  **Результат:** string сопоставления или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/io.lm2#L891):**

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

  Источник: [SDL_gamepad.c:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2871) · [SDL_gamepad.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-453) · [Адаптер LMX: io.lm2:883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-883)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3b5e18172586a3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadMappingForGUID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMappingForGUID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMappingForID`](../../docs/core_catalog/bindings/io.lm2#L1191)

  Получите отображение геймпада.

  **Результат:** string сопоставления. Возвращает NULL, если сопоставление недоступно. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetGamepadMappingForID`](../../docs/core_catalog/bindings/io.lm2#L1191):**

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

  Источник: [SDL_gamepad.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-722) · [Адаптер LMX: io.lm2:1183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1183) · [SDL_gamepad.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-738) · [Адаптер LMX: io.lm2:1183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d92922e73eeb63b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadMappingForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMappingForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L3515)

  Получите текущие сопоставления геймпада.

  **Результат:** array string сопоставления, завершающийся NULL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L3515):**

  ```lm2
  io\input\sdl\GetGamepadMappings(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2795)

  Источник: [SDL_gamepad.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-437) · [Адаптер LMX: io.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3507) · [SDL_gamepad.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-451) · [Адаптер LMX: io.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0fa49ee585e253f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadMappings](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMappings) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ReloadGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L2689)

  Повторно инициализируйте базу данных сопоставления SDL в исходное состояние.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReloadGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L2689):**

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

  Источник: [SDL_gamepad.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-423) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_gamepad.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-435) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f229890880a27a80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReloadGamepadMappings](https://wiki.libsdl.org/SDL3/SDL_ReloadGamepadMappings) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1563)

  Установите текущее отображение джойстика или геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1563):**

  ```lm2
  io\input\sdl\SetGamepadMapping(input_instance_id input_mapping)
  ```

  <a id="worked-capi_47b98ec99688f664"></a>
  **Пример на LMX · `SDL_SetGamepadMapping`**

  Сохраним ответ `SetGamepadMapping` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\SetGamepadMapping(instance_id mapping)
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

  Источник: [SDL_gamepad.c:2911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-2911) · [SDL_gamepad.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-491) · [Адаптер LMX: io.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1554)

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

- [`io\input\AttachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L3401)

  Прикрепите новый виртуальный джойстик.

  **Результат:** instance джойстика ID или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AttachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L3401):**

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

  Источник: [SDL_joystick.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-508) · [Адаптер LMX: io.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3394) · [SDL_joystick.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-539) · [Адаптер LMX: io.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3394)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63e363e39d75d35a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AttachVirtualJoystick](https://wiki.libsdl.org/SDL3/SDL_AttachVirtualJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\DetachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L1126)

  Отсоедините виртуальный джойстик.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_DetachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L1126):**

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

  Источник: [SDL_joystick.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-541) · [Адаптер LMX: io.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1119) · [SDL_joystick.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-555) · [Адаптер LMX: io.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1119)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0739d246355a0b6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DetachVirtualJoystick](https://wiki.libsdl.org/SDL3/SDL_DetachVirtualJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GamepadConnected`](../../docs/core_catalog/bindings/io.lm2#L2981)

  Проверьте, открыт ли геймпад и подключен ли он в данный момент.

  **Результат:** true, если геймпад был открыт и в данный момент подключен, или false, если нет.

  0, если не подключен, 1, если все еще присутствует.

  **Форма вызова [`SDL_GamepadConnected`](../../docs/core_catalog/bindings/io.lm2#L2981):**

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

  Источник: [SDL_gamepad.c:4155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4155) · [SDL_gamepad.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1056) · [Адаптер LMX: io.lm2:2973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90fa50de0a477687).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadConnected](https://wiki.libsdl.org/SDL3/SDL_GamepadConnected) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2626)

  Запросить состояние обработки событий геймпада.

  **Результат:** true, если обрабатываются события геймпада, в противном случае — false.

  **Форма вызова [`SDL_GamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2626):**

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

  Источник: [SDL_gamepad.h:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1109) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_gamepad.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1123) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19fbb77aefd90b2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadEventsEnabled](https://wiki.libsdl.org/SDL3/SDL_GamepadEventsEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasGamepad`](../../docs/core_catalog/bindings/io.lm2#L2633)

  Возвращает информацию о том, подключен ли в данный момент геймпад.

  **Результат:** true, если геймпад подключен, в противном случае — false.

  **Форма вызова [`SDL_HasGamepad`](../../docs/core_catalog/bindings/io.lm2#L2633):**

  ```lm2
  io\input\sdl\HasGamepad()
  ```

  <a id="worked-capi_22a16fe1820bb5ff"></a>
  **Пример на LMX · `SDL_HasGamepad`**

  Сохраним ответ `HasGamepad` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\HasGamepad()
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

  Источник: [SDL_gamepad.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-511) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_gamepad.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-522) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22a16fe1820bb5ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasGamepad](https://wiki.libsdl.org/SDL3/SDL_HasGamepad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasJoystick`](../../docs/core_catalog/bindings/io.lm2#L2640)

  Возвращает информацию о том, подключен ли в данный момент джойстик.

  **Результат:** true, если джойстик подключен, в противном случае — false.

  **Форма вызова [`SDL_HasJoystick`](../../docs/core_catalog/bindings/io.lm2#L2640):**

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

  Источник: [SDL_joystick.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-201) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_joystick.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-212) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30dbd3d72992f13a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasJoystick](https://wiki.libsdl.org/SDL3/SDL_HasJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\IsGamepad`](../../docs/core_catalog/bindings/io.lm2#L1134)

  Проверьте, поддерживается ли данный джойстик интерфейсом геймпада.

  **Результат:** true, если данный джойстик поддерживается интерфейсом геймпада, false, если это не так или это неверный index.

  **Форма вызова [`SDL_IsGamepad`](../../docs/core_catalog/bindings/io.lm2#L1134):**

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

  Источник: [SDL_gamepad.c:3225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3225) · [SDL_gamepad.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-542) · [Адаптер LMX: io.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1119)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32605296ba0162c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsGamepad](https://wiki.libsdl.org/SDL3/SDL_IsGamepad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\IsJoystickVirtual`](../../docs/core_catalog/bindings/io.lm2#L1141)

  Запросите, является ли джойстик виртуальным.

  **Результат:** true, если джойстик виртуальный, в противном случае — false.

  **Форма вызова [`SDL_IsJoystickVirtual`](../../docs/core_catalog/bindings/io.lm2#L1141):**

  ```lm2
  io\input\sdl\IsJoystickVirtual(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1507)

  Источник: [SDL_joystick.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-557) · [Адаптер LMX: io.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1119) · [SDL_joystick.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-567) · [Адаптер LMX: io.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1119)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e0d1ab03b47d382).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsJoystickVirtual](https://wiki.libsdl.org/SDL3/SDL_IsJoystickVirtual) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\JoystickConnected`](../../docs/core_catalog/bindings/io.lm2#L3309)

  Получить статус указанного джойстика.

  **Результат:** true, если джойстик был открыт, и false, если нет; вызовите SDL_GetError() для получения дополнительной информации.

  false, если не подключен, true, если все еще присутствует.

  **Форма вызова [`SDL_JoystickConnected`](../../docs/core_catalog/bindings/io.lm2#L3309):**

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

  Источник: [SDL_joystick.c:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1868) · [SDL_joystick.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-974) · [Адаптер LMX: io.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3294)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc91aa5308943b50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_JoystickConnected](https://wiki.libsdl.org/SDL3/SDL_JoystickConnected) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\JoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2682)

  Запросить состояние обработки событий джойстика.

  **Результат:** true, если события джойстика обрабатываются, в противном случае — false.

  **Форма вызова [`SDL_JoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2682):**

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

  Источник: [SDL_joystick.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1099) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612) · [SDL_joystick.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1114) · [Адаптер LMX: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14d75c7fa35f8b75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_JoystickEventsEnabled](https://wiki.libsdl.org/SDL3/SDL_JoystickEventsEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\LockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2748)

  Блокировка atomic доступа к джойстику API.

  **Форма вызова [`SDL_LockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2748):**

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

  Источник: [SDL_joystick.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-178) · [Адаптер LMX: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2743) · [SDL_joystick.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-189) · [Адаптер LMX: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2743)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14164905d7de74ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LockJoysticks](https://wiki.libsdl.org/SDL3/SDL_LockJoysticks) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UnlockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2766)

  Разблокировка для атомного доступа к джойстику API.

  **Форма вызова [`SDL_UnlockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2766):**

  ```lm2
  io\input\sdl\UnlockJoysticks()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: этот вызов следует вызывать из того же thread, который вызывал SDL_LockJoysticks().

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-666)

  Источник: [SDL_joystick.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-191) · [Адаптер LMX: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2743) · [SDL_joystick.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-199) · [Адаптер LMX: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2743)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_feaa4c7e0fdb9850).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UnlockJoysticks](https://wiki.libsdl.org/SDL3/SDL_UnlockJoysticks) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UpdateGamepads`](../../docs/core_catalog/bindings/io.lm2#L2772)

  Вручную качать обновления геймпада, если не использовать шлейф.

  **Форма вызова [`SDL_UpdateGamepads`](../../docs/core_catalog/bindings/io.lm2#L2772):**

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

  Источник: [SDL_gamepad.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3405) · [SDL_gamepad.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1141) · [Адаптер LMX: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2743)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8685352cb8a52d0a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateGamepads](https://wiki.libsdl.org/SDL3/SDL_UpdateGamepads) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UpdateJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2778)

  Обновите текущее состояние открытых джойстиков.

  **Форма вызова [`SDL_UpdateJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2778):**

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

  Источник: [SDL_joystick.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1116) · [Адаптер LMX: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2743) · [SDL_joystick.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1126) · [Адаптер LMX: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2743)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ef989e4fb0784ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateJoysticks](https://wiki.libsdl.org/SDL3/SDL_UpdateJoysticks) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Gamepad или joystick — открытое устройство, которое закрывает соответствующая функция.

- [`io\input\CloseGamepad`](../../docs/core_catalog/bindings/io.lm2#L3013)

  Закройте геймпад, ранее открытый с помощью SDL_OpenGamepad().

  **Форма вызова [`SDL_CloseGamepad`](../../docs/core_catalog/bindings/io.lm2#L3013):**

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

  Источник: [SDL_gamepad.h:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1605) · [Адаптер LMX: io.lm2:3008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3008) · [SDL_gamepad.h:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1617) · [Адаптер LMX: io.lm2:3008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b6588c4d04638ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseGamepad](https://wiki.libsdl.org/SDL3/SDL_CloseGamepad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CloseJoystick`](../../docs/core_catalog/bindings/io.lm2#L3330)

  Закройте джойстик, ранее открытый с помощью SDL_OpenJoystick().

  **Форма вызова [`SDL_CloseJoystick`](../../docs/core_catalog/bindings/io.lm2#L3330):**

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

  Источник: [SDL_joystick.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2175) · [SDL_joystick.h:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1329) · [Адаптер LMX: io.lm2:3325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3325)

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

- [`io\input\GamepadHasAxis`](../../docs/core_catalog/bindings/io.lm2#L1756)

  Запросить, имеет ли геймпад заданную ось.

  **Результат:** true, если геймпад имеет эту ось, в противном случае — false.

  **Форма вызова [`SDL_GamepadHasAxis`](../../docs/core_catalog/bindings/io.lm2#L1756):**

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

  Источник: [SDL_gamepad.c:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3414) · [SDL_gamepad.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1230) · [Адаптер LMX: io.lm2:1747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1747)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9702b01ab60dcc28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadHasAxis](https://wiki.libsdl.org/SDL3/SDL_GamepadHasAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/io.lm2#L1743)

  Вернуть sfSymbolsName для заданной оси на геймпаде на платформах Apple.

  **Результат:** sfSymbolsName или NULL, если имя не найдено.

  **Форма вызова [`SDL_GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/io.lm2#L1743):**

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

  Источник: [SDL_gamepad.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1635) · [Адаптер LMX: io.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1734) · [SDL_gamepad.h:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1648) · [Адаптер LMX: io.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1734)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_650fbe8c8c54c1df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadAppleSFSymbolsNameForAxis](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAppleSFSymbolsNameForAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAxis`](../../docs/core_catalog/bindings/io.lm2#L1730)

  Получите текущее состояние элемента управления осью на геймпаде.

  **Результат:** состояние оси.

  **Форма вызова [`SDL_GetGamepadAxis`](../../docs/core_catalog/bindings/io.lm2#L1730):**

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

  Источник: [SDL_gamepad.c:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3440) · [SDL_gamepad.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1249) · [Адаптер LMX: io.lm2:1721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1721)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f3602766e462e9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadAxis](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAxisFromString`](../../docs/core_catalog/bindings/io.lm2#L1407)

  Преобразуйте string в перечисление SDL_GamepadAxis.

  **Результат:** перечисление SDL_GamepadAxis, соответствующее входной string, или `SDL_GAMEPAD_AXIS_INVALID`, если совпадение не найдено.

  **Форма вызова [`SDL_GetGamepadAxisFromString`](../../docs/core_catalog/bindings/io.lm2#L1407):**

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

  Источник: [SDL_gamepad.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-1543) · [SDL_gamepad.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1190) · [Адаптер LMX: io.lm2:1399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1399)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e575e86796f9b576).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadAxisFromString](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAxisFromString) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadStringForAxis`](../../docs/core_catalog/bindings/io.lm2#L904)

  Преобразование перечисления SDL_GamepadAxis в string.

  **Результат:** string для данной оси или NULL, если указана недопустимая ось. Возвращаемая string имеет format, используемый string сопоставления SDL_Gamepad.

  **Форма вызова [`SDL_GetGamepadStringForAxis`](../../docs/core_catalog/bindings/io.lm2#L904):**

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

  Источник: [SDL_gamepad.c:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-1566) · [SDL_gamepad.h:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1214) · [Адаптер LMX: io.lm2:896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-896)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d1af9e218a67b68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadStringForAxis](https://wiki.libsdl.org/SDL3/SDL_GetGamepadStringForAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickAxis`](../../docs/core_catalog/bindings/io.lm2#L2268)

  Получите текущее состояние управления осью на джойстике.

  **Результат:** integer со знаком 16, представляющее текущее положение оси, или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickAxis`](../../docs/core_catalog/bindings/io.lm2#L2268):**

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

  Источник: [SDL_joystick.c:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1744) · [SDL_joystick.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1128) · [Адаптер LMX: io.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2258)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3647f0463996ebc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickAxis](https://wiki.libsdl.org/SDL3/SDL_GetJoystickAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/io.lm2#L2412)

  Получите исходное состояние управления осью на джойстике.

  **Результат:** true, если эта ось имеет какое-либо начальное значение, или false, если нет.

  **Форма вызова [`SDL_GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/io.lm2#L2412):**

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

  Источник: [SDL_joystick.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1767) · [SDL_joystick.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1154) · [Адаптер LMX: io.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5e0a4d9d621aa86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickAxisInitialState](https://wiki.libsdl.org/SDL3/SDL_GetJoystickAxisInitialState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickBall`](../../docs/core_catalog/bindings/io.lm2#L2429)

  Получите изменение оси шара с момента последнего опроса.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetJoystickBall`](../../docs/core_catalog/bindings/io.lm2#L2429):**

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

  Источник: [SDL_joystick.c:1816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1816) · [SDL_joystick.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1172) · [Адаптер LMX: io.lm2:2417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2417)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f06f14dbf961ea09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickBall](https://wiki.libsdl.org/SDL3/SDL_GetJoystickBall) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickHat`](../../docs/core_catalog/bindings/io.lm2#L2294)

  Получите текущее состояние шляпы POV на джойстике.

  **Результат:** текущая позиция шляпы.

  **Форма вызова [`SDL_GetJoystickHat`](../../docs/core_catalog/bindings/io.lm2#L2294):**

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

  Источник: [SDL_joystick.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1793) · [SDL_joystick.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1195) · [Адаптер LMX: io.lm2:2285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d3c553fc93b2d9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickHat](https://wiki.libsdl.org/SDL3/SDL_GetJoystickHat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickBalls`](../../docs/core_catalog/bindings/io.lm2#L3276)

  Получите количество трекболов на джойстике.

  **Результат:** количество трекболов в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetNumJoystickBalls`](../../docs/core_catalog/bindings/io.lm2#L3276):**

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

  Источник: [SDL_joystick.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1708) · [SDL_joystick.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1022) · [Адаптер LMX: io.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efafd8df971ddeb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumJoystickBalls](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickBalls) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickHats`](../../docs/core_catalog/bindings/io.lm2#L3290)

  Получите количество шляп POV на джойстике.

  **Результат:** количество шляп POV в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetNumJoystickHats`](../../docs/core_catalog/bindings/io.lm2#L3290):**

  ```lm2
  io\input\sdl\GetNumJoystickHats(input_joystick)
  ```

  <a id="worked-capi_9a6b42dd585b9d17"></a>
  **Пример на LMX · `SDL_GetNumJoystickHats`**

  Сравним результат `GetNumJoystickHats` с порогом 16, включая саму границу.

  ```lm2
  int: measured := io\input\sdl\GetNumJoystickHats(joystick), atLeast16 := measured >= 16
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

  Источник: [SDL_joystick.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1690) · [SDL_joystick.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1045) · [Адаптер LMX: io.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a6b42dd585b9d17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumJoystickHats](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickHats) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/io.lm2#L2324)

  Установите состояние оси на открытом виртуальном джойстике.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/io.lm2#L2324):**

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

  Источник: [SDL_joystick.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-569) · [Адаптер LMX: io.lm2:2313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2313) · [SDL_joystick.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-598) · [Адаптер LMX: io.lm2:2313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2313)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae029f542c4c782c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickVirtualAxis](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualAxis) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualBall`](../../docs/core_catalog/bindings/io.lm2#L2341)

  Генерируйте движение мяча с помощью открытого виртуального джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickVirtualBall`](../../docs/core_catalog/bindings/io.lm2#L2341):**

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

  Источник: [SDL_joystick.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-600) · [Адаптер LMX: io.lm2:2329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2329) · [SDL_joystick.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-626) · [Адаптер LMX: io.lm2:2329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2329)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42603187bc387f01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickVirtualBall](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualBall) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualHat`](../../docs/core_catalog/bindings/io.lm2#L2357)

  Установите состояние шапки на открытом виртуальном джойстике.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickVirtualHat`](../../docs/core_catalog/bindings/io.lm2#L2357):**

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

  Источник: [SDL_joystick.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-655) · [Адаптер LMX: io.lm2:2346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2346) · [SDL_joystick.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-680) · [Адаптер LMX: io.lm2:2346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2346)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5588856a84a6fd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickVirtualHat](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualHat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Кнопки и их обозначения

Функции читают состояния кнопок и связывают их идентификаторы с обозначениями.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `button`, `joystick` | Открытое устройство и выбранная кнопка. У gamepad используется SDL_GamepadButton, у joystick — индекс от 0. |
| `str`, `type` | Str — имя кнопки для преобразования; type — SDL_GamepadType для выбора обозначения кнопки по виду контроллера. |
| `down` | Новое состояние кнопки виртуального joystick: true — нажата, false — отпущена. |

- [`io\input\GamepadHasButton`](../../docs/core_catalog/bindings/io.lm2#L1796)

  Запросить, есть ли на геймпаде данная кнопка.

  **Результат:** true, если на геймпаде есть эта кнопка, в противном случае — false.

  **Форма вызова [`SDL_GamepadHasButton`](../../docs/core_catalog/bindings/io.lm2#L1796):**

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

  Источник: [SDL_gamepad.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3509) · [SDL_gamepad.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1313) · [Адаптер LMX: io.lm2:1787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1787)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aaa8c3d807ac9930).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadHasButton](https://wiki.libsdl.org/SDL3/SDL_GamepadHasButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/io.lm2#L1783)

  Верните sfSymbolsName для данной кнопки на геймпаде на платформах Apple.

  **Результат:** sfSymbolsName или NULL, если имя не найдено.

  **Форма вызова [`SDL_GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/io.lm2#L1783):**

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

  Источник: [SDL_gamepad.h:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1619) · [Адаптер LMX: io.lm2:1774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1774) · [SDL_gamepad.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1633) · [Адаптер LMX: io.lm2:1774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1774)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c031962e4f6a149).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadAppleSFSymbolsNameForButton](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAppleSFSymbolsNameForButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButton`](../../docs/core_catalog/bindings/io.lm2#L1804)

  Получите текущее состояние кнопки на геймпаде.

  **Результат:** true, если кнопка нажата, в противном случае — false.

  **Форма вызова [`SDL_GetGamepadButton`](../../docs/core_catalog/bindings/io.lm2#L1804):**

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

  Источник: [SDL_gamepad.c:3535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3535) · [SDL_gamepad.h:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1331) · [Адаптер LMX: io.lm2:1787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1787)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_905dba56ea6348ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadButton](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButtonFromString`](../../docs/core_catalog/bindings/io.lm2#L1419)

  Преобразуйте string в перечисление SDL_GamepadButton.

  **Результат:** перечисление SDL_GamepadButton, соответствующее входной string, или `SDL_GAMEPAD_BUTTON_INVALID`, если совпадение не найдено.

  **Форма вызова [`SDL_GetGamepadButtonFromString`](../../docs/core_catalog/bindings/io.lm2#L1419):**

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

  Источник: [SDL_gamepad.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1277) · [Адаптер LMX: io.lm2:1411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1411) · [SDL_gamepad.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1295) · [Адаптер LMX: io.lm2:1411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1411)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce9846cf21edd37c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadButtonFromString](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButtonFromString) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButtonLabel`](../../docs/core_catalog/bindings/io.lm2#L1770)

  Получите метку кнопки на геймпаде.

  **Результат:** перечисление SDL_GamepadButtonLabel, соответствующее метке кнопки.

  **Форма вызова [`SDL_GetGamepadButtonLabel`](../../docs/core_catalog/bindings/io.lm2#L1770):**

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

  Источник: [SDL_gamepad.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1362) · [Адаптер LMX: io.lm2:1761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1761) · [SDL_gamepad.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1375) · [Адаптер LMX: io.lm2:1761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1761)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76d6664bd3d1b885).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadButtonLabel](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButtonLabel) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/io.lm2#L1549)

  Получите метку кнопки на геймпаде.

  **Результат:** перечисление SDL_GamepadButtonLabel, соответствующее метке кнопки.

  **Форма вызова [`SDL_GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/io.lm2#L1549):**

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

  Источник: [SDL_gamepad.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1347) · [Адаптер LMX: io.lm2:1540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1540) · [SDL_gamepad.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1360) · [Адаптер LMX: io.lm2:1540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2483587abd475b42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadButtonLabelForType](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButtonLabelForType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadStringForButton`](../../docs/core_catalog/bindings/io.lm2#L917)

  Преобразование перечисления SDL_GamepadButton в string.

  **Результат:** string для данной кнопки или NULL, если указана недопустимая кнопка. Возвращаемая string имеет format, используемый string сопоставления SDL_Gamepad.

  **Форма вызова [`SDL_GetGamepadStringForButton`](../../docs/core_catalog/bindings/io.lm2#L917):**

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

  Источник: [SDL_gamepad.c:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-1655) · [SDL_gamepad.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1297) · [Адаптер LMX: io.lm2:909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-909)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e6add0efb903fd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadStringForButton](https://wiki.libsdl.org/SDL3/SDL_GetGamepadStringForButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickButton`](../../docs/core_catalog/bindings/io.lm2#L2281)

  Получите текущее состояние кнопки на джойстике.

  **Результат:** true, если кнопка нажата, в противном случае — false.

  **Форма вызова [`SDL_GetJoystickButton`](../../docs/core_catalog/bindings/io.lm2#L2281):**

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

  Источник: [SDL_joystick.c:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1846) · [SDL_joystick.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1222) · [Адаптер LMX: io.lm2:2272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2272)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58b8d4aa4c4e2781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickButton](https://wiki.libsdl.org/SDL3/SDL_GetJoystickButton) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickButtons`](../../docs/core_catalog/bindings/io.lm2#L3283)

  Получите количество кнопок на джойстике.

  **Результат:** количество кнопок в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetNumJoystickButtons`](../../docs/core_catalog/bindings/io.lm2#L3283):**

  ```lm2
  io\input\sdl\GetNumJoystickButtons(input_joystick)
  ```

  <a id="worked-capi_59a1399cbfa248a7"></a>
  **Пример на LMX · `SDL_GetNumJoystickButtons`**

  Сравним результат `GetNumJoystickButtons` с порогом 16, включая саму границу.

  ```lm2
  int: measured := io\input\sdl\GetNumJoystickButtons(joystick), atLeast16 := measured >= 16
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

  Источник: [SDL_joystick.c:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1726) · [SDL_joystick.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1063) · [Адаптер LMX: io.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_59a1399cbfa248a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumJoystickButtons](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickButtons) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualButton`](../../docs/core_catalog/bindings/io.lm2#L2396)

  Установите состояние кнопки на открытом виртуальном джойстике.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickVirtualButton`](../../docs/core_catalog/bindings/io.lm2#L2396):**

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

  Источник: [SDL_joystick.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-628) · [Адаптер LMX: io.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2385) · [SDL_joystick.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-653) · [Адаптер LMX: io.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2385)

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

- [`io\input\GamepadHasSensor`](../../docs/core_catalog/bindings/io.lm2#L1831)

  Возвращает информацию о том, есть ли на геймпаде определенный датчик.

  **Результат:** true, если датчик существует, и false в противном случае.

  **Форма вызова [`SDL_GamepadHasSensor`](../../docs/core_catalog/bindings/io.lm2#L1831):**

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

  Источник: [SDL_gamepad.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1432) · [Адаптер LMX: io.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1822) · [SDL_gamepad.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1447) · [Адаптер LMX: io.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1822)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28e4de42b1d165a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadHasSensor](https://wiki.libsdl.org/SDL3/SDL_GamepadHasSensor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1839)

  Запросите, включена ли передача данных датчиков для геймпада.

  **Результат:** true, если датчик включен, в противном случае — false.

  **Форма вызова [`SDL_GamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1839):**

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

  Источник: [SDL_gamepad.c:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3877) · [SDL_gamepad.h:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1467) · [Адаптер LMX: io.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1822)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c79ba8743591248f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GamepadSensorEnabled](https://wiki.libsdl.org/SDL3/SDL_GamepadSensorEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSensorData`](../../docs/core_catalog/bindings/io.lm2#L1873)

  Получите текущее состояние датчика геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetGamepadSensorData`](../../docs/core_catalog/bindings/io.lm2#L1873):**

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

  Источник: [SDL_gamepad.c:3929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3929) · [SDL_gamepad.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1495) · [Адаптер LMX: io.lm2:1860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1860)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_054e581a0c38a1e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadSensorData](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSensorData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/io.lm2#L1818)

  Получите скорость передачи данных (количество событий в секунду) датчика геймпада.

  **Результат:** скорость передачи данных или 0.0f, если скорость передачи данных недоступна.

  **Форма вызова [`SDL_GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/io.lm2#L1818):**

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

  Источник: [SDL_gamepad.c:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3902) · [SDL_gamepad.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1482) · [Адаптер LMX: io.lm2:1809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1809)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b15bf194634cb1fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadSensorDataRate](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSensorDataRate) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/io.lm2#L1989)

  Получите текущее состояние пальца на тачпаде геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/io.lm2#L1989):**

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

  Источник: [SDL_gamepad.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1408) · [Адаптер LMX: io.lm2:1971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1971) · [SDL_gamepad.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1430) · [Адаптер LMX: io.lm2:1971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1971)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_244404d7a8e73e94).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadTouchpadFinger](https://wiki.libsdl.org/SDL3/SDL_GetGamepadTouchpadFinger) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/io.lm2#L1966)

  Получите количество поддерживаемых одновременных пальцев на сенсорной панели игрового геймпада.

  **Результат:** количество поддерживаемых одновременно пальцев.

  **Форма вызова [`SDL_GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/io.lm2#L1966):**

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

  Источник: [SDL_gamepad.c:3712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3712) · [SDL_gamepad.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1391) · [Адаптер LMX: io.lm2:1957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1957)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_242532cbb9cd3955).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumGamepadTouchpadFingers](https://wiki.libsdl.org/SDL3/SDL_GetNumGamepadTouchpadFingers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/io.lm2#L2969)

  Получите количество тачпадов на геймпаде.

  **Результат:** количество тачпадов.

  **Форма вызова [`SDL_GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/io.lm2#L2969):**

  ```lm2
  io\input\sdl\GetNumGamepadTouchpads(input_gamepad)
  ```

  <a id="worked-capi_a02158d3bbeb3ce8"></a>
  **Пример на LMX · `SDL_GetNumGamepadTouchpads`**

  Сравним результат `GetNumGamepadTouchpads` с порогом 16, включая саму границу.

  ```lm2
  int: measured := io\input\sdl\GetNumGamepadTouchpads(gamepad), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumGamepadTouchpadFingers

  </details>

  **Реализация C:** [SDL_gamepad.c:3696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3696)

  Источник: [SDL_gamepad.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1377) · [Адаптер LMX: io.lm2:2955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2955) · [SDL_gamepad.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1389) · [Адаптер LMX: io.lm2:2955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2955)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a02158d3bbeb3ce8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumGamepadTouchpads](https://wiki.libsdl.org/SDL3/SDL_GetNumGamepadTouchpads) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/io.lm2#L2188)

  Отправьте обновление датчика для открытого виртуального джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/io.lm2#L2188):**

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

  Источник: [SDL_joystick.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-716) · [Адаптер LMX: io.lm2:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2173) · [SDL_joystick.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-744) · [Адаптер LMX: io.lm2:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c14e2897ae4777e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SendJoystickVirtualSensorData](https://wiki.libsdl.org/SDL3/SDL_SendJoystickVirtualSensorData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1855)

  Установите, включена ли передача данных для датчика геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1855):**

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

  Источник: [SDL_gamepad.c:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3800) · [SDL_gamepad.h:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1449) · [Адаптер LMX: io.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1844)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_788329deab311638).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetGamepadSensorEnabled](https://wiki.libsdl.org/SDL3/SDL_SetGamepadSensorEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/io.lm2#L2380)

  Установите состояние пальца сенсорной панели на открытом виртуальном джойстике.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/io.lm2#L2380):**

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

  Источник: [SDL_joystick.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-682) · [Адаптер LMX: io.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2362) · [SDL_joystick.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-714) · [Адаптер LMX: io.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2362)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3366d9eb5f114afc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickVirtualTouchpad](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualTouchpad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `joystick` | Открытое устройство для запроса соединения, питания либо связанного joystick/Steam handle. |
| `percent` | Выходной заряд в процентах; -1 означает, что оценка неизвестна. |
| `count` | Выходное число ID в возвращённом списке устройств. |

- [`io\input\GetGamepadConnectionState`](../../docs/core_catalog/bindings/io.lm2#L2858)

  Получите состояние подключения геймпада.

  **Результат:** состояние соединения в случае успеха или `SDL_JOYSTICK_CONNECTION_INVALID` в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadConnectionState`](../../docs/core_catalog/bindings/io.lm2#L2858):**

  ```lm2
  io\input\sdl\GetGamepadConnectionState(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4132)

  Источник: [SDL_gamepad.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1020) · [Адаптер LMX: io.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2850) · [SDL_gamepad.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1032) · [Адаптер LMX: io.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2850)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_930abfdf179803f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadConnectionState](https://wiki.libsdl.org/SDL3/SDL_GetGamepadConnectionState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadJoystick`](../../docs/core_catalog/bindings/io.lm2#L2992)

  Возьмите основной джойстик от геймпада.

  **Результат:** object SDL_Joystick или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadJoystick`](../../docs/core_catalog/bindings/io.lm2#L2992):**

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

  Источник: [SDL_gamepad.c:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4169) · [SDL_gamepad.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1070) · [Адаптер LMX: io.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2985)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_475c1973e937d7d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadJoystick](https://wiki.libsdl.org/SDL3/SDL_GetGamepadJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2018)

  Получите состояние батареи геймпада.

  **Результат:** текущее состояние батареи.

  **Форма вызова [`SDL_GetGamepadPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2018):**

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

  Источник: [SDL_gamepad.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1034) · [Адаптер LMX: io.lm2:2008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2008) · [SDL_gamepad.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1054) · [Адаптер LMX: io.lm2:2008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_765b74291461a701).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadPowerInfo](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPowerInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSteamHandle`](../../docs/core_catalog/bindings/io.lm2#L2924)

  Получите handle ввода Steam открытого геймпада, если он доступен.

  **Результат:** handle геймпада или 0, если он недоступен.

  **Форма вызова [`SDL_GetGamepadSteamHandle`](../../docs/core_catalog/bindings/io.lm2#L2924):**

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

  Источник: [SDL_gamepad.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1005) · [Адаптер LMX: io.lm2:2917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2917) · [SDL_gamepad.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1018) · [Адаптер LMX: io.lm2:2917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2917)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_709f4852cdf0f09f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadSteamHandle](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSteamHandle) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepads`](../../docs/core_catalog/bindings/io.lm2#L3459)

  Получите список подключенных в данный момент геймпадов.

  **Результат:** array joystick instance IDs, завершающийся 0, либо NULL при ошибке; подробности даёт SDL_GetError(). Когда array больше не нужен, его следует освободить вызовом SDL_free().

  **Форма вызова [`SDL_GetGamepads`](../../docs/core_catalog/bindings/io.lm2#L3459):**

  ```lm2
  io\input\sdl\GetGamepads(input_count)
  ```

  <a id="worked-capi_2b4e49e184404af6"></a>
  **Пример на LMX · `SDL_GetGamepads`**

  Сохраним адрес, возвращённый `GetGamepads`, и проверим его перед обращением к данным.

  ```lm2
  address :@io\input\sdl\SDL_JoystickID io\input\sdl\GetGamepads(count)
  hasAddress :int (address != 0)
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

  Источник: [SDL_gamepad.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-524) · [Адаптер LMX: io.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3451) · [SDL_gamepad.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-540) · [Адаптер LMX: io.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b4e49e184404af6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepads](https://wiki.libsdl.org/SDL3/SDL_GetGamepads) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickConnectionState`](../../docs/core_catalog/bindings/io.lm2#L3157)

  Получите состояние подключения джойстика.

  **Результат:** состояние соединения в случае успеха или `SDL_JOYSTICK_CONNECTION_INVALID` в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickConnectionState`](../../docs/core_catalog/bindings/io.lm2#L3157):**

  ```lm2
  io\input\sdl\GetJoystickConnectionState(input_joystick)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:3708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3708)

  Источник: [SDL_joystick.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1342) · [Адаптер LMX: io.lm2:3149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3149) · [SDL_joystick.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1354) · [Адаптер LMX: io.lm2:3149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5fec44b4bdd5310).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickConnectionState](https://wiki.libsdl.org/SDL3/SDL_GetJoystickConnectionState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2445)

  Получите состояние батареи джойстика.

  **Результат:** текущее состояние батареи или `SDL_POWERSTATE_ERROR` в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2445):**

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

  Источник: [SDL_joystick.h:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1356) · [Адаптер LMX: io.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2434) · [SDL_joystick.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1377) · [Адаптер LMX: io.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29eb16cc07134a52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickPowerInfo](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPowerInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoysticks`](../../docs/core_catalog/bindings/io.lm2#L3467)

  Получите список подключенных в данный момент джойстиков.

  **Результат:** array joystick instance IDs, завершающийся 0, либо NULL при ошибке; подробности даёт SDL_GetError(). Когда array больше не нужен, его следует освободить вызовом SDL_free().

  **Форма вызова [`SDL_GetJoysticks`](../../docs/core_catalog/bindings/io.lm2#L3467):**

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

  Источник: [SDL_joystick.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-214) · [Адаптер LMX: io.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3451) · [SDL_joystick.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-230) · [Адаптер LMX: io.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3451)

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

- [`io\input\GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L2892)

  Получите версию прошивки открытого геймпада, если таковая имеется.

  **Результат:** версию прошивки геймпада или ноль, если она недоступна.

  **Форма вызова [`SDL_GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L2892):**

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

  Источник: [SDL_gamepad.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-977) · [Адаптер LMX: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2885) · [SDL_gamepad.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-989) · [Адаптер LMX: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2885)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4e813c561acc155).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadFirmwareVersion](https://wiki.libsdl.org/SDL3/SDL_GetGamepadFirmwareVersion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadFromID`](../../docs/core_catalog/bindings/io.lm2#L1153)

  Получите SDL_Gamepad, связанный с instance джойстика ID, если он был открыт.

  **Результат:** SDL_Gamepad в случае успеха или NULL в случае неудачи или если он еще не был открыт; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadFromID`](../../docs/core_catalog/bindings/io.lm2#L1153):**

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

  Источник: [SDL_gamepad.c:4187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4187) · [SDL_gamepad.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-756) · [Адаптер LMX: io.lm2:1145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2edb10f1eb187275).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadFromID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadFromID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1468)

  Получите SDL_Gamepad, связанный с index игрока.

  **Результат:** SDL_Gamepad, связанный с index игрока.

  **Форма вызова [`SDL_GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1468):**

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

  Источник: [SDL_gamepad.c:4207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4207) · [SDL_gamepad.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-770) · [Адаптер LMX: io.lm2:1461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1461)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e87fd199f7e5d60c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadFromPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetGamepadFromPlayerIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L974)

  Получите зависящий от реализации GUID геймпада.

  **Результат:** GUID выбранного геймпада. При вызове по недопустимому index эта function возвращает ноль GUID.

  **Форма вызова [`SDL_GetGamepadGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L974):**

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

  Источник: [SDL_gamepad.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-611) · [Адаптер LMX: io.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-967) · [SDL_gamepad.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-627) · [Адаптер LMX: io.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-967)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_151518aeb9006597).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadGUIDForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadGUIDForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadID`](../../docs/core_catalog/bindings/io.lm2#L2870)

  Получите instance ID открытого геймпада.

  **Результат:** instance ID указанного геймпада в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadID`](../../docs/core_catalog/bindings/io.lm2#L2870):**

  ```lm2
  io\input\sdl\GetGamepadID(input_gamepad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3956)

  Источник: [SDL_gamepad.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-820) · [Адаптер LMX: io.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2862) · [SDL_gamepad.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-832) · [Адаптер LMX: io.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2862)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4cbe47f7a6895aeb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadName`](../../docs/core_catalog/bindings/io.lm2#L2936)

  Получите зависящее от реализации имя открытого геймпада.

  **Результат:** имя геймпада, зависящее от реализации, или NULL, если имя отсутствует или переданный идентификатор недействителен.

  **Форма вызова [`SDL_GetGamepadName`](../../docs/core_catalog/bindings/io.lm2#L2936):**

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

  Источник: [SDL_gamepad.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-834) · [Адаптер LMX: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2928) · [SDL_gamepad.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-848) · [Адаптер LMX: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2928)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9513800b4c9ed4ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadName](https://wiki.libsdl.org/SDL3/SDL_GetGamepadName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadNameForID`](../../docs/core_catalog/bindings/io.lm2#L1073)

  Получите имя геймпада, зависящее от реализации.

  **Результат:** имя выбранного геймпада. Если имя не найдено, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadNameForID`](../../docs/core_catalog/bindings/io.lm2#L1073):**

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

  Источник: [SDL_gamepad.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-558) · [Адаптер LMX: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1065) · [SDL_gamepad.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-574) · [Адаптер LMX: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6cbbb24af3389397).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadNameForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPath`](../../docs/core_catalog/bindings/io.lm2#L2944)

  Получите зависящий от реализации путь для открытого геймпада.

  **Результат:** путь для геймпада, зависящий от реализации, или NULL, если путь отсутствует или переданный идентификатор недействителен.

  **Форма вызова [`SDL_GetGamepadPath`](../../docs/core_catalog/bindings/io.lm2#L2944):**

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

  Источник: [SDL_gamepad.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-850) · [Адаптер LMX: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2928) · [SDL_gamepad.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-864) · [Адаптер LMX: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2928)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41292a49dd4520c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadPath](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPathForID`](../../docs/core_catalog/bindings/io.lm2#L1081)

  Получите путь, зависящий от реализации геймпада.

  **Результат:** путь выбранного геймпада. Если путь не найден, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadPathForID`](../../docs/core_catalog/bindings/io.lm2#L1081):**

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

  Источник: [SDL_gamepad.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-576) · [Адаптер LMX: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1065) · [SDL_gamepad.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-592) · [Адаптер LMX: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1408e538a5e2ca87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadPathForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPathForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2962)

  Получите index игрока открытого геймпада.

  **Результат:** index игрока для геймпада или -1, если он недоступен.

  **Форма вызова [`SDL_GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2962):**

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

  Источник: [SDL_gamepad.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-896) · [Адаптер LMX: io.lm2:2955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2955) · [SDL_gamepad.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-910) · [Адаптер LMX: io.lm2:2955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2955)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_726b475d4a6986ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPlayerIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L1108)

  Получите index игрока геймпада.

  **Результат:** index игрока геймпада или -1, если он недоступен.

  **Форма вызова [`SDL_GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L1108):**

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

  Источник: [SDL_gamepad.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-594) · [Адаптер LMX: io.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1101) · [SDL_gamepad.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-609) · [Адаптер LMX: io.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_028c2d1ce4f9c813).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadPlayerIndexForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPlayerIndexForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProduct`](../../docs/core_catalog/bindings/io.lm2#L2899)

  Получите продукт USB ID открытого геймпада, если таковой имеется.

  **Результат:** продукт USB ID или ноль, если он недоступен.

  **Форма вызова [`SDL_GetGamepadProduct`](../../docs/core_catalog/bindings/io.lm2#L2899):**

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

  Источник: [SDL_gamepad.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-945) · [Адаптер LMX: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2885) · [SDL_gamepad.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-959) · [Адаптер LMX: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2885)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_970fbbedf7a2bd85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadProduct](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProduct) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProductForID`](../../docs/core_catalog/bindings/io.lm2#L1023)

  Приобретите продукт USB ID для геймпада, если он доступен.

  **Результат:** продукт USB ID выбранного геймпада. При вызове по недопустимому index эта function возвращает ноль.

  **Форма вызова [`SDL_GetGamepadProductForID`](../../docs/core_catalog/bindings/io.lm2#L1023):**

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

  Источник: [SDL_gamepad.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-648) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016) · [SDL_gamepad.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-665) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aeb77d18af120d70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadProductForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProductForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProductVersion`](../../docs/core_catalog/bindings/io.lm2#L2906)

  Получите версию продукта открытого геймпада, если она доступна.

  **Результат:** версию продукта USB или ноль, если она недоступна.

  **Форма вызова [`SDL_GetGamepadProductVersion`](../../docs/core_catalog/bindings/io.lm2#L2906):**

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

  Источник: [SDL_gamepad.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-961) · [Адаптер LMX: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2885) · [SDL_gamepad.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-975) · [Адаптер LMX: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2885)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55583181dbbd01ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadProductVersion](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProductVersion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L1030)

  Получите версию геймпада, если таковая имеется.

  **Результат:** версию продукта выбранного геймпада. При вызове по недопустимому index эта function возвращает ноль.

  **Форма вызова [`SDL_GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L1030):**

  ```lm2
  io\input\sdl\GetGamepadProductVersionForID(input_instance_id)
  ```

  <a id="worked-capi_0e0c3d330834a544"></a>
  **Пример на LMX · `SDL_GetGamepadProductVersionForID`**

  Соберём входные данные для `GetGamepadProductVersionForID` в одном описании метода.

  ```lm2
  ReadGetGamepadProductVersionForID:
      instance_id :io\input\sdl\SDL_JoystickID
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

  Источник: [SDL_gamepad.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-667) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016) · [SDL_gamepad.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-684) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0e0c3d330834a544).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadProductVersionForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProductVersionForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProperties`](../../docs/core_catalog/bindings/io.lm2#L2881)

  Получите свойства, связанные с открытым геймпадом.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGamepadProperties`](../../docs/core_catalog/bindings/io.lm2#L2881):**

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

  Источник: [SDL_gamepad.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-785) · [Адаптер LMX: io.lm2:2874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2874) · [SDL_gamepad.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-812) · [Адаптер LMX: io.lm2:2874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2874)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9146e86fd1084567).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadProperties](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSerial`](../../docs/core_catalog/bindings/io.lm2#L2951)

  Получите серийный номер открытого геймпада, если таковой имеется.

  **Результат:** серийный номер или NULL, если он недоступен.

  **Форма вызова [`SDL_GetGamepadSerial`](../../docs/core_catalog/bindings/io.lm2#L2951):**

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

  Источник: [SDL_gamepad.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-991) · [Адаптер LMX: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2928) · [SDL_gamepad.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1003) · [Адаптер LMX: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2928)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_936ce95f1cae951d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadSerial](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSerial) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadStringForType`](../../docs/core_catalog/bindings/io.lm2#L930)

  Преобразование перечисления SDL_GamepadType в string.

  **Результат:** string для данного type или NULL, если указан недопустимый type. Возвращаемая string имеет format, используемый string сопоставления SDL_Gamepad.

  **Форма вызова [`SDL_GetGamepadStringForType`](../../docs/core_catalog/bindings/io.lm2#L930):**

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

  Источник: [SDL_gamepad.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-1522) · [SDL_gamepad.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1174) · [Адаптер LMX: io.lm2:922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-922)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db1c4cdf04365c9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadStringForType](https://wiki.libsdl.org/SDL3/SDL_GetGamepadStringForType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2839)

  Получите type открытого геймпада.

  **Результат:** type геймпада или SDL_GAMEPAD_TYPE_UNKNOWN, если он недоступен.

  **Форма вызова [`SDL_GetGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2839):**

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

  Источник: [SDL_gamepad.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-866) · [Адаптер LMX: io.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2832) · [SDL_gamepad.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-879) · [Адаптер LMX: io.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2832)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f36e161bed262fad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadType](https://wiki.libsdl.org/SDL3/SDL_GetGamepadType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L993)

  Получите type геймпада.

  **Результат:** type геймпада.

  **Форма вызова [`SDL_GetGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L993):**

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

  Источник: [SDL_gamepad.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-686) · [Адаптер LMX: io.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-986) · [SDL_gamepad.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-702) · [Адаптер LMX: io.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ee764e1d8c2b7f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadTypeForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadTypeFromString`](../../docs/core_catalog/bindings/io.lm2#L1431)

  Преобразуйте string в перечисление SDL_GamepadType.

  **Результат:** перечисление SDL_GamepadType, соответствующее входной string, или `SDL_GAMEPAD_TYPE_UNKNOWN`, если совпадение не найдено.

  **Форма вызова [`SDL_GetGamepadTypeFromString`](../../docs/core_catalog/bindings/io.lm2#L1431):**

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

  Источник: [SDL_gamepad.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-1499) · [SDL_gamepad.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1154) · [Адаптер LMX: io.lm2:1423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1423)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f4ca1aa973d80ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadTypeFromString](https://wiki.libsdl.org/SDL3/SDL_GetGamepadTypeFromString) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadVendor`](../../docs/core_catalog/bindings/io.lm2#L2913)

  Получите USB поставщика ID открытого геймпада, если таковой имеется.

  **Результат:** поставщик USB ID или ноль, если он недоступен.

  **Форма вызова [`SDL_GetGamepadVendor`](../../docs/core_catalog/bindings/io.lm2#L2913):**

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

  Источник: [SDL_gamepad.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-929) · [Адаптер LMX: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2885) · [SDL_gamepad.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-943) · [Адаптер LMX: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2885)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e054f6aefa8c70eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadVendor](https://wiki.libsdl.org/SDL3/SDL_GetGamepadVendor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadVendorForID`](../../docs/core_catalog/bindings/io.lm2#L1037)

  Получите геймпад USB от производителя ID, если таковой имеется.

  **Результат:** поставщик USB ID выбранного геймпада. При вызове по недопустимому index эта function возвращает ноль.

  **Форма вызова [`SDL_GetGamepadVendorForID`](../../docs/core_catalog/bindings/io.lm2#L1037):**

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

  Источник: [SDL_gamepad.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-629) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016) · [SDL_gamepad.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-646) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd38e97f01577cad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGamepadVendorForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadVendorForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L3202)

  Получите версию прошивки открытого джойстика, если таковая имеется.

  **Результат:** версию прошивки выбранного джойстика или 0, если она недоступна.

  **Форма вызова [`SDL_GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L3202):**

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

  Источник: [SDL_joystick.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-909) · [Адаптер LMX: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3195) · [SDL_joystick.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-922) · [Адаптер LMX: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ed7afb14ca56aea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickFirmwareVersion](https://wiki.libsdl.org/SDL3/SDL_GetJoystickFirmwareVersion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickFromID`](../../docs/core_catalog/bindings/io.lm2#L1172)

  Получите SDL_Joystick, связанный с instance ID, если он был открыт.

  **Результат:** SDL_Joystick в случае успеха или NULL в случае неудачи или если он еще не был открыт; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickFromID`](../../docs/core_catalog/bindings/io.lm2#L1172):**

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

  Источник: [SDL_joystick.c:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1905) · [SDL_joystick.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-397) · [Адаптер LMX: io.lm2:1164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0919ad7206e2ddb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickFromID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickFromID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1479)

  Получите SDL_Joystick, связанный с index игрока.

  **Результат:** SDL_Joystick в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1479):**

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

  Источник: [SDL_joystick.c:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1922) · [SDL_joystick.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-410) · [Адаптер LMX: io.lm2:1472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67e8863861195a1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickFromPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetJoystickFromPlayerIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickGUID`](../../docs/core_catalog/bindings/io.lm2#L3145)

  Получите зависящий от реализации GUID для джойстика.

  **Результат:** GUID данного джойстика. При вызове по недопустимому index эта function возвращает ноль GUID; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickGUID`](../../docs/core_catalog/bindings/io.lm2#L3145):**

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

  Источник: [SDL_joystick.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-842) · [Адаптер LMX: io.lm2:3137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3137) · [SDL_joystick.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-859) · [Адаптер LMX: io.lm2:3137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3137)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88b29367da767372).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickGUID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickGUID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L982)

  Получите зависящий от реализации GUID джойстика.

  **Результат:** GUID выбранного джойстика. При вызове с недопустимым instance_id эта function возвращает ноль GUID.

  **Форма вызова [`SDL_GetJoystickGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L982):**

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

  Источник: [SDL_joystick.c:3487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-3487) · [SDL_joystick.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-285) · [Адаптер LMX: io.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-967)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36809819eab90aea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickGUIDForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickGUIDForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/io.lm2#L1535)

  Получите информацию об устройстве, закодированную в structure SDL_GUID.

  **Форма вызова [`SDL_GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/io.lm2#L1535):**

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

  Источник: [SDL_joystick.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-953) · [Адаптер LMX: io.lm2:1524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1524) · [SDL_joystick.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-972) · [Адаптер LMX: io.lm2:1524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1524)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad3fd57330e52007).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickGUIDInfo](https://wiki.libsdl.org/SDL3/SDL_GetJoystickGUIDInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickID`](../../docs/core_catalog/bindings/io.lm2#L3169)

  Получите instance ID открытого джойстика.

  **Результат:** instance ID указанного джойстика в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickID`](../../docs/core_catalog/bindings/io.lm2#L3169):**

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

  Источник: [SDL_joystick.c:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1887) · [SDL_joystick.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-987) · [Адаптер LMX: io.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2daaea183ea944ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickName`](../../docs/core_catalog/bindings/io.lm2#L3235)

  Получите имя джойстика, зависящее от реализации.

  **Результат:** имя выбранного джойстика. Если имя не найдено, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickName`](../../docs/core_catalog/bindings/io.lm2#L3235):**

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

  Источник: [SDL_joystick.c:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1962) · [SDL_joystick.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-778) · [Адаптер LMX: io.lm2:3227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9719d5a4182d669).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickName](https://wiki.libsdl.org/SDL3/SDL_GetJoystickName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickNameForID`](../../docs/core_catalog/bindings/io.lm2#L1089)

  Получите имя джойстика, зависящее от реализации.

  **Результат:** имя выбранного джойстика. Если имя не найдено, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickNameForID`](../../docs/core_catalog/bindings/io.lm2#L1089):**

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

  Источник: [SDL_joystick.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-232) · [Адаптер LMX: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1065) · [SDL_joystick.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-248) · [Адаптер LMX: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e20500eb80cdd01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickNameForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPath`](../../docs/core_catalog/bindings/io.lm2#L3243)

  Получите путь джойстика, зависящий от реализации.

  **Результат:** путь выбранного джойстика. Если путь не найден, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickPath`](../../docs/core_catalog/bindings/io.lm2#L3243):**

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

  Источник: [SDL_joystick.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1986) · [SDL_joystick.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-793) · [Адаптер LMX: io.lm2:3227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f9ebbf63a0f1c75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickPath](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPathForID`](../../docs/core_catalog/bindings/io.lm2#L1097)

  Получите путь джойстика, зависящий от реализации.

  **Результат:** путь выбранного джойстика. Если путь не найден, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickPathForID`](../../docs/core_catalog/bindings/io.lm2#L1097):**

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

  Источник: [SDL_joystick.c:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1051) · [SDL_joystick.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-250) · [Адаптер LMX: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16340c53e5703ec5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickPathForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPathForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L3261)

  Получите index игрока открытого джойстика.

  **Результат:** index игрока или -1, если он недоступен.

  **Форма вызова [`SDL_GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L3261):**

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

  Источник: [SDL_joystick.c:2009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2009) · [SDL_joystick.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-808) · [Адаптер LMX: io.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe8da8cc9ea6ad4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPlayerIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L1115)

  Получите index игрока джойстика.

  **Результат:** номер игрока джойстика или -1, если он недоступен.

  **Форма вызова [`SDL_GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L1115):**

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

  Источник: [SDL_joystick.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1072) · [SDL_joystick.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-268) · [Адаптер LMX: io.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_212293911eb1dec0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickPlayerIndexForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPlayerIndexForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProduct`](../../docs/core_catalog/bindings/io.lm2#L3209)

  Получите продукт USB ID открытого джойстика, если таковой имеется.

  **Результат:** продукт USB ID выбранного джойстика или 0, если он недоступен.

  **Форма вызова [`SDL_GetJoystickProduct`](../../docs/core_catalog/bindings/io.lm2#L3209):**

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

  Источник: [SDL_joystick.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-877) · [Адаптер LMX: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3195) · [SDL_joystick.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-891) · [Адаптер LMX: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f122b33d8f32e12d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickProduct](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProduct) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProductForID`](../../docs/core_catalog/bindings/io.lm2#L1045)

  Приобретите джойстик USB ID, если таковой имеется.

  **Результат:** продукт USB ID выбранного джойстика. При вызове с недопустимым instance_id эта function возвращает 0.

  **Форма вызова [`SDL_GetJoystickProductForID`](../../docs/core_catalog/bindings/io.lm2#L1045):**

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

  Источник: [SDL_joystick.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-322) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016) · [SDL_joystick.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-339) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29982f6cafcfc69d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickProductForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProductForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProductVersion`](../../docs/core_catalog/bindings/io.lm2#L3216)

  Получите версию продукта открытого джойстика, если она доступна.

  **Результат:** версию продукта выбранного джойстика или 0, если она недоступна.

  **Форма вызова [`SDL_GetJoystickProductVersion`](../../docs/core_catalog/bindings/io.lm2#L3216):**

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

  Источник: [SDL_joystick.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-893) · [Адаптер LMX: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3195) · [SDL_joystick.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-907) · [Адаптер LMX: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91de7357981f4899).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickProductVersion](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProductVersion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L1053)

  Получите версию джойстика, если она доступна.

  **Результат:** версию продукта выбранного джойстика. При вызове с недопустимым instance_id эта function возвращает 0.

  **Форма вызова [`SDL_GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L1053):**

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

  Источник: [SDL_joystick.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-341) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016) · [SDL_joystick.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-358) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2876610c4ca4894e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickProductVersionForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProductVersionForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProperties`](../../docs/core_catalog/bindings/io.lm2#L3191)

  Получите свойства, связанные с джойстиком.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetJoystickProperties`](../../docs/core_catalog/bindings/io.lm2#L3191):**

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

  Источник: [SDL_joystick.c:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1941) · [SDL_joystick.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-746) · [Адаптер LMX: io.lm2:3184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5dc73301a26505d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickProperties](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickSerial`](../../docs/core_catalog/bindings/io.lm2#L3250)

  Получите серийный номер открытого джойстика, если таковой имеется.

  **Результат:** серийный номер выбранного джойстика или NULL, если он недоступен.

  **Форма вызова [`SDL_GetJoystickSerial`](../../docs/core_catalog/bindings/io.lm2#L3250):**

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

  Источник: [SDL_joystick.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-924) · [Адаптер LMX: io.lm2:3227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3227) · [SDL_joystick.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-937) · [Адаптер LMX: io.lm2:3227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03a0efe22766d595).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickSerial](https://wiki.libsdl.org/SDL3/SDL_GetJoystickSerial) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickType`](../../docs/core_catalog/bindings/io.lm2#L3180)

  Получить type открытого джойстика.

  **Результат:** SDL_JoystickType выбранного джойстика.

  **Форма вызова [`SDL_GetJoystickType`](../../docs/core_catalog/bindings/io.lm2#L3180):**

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

  Источник: [SDL_joystick.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-939) · [Адаптер LMX: io.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3173) · [SDL_joystick.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-951) · [Адаптер LMX: io.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fecb2efbedfa4200).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickType](https://wiki.libsdl.org/SDL3/SDL_GetJoystickType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickTypeForID`](../../docs/core_catalog/bindings/io.lm2#L1012)

  Получите type джойстика, если он доступен.

  **Результат:** SDL_JoystickType выбранного джойстика. При вызове с недопустимым instance_id эта function возвращает `SDL_JOYSTICK_TYPE_UNKNOWN`.

  **Форма вызова [`SDL_GetJoystickTypeForID`](../../docs/core_catalog/bindings/io.lm2#L1012):**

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

  Источник: [SDL_joystick.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-360) · [Адаптер LMX: io.lm2:1004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1004) · [SDL_joystick.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-377) · [Адаптер LMX: io.lm2:1004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1004)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4220d07413e7df9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickTypeForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickVendor`](../../docs/core_catalog/bindings/io.lm2#L3223)

  Получите у поставщика USB ID открытого джойстика, если таковой имеется.

  **Результат:** поставщик USB ID выбранного джойстика или 0, если он недоступен.

  **Форма вызова [`SDL_GetJoystickVendor`](../../docs/core_catalog/bindings/io.lm2#L3223):**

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

  Источник: [SDL_joystick.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-861) · [Адаптер LMX: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3195) · [SDL_joystick.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-875) · [Адаптер LMX: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a852fb263630303b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickVendor](https://wiki.libsdl.org/SDL3/SDL_GetJoystickVendor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickVendorForID`](../../docs/core_catalog/bindings/io.lm2#L1061)

  Приобретите джойстик USB у поставщика ID, если таковой имеется.

  **Результат:** поставщик USB ID выбранного джойстика. При вызове с недопустимым instance_id эта function возвращает 0.

  **Форма вызова [`SDL_GetJoystickVendorForID`](../../docs/core_catalog/bindings/io.lm2#L1061):**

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

  Источник: [SDL_joystick.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-303) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016) · [SDL_joystick.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-320) · [Адаптер LMX: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1016)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b761b66e8ffee13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetJoystickVendorForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickVendorForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickAxes`](../../docs/core_catalog/bindings/io.lm2#L3269)

  Получите количество элементов управления общей осью на джойстике.

  **Результат:** количество элементов управления осями/количество осей в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetNumJoystickAxes`](../../docs/core_catalog/bindings/io.lm2#L3269):**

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

  Источник: [SDL_joystick.c:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1672) · [SDL_joystick.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1000) · [Адаптер LMX: io.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5938cd522dc608fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumJoystickAxes](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickAxes) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetRealGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2846)

  Получите type открытого геймпада, игнорируя любые переопределения сопоставления.

  **Результат:** type геймпада или SDL_GAMEPAD_TYPE_UNKNOWN, если он недоступен.

  **Форма вызова [`SDL_GetRealGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2846):**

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

  Источник: [SDL_gamepad.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-881) · [Адаптер LMX: io.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2832) · [SDL_gamepad.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-894) · [Адаптер LMX: io.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2832)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0edb0043a8111fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRealGamepadType](https://wiki.libsdl.org/SDL3/SDL_GetRealGamepadType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L1000)

  Получите type геймпада, игнорируя любые переопределения сопоставления.

  **Результат:** type геймпада.

  **Форма вызова [`SDL_GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L1000):**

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

  Источник: [SDL_gamepad.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-704) · [Адаптер LMX: io.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-986) · [SDL_gamepad.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-720) · [Адаптер LMX: io.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94ed8509d0675649).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRealGamepadTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetRealGamepadTypeForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1953)

  Установите index игрока открытого геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1953):**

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

  Источник: [SDL_gamepad.c:4052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4052) · [SDL_gamepad.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-912) · [Адаптер LMX: io.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1943)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3780d3a1e7ef9100).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetGamepadPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_SetGamepadPlayerIndex) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2308)

  Установите index игрока открытого джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2308):**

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

  Источник: [SDL_joystick.c:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2027) · [SDL_joystick.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-825) · [Адаптер LMX: io.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2298)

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

- [`io\input\IsJoystickHaptic`](../../docs/core_catalog/bindings/io.lm2#L3301)

  Запросите, есть ли у джойстика тактильные функции.

  **Результат:** true, если джойстик тактильный, или false, если нет.

  **Форма вызова [`SDL_IsJoystickHaptic`](../../docs/core_catalog/bindings/io.lm2#L3301):**

  ```lm2
  io\input\sdl\IsJoystickHaptic(input_joystick)
  ```

  <a id="worked-capi_38c0711c98c8cdf9"></a>
  **Пример на LMX · `SDL_IsJoystickHaptic`**

  Сохраним ответ `IsJoystickHaptic` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\IsJoystickHaptic(joystick)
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

  Источник: [SDL_haptic.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1080) · [Адаптер LMX: io.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3294) · [SDL_haptic.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1090) · [Адаптер LMX: io.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3294)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38c0711c98c8cdf9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_IsJoystickHaptic](https://wiki.libsdl.org/SDL3/SDL_IsJoystickHaptic) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenHapticFromJoystick`](../../docs/core_catalog/bindings/io.lm2#L3321)

  Откройте тактильное устройство для использования с джойстика.

  **Результат:** действительный идентификатор тактильного устройства в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenHapticFromJoystick`](../../docs/core_catalog/bindings/io.lm2#L3321):**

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

  Источник: [SDL_haptic.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1092) · [Адаптер LMX: io.lm2:3313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3313) · [SDL_haptic.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1112) · [Адаптер LMX: io.lm2:3313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3313)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bb58242c8fe1733).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenHapticFromJoystick](https://wiki.libsdl.org/SDL3/SDL_OpenHapticFromJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleGamepad`](../../docs/core_catalog/bindings/io.lm2#L1906)

  Запустите эффект грохота на геймпаде.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RumbleGamepad`](../../docs/core_catalog/bindings/io.lm2#L1906):**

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

  Источник: [SDL_gamepad.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1514) · [Адаптер LMX: io.lm2:1894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1894) · [SDL_gamepad.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1536) · [Адаптер LMX: io.lm2:1894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1894)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_133c339339da6643).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RumbleGamepad](https://wiki.libsdl.org/SDL3/SDL_RumbleGamepad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleGamepadTriggers`](../../docs/core_catalog/bindings/io.lm2#L1890)

  Запустите эффект грохота в триггерах геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RumbleGamepadTriggers`](../../docs/core_catalog/bindings/io.lm2#L1890):**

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

  Источник: [SDL_gamepad.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1538) · [Адаптер LMX: io.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1878) · [SDL_gamepad.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1566) · [Адаптер LMX: io.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1878)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff5f82670245eaa3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RumbleGamepadTriggers](https://wiki.libsdl.org/SDL3/SDL_RumbleGamepadTriggers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleJoystick`](../../docs/core_catalog/bindings/io.lm2#L2221)

  Запустите эффект грохота.

  **Результат:** true или false, если этот джойстик не поддерживает функцию Rumble.

  **Форма вызова [`SDL_RumbleJoystick`](../../docs/core_catalog/bindings/io.lm2#L2221):**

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

  Источник: [SDL_joystick.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1238) · [Адаптер LMX: io.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2209) · [SDL_joystick.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1259) · [Адаптер LMX: io.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2209)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0975cf82240c5c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RumbleJoystick](https://wiki.libsdl.org/SDL3/SDL_RumbleJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleJoystickTriggers`](../../docs/core_catalog/bindings/io.lm2#L2205)

  Запустите эффект грохота в триггерах джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RumbleJoystickTriggers`](../../docs/core_catalog/bindings/io.lm2#L2205):**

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

  Источник: [SDL_joystick.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1261) · [Адаптер LMX: io.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2193) · [SDL_joystick.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1290) · [Адаптер LMX: io.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13974f2aa8917344).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RumbleJoystickTriggers](https://wiki.libsdl.org/SDL3/SDL_RumbleJoystickTriggers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SendGamepadEffect`](../../docs/core_catalog/bindings/io.lm2#L1938)

  Отправьте packet эффектов, специфичный для геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SendGamepadEffect`](../../docs/core_catalog/bindings/io.lm2#L1938):**

  ```lm2
  io\input\sdl\SendGamepadEffect(input_gamepad input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gamepad.c:4293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-4293)

  Источник: [SDL_gamepad.h:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1590) · [Адаптер LMX: io.lm2:1927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1927) · [SDL_gamepad.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1603) · [Адаптер LMX: io.lm2:1927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1927)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f422bde2c52a61ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SendGamepadEffect](https://wiki.libsdl.org/SDL3/SDL_SendGamepadEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SendJoystickEffect`](../../docs/core_catalog/bindings/io.lm2#L2253)

  Отправьте packet эффектов, специфичный для джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SendJoystickEffect`](../../docs/core_catalog/bindings/io.lm2#L2253):**

  ```lm2
  io\input\sdl\SendJoystickEffect(input_joystick input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_joystick.c:2160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-2160)

  Источник: [SDL_joystick.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1314) · [Адаптер LMX: io.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2242) · [SDL_joystick.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1327) · [Адаптер LMX: io.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2242)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5c220499288a176).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SendJoystickEffect](https://wiki.libsdl.org/SDL3/SDL_SendJoystickEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadLED`](../../docs/core_catalog/bindings/io.lm2#L1922)

  Обновите цвет LED геймпада.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetGamepadLED`](../../docs/core_catalog/bindings/io.lm2#L1922):**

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

  Источник: [SDL_gamepad.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1568) · [Адаптер LMX: io.lm2:1911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1911) · [SDL_gamepad.h:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1588) · [Адаптер LMX: io.lm2:1911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1911)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5bc03635a40680af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetGamepadLED](https://wiki.libsdl.org/SDL3/SDL_SetGamepadLED) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickLED`](../../docs/core_catalog/bindings/io.lm2#L2237)

  Обновите цвет LED джойстика.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetJoystickLED`](../../docs/core_catalog/bindings/io.lm2#L2237):**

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

  Источник: [SDL_joystick.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1292) · [Адаптер LMX: io.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2226) · [SDL_joystick.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1312) · [Адаптер LMX: io.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81e79a5898f90c5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetJoystickLED](https://wiki.libsdl.org/SDL3/SDL_SetJoystickLED) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Instance_id — SDL_JoystickID устройства; Open возвращает открытый gamepad или joystick для следующих операций.

- [`io\input\OpenGamepad`](../../docs/core_catalog/bindings/io.lm2#L1160)

  Откройте геймпад для использования.

  **Результат:** идентификатор геймпада или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenGamepad`](../../docs/core_catalog/bindings/io.lm2#L1160):**

  ```lm2
  io\input\sdl\OpenGamepad(input_instance_id)
  ```

  <a id="worked-capi_af464113b3c0a0a6"></a>
  **Пример на LMX · `SDL_OpenGamepad`**

  Сохраним адрес, возвращённый `OpenGamepad`, и проверим его перед обращением к данным.

  ```lm2
  address :@io\input\sdl\SDL_Gamepad io\input\sdl\OpenGamepad(instance_id)
  hasAddress :int (address != 0)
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

  Источник: [SDL_gamepad.c:3321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=ru#line-3321) · [SDL_gamepad.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-740) · [Адаптер LMX: io.lm2:1145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af464113b3c0a0a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenGamepad](https://wiki.libsdl.org/SDL3/SDL_OpenGamepad) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenJoystick`](../../docs/core_catalog/bindings/io.lm2#L1179)

  Откройте джойстик для использования.

  **Результат:** идентификатор джойстика или NULL в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenJoystick`](../../docs/core_catalog/bindings/io.lm2#L1179):**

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

  Источник: [SDL_joystick.c:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=ru#line-1323) · [SDL_joystick.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-379) · [Адаптер LMX: io.lm2:1164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3aea13bbcf7d101f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Игровой контроллер](https://ru.wikipedia.org/wiki/%D0%98%D0%B3%D1%80%D0%BE%D0%B2%D0%BE%D0%B9_%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D0%BB%D0%B5%D1%80) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenJoystick](https://wiki.libsdl.org/SDL3/SDL_OpenJoystick) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Enabled включает или выключает события gamepad либо joystick.

- [`io\input\SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2592)

  Установите состояние обработки событий геймпада.

  **Форма вызова [`SDL_SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2592):**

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

  Источник: [SDL_gamepad.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1092) · [Адаптер LMX: io.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2587) · [SDL_gamepad.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=ru#line-1107) · [Адаптер LMX: io.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c671e049c82e9ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetGamepadEventsEnabled](https://wiki.libsdl.org/SDL3/SDL_SetGamepadEventsEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2598)

  Установите состояние обработки событий джойстика.

  **Форма вызова [`SDL_SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2598):**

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

  Источник: [SDL_joystick.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1081) · [Адаптер LMX: io.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2587) · [SDL_joystick.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=ru#line-1097) · [Адаптер LMX: io.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2587)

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

- [`io\input\GetPenDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1250)

  Получите type устройства данного пера.

  **Результат:** type устройства данного пера или SDL_PEN_DEVICE_TYPE_INVALID в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetPenDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1250):**

  ```lm2
  io\input\sdl\GetPenDeviceType(input_instance_id)
  ```

  <a id="worked-capi_f884441ba237fe30"></a>
  **Пример на LMX · `SDL_GetPenDeviceType`**

  Соберём входные данные для `GetPenDeviceType` в одном описании метода.

  ```lm2
  ReadGetPenDeviceType:
      instance_id :io\input\sdl\SDL_PenID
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

  Источник: [SDL_pen.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pen.h&lang=ru#line-175) · [Адаптер LMX: io.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1242) · [SDL_pen.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pen.h&lang=ru#line-189) · [Адаптер LMX: io.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1242)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f884441ba237fe30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPenDeviceType](https://wiki.libsdl.org/SDL3/SDL_GetPenDeviceType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchDeviceName`](../../docs/core_catalog/bindings/io.lm2#L1298)

  Получите имя сенсорного устройства, сообщенное драйвером.

  **Результат:** коснитесь имени устройства или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetTouchDeviceName`](../../docs/core_catalog/bindings/io.lm2#L1298):**

  ```lm2
  io\input\sdl\GetTouchDeviceName(input_touchID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_touch.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_touch.c&lang=ru#line-148)

  Источник: [SDL_touch.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=ru#line-142) · [Адаптер LMX: io.lm2:1291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1291) · [SDL_touch.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=ru#line-151) · [Адаптер LMX: io.lm2:1291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1a71271f71b8bf9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сенсорный экран](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BD%D1%81%D0%BE%D1%80%D0%BD%D1%8B%D0%B9_%D1%8D%D0%BA%D1%80%D0%B0%D0%BD) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTouchDeviceName](https://wiki.libsdl.org/SDL3/SDL_GetTouchDeviceName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1287)

  Получить type данного сенсорного устройства.

  **Результат:** type сенсорного устройства.

  **Форма вызова [`SDL_GetTouchDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1287):**

  ```lm2
  io\input\sdl\GetTouchDeviceType(input_touchID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_touch.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_touch.c&lang=ru#line-164)

  Источник: [SDL_touch.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=ru#line-153) · [Адаптер LMX: io.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1280) · [SDL_touch.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=ru#line-161) · [Адаптер LMX: io.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1280)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78c6b92fdee32699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сенсорный экран](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BD%D1%81%D0%BE%D1%80%D0%BD%D1%8B%D0%B9_%D1%8D%D0%BA%D1%80%D0%B0%D0%BD) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTouchDeviceType](https://wiki.libsdl.org/SDL3/SDL_GetTouchDeviceType) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchDevices`](../../docs/core_catalog/bindings/io.lm2#L3503)

  Получите список зарегистрированных сенсорных устройств.

  **Результат:** Array ID touch device, завершающийся 0, либо NULL при ошибке; для подробностей вызовите SDL_GetError(). Когда array больше не нужен, освободите его с помощью SDL_free().

  **Форма вызова [`SDL_GetTouchDevices`](../../docs/core_catalog/bindings/io.lm2#L3503):**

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

  Источник: [SDL_touch.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=ru#line-125) · [Адаптер LMX: io.lm2:3495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3495) · [SDL_touch.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=ru#line-140) · [Адаптер LMX: io.lm2:3495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3495)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_511c2baf8f868b93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сенсорный экран](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BD%D1%81%D0%BE%D1%80%D0%BD%D1%8B%D0%B9_%D1%8D%D0%BA%D1%80%D0%B0%D0%BD) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTouchDevices](https://wiki.libsdl.org/SDL3/SDL_GetTouchDevices) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchFingers`](../../docs/core_catalog/bindings/io.lm2#L1639)

  Получите список активных пальцев для данного сенсорного устройства.

  **Результат:** завершенный array pointer NULL SDL_Finger или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetTouchFingers`](../../docs/core_catalog/bindings/io.lm2#L1639):**

  ```lm2
  io\input\sdl\GetTouchFingers(input_touchID input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_touch.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_touch.c&lang=ru#line-204)

  Источник: [SDL_touch.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=ru#line-163) · [Адаптер LMX: io.lm2:1629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1629) · [SDL_touch.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=ru#line-176) · [Адаптер LMX: io.lm2:1629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1629)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dea12a31209940d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сенсорный экран](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BD%D1%81%D0%BE%D1%80%D0%BD%D1%8B%D0%B9_%D1%8D%D0%BA%D1%80%D0%B0%D0%BD) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTouchFingers](https://wiki.libsdl.org/SDL3/SDL_GetTouchFingers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenHaptic`](../../docs/core_catalog/bindings/io.lm2#L962)

  Откройте тактильное устройство для использования.

  **Результат:** идентификатор устройства или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenHaptic`](../../docs/core_catalog/bindings/io.lm2#L962):**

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

  Источник: [SDL_haptic.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-994) · [Адаптер LMX: io.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-947) · [SDL_haptic.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1017) · [Адаптер LMX: io.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-947)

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

- [`io\input\CloseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3132)

  Закройте тактильное устройство, ранее открытое с помощью SDL_OpenHaptic().

  **Форма вызова [`SDL_CloseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3132):**

  ```lm2
  io\input\sdl\CloseHaptic(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenHaptic

  </details>

  **Реализация C:** [SDL_haptic.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-419)

  Источник: [SDL_haptic.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1114) · [Адаптер LMX: io.lm2:3127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3127) · [SDL_haptic.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1123) · [Адаптер LMX: io.lm2:3127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3127)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_285392b2b96301fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseHaptic](https://wiki.libsdl.org/SDL3/SDL_CloseHaptic) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2141)

  Создайте новый тактильный эффект на указанном устройстве.

  **Результат:** ID — эффект в случае успеха или -1 — в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2141):**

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

  Источник: [SDL_haptic.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1201) · [Адаптер LMX: io.lm2:2131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2131) · [SDL_haptic.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1216) · [Адаптер LMX: io.lm2:2131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2131)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a75d9d2771bfaf47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateHapticEffect](https://wiki.libsdl.org/SDL3/SDL_CreateHapticEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\DestroyHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2051)

  Уничтожьте тактильный эффект на устройстве.

  **Форма вызова [`SDL_DestroyHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2051):**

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

  Источник: [SDL_haptic.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1279) · [Адаптер LMX: io.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2044) · [SDL_haptic.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1292) · [Адаптер LMX: io.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2044)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67711fe8d7e2826f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyHapticEffect](https://wiki.libsdl.org/SDL3/SDL_DestroyHapticEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticEffectStatus`](../../docs/core_catalog/bindings/io.lm2#L2032)

  Получите статус текущего эффекта на указанном тактильном устройстве.

  **Результат:** true, если он играет, false, если он не воспроизводится или тактильный статус не поддерживается.

  **Форма вызова [`SDL_GetHapticEffectStatus`](../../docs/core_catalog/bindings/io.lm2#L2032):**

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

  Источник: [SDL_haptic.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1294) · [Адаптер LMX: io.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2023) · [SDL_haptic.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1308) · [Адаптер LMX: io.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2023)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7d2ea2a93ab7a06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticEffectStatus](https://wiki.libsdl.org/SDL3/SDL_GetHapticEffectStatus) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticFeatures`](../../docs/core_catalog/bindings/io.lm2#L3038)

  Получите побитовую информацию о поддерживаемых функциях тактильного устройства.

  **Результат:** список поддерживаемых тактильных функций в поразрядном виде (OR) или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetHapticFeatures`](../../docs/core_catalog/bindings/io.lm2#L3038):**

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

  Источник: [SDL_haptic.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1159) · [Адаптер LMX: io.lm2:3030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3030) · [SDL_haptic.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1171) · [Адаптер LMX: io.lm2:3030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3030)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ab5db84d8b5c7da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticFeatures](https://wiki.libsdl.org/SDL3/SDL_GetHapticFeatures) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticFromID`](../../docs/core_catalog/bindings/io.lm2#L955)

  Получите SDL_Haptic, связанный с instance ID, если он был открыт.

  **Результат:** SDL_Haptic в случае успеха или NULL в случае неудачи или если он еще не был открыт; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetHapticFromID`](../../docs/core_catalog/bindings/io.lm2#L955):**

  ```lm2
  io\input\sdl\GetHapticFromID(input_instance_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_haptic.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-255)

  Источник: [SDL_haptic.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1020) · [Адаптер LMX: io.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-947) · [SDL_haptic.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1029) · [Адаптер LMX: io.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-947)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48c2248d54691fbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticFromID](https://wiki.libsdl.org/SDL3/SDL_GetHapticFromID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticID`](../../docs/core_catalog/bindings/io.lm2#L3026)

  Получите instance ID открытого тактильного устройства.

  **Результат:** instance ID указанного тактильного устройства в случае успеха или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetHapticID`](../../docs/core_catalog/bindings/io.lm2#L3026):**

  ```lm2
  io\input\sdl\GetHapticID(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_haptic.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-267)

  Источник: [SDL_haptic.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1031) · [Адаптер LMX: io.lm2:3018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3018) · [SDL_haptic.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1040) · [Адаптер LMX: io.lm2:3018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3018)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64c10fdf0df8a7d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticID](https://wiki.libsdl.org/SDL3/SDL_GetHapticID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticName`](../../docs/core_catalog/bindings/io.lm2#L3050)

  Получите имя тактильного устройства, зависящее от реализации.

  **Результат:** имя выбранного тактильного устройства. Если имя не найдено, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetHapticName`](../../docs/core_catalog/bindings/io.lm2#L3050):**

  ```lm2
  io\input\sdl\GetHapticName(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetHapticNameForID

  </details>

  **Реализация C:** [SDL_haptic.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-274)

  Источник: [SDL_haptic.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1042) · [Адаптер LMX: io.lm2:3042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3042) · [SDL_haptic.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1054) · [Адаптер LMX: io.lm2:3042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3042)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65b5745b1b38b5cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticName](https://wiki.libsdl.org/SDL3/SDL_GetHapticName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticNameForID`](../../docs/core_catalog/bindings/io.lm2#L943)

  Получите имя тактильного устройства, зависящее от реализации.

  **Результат:** имя выбранного тактильного устройства. Если имя не найдено, эта function возвращает NULL; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetHapticNameForID`](../../docs/core_catalog/bindings/io.lm2#L943):**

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

  Источник: [SDL_haptic.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-977) · [Адаптер LMX: io.lm2:935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-935) · [SDL_haptic.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-992) · [Адаптер LMX: io.lm2:935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-935)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_694784dcc4a04800).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHapticNameForID](https://wiki.libsdl.org/SDL3/SDL_GetHapticNameForID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHaptics`](../../docs/core_catalog/bindings/io.lm2#L3447)

  Получите список подключенных в данный момент тактильных устройств.

  **Результат:** array ID instance haptic devices, завершающийся 0, либо NULL при ошибке; дополнительные сведения можно получить вызовом SDL_GetError(). Когда array больше не нужен, его следует освободить через SDL_free().

  **Форма вызова [`SDL_GetHaptics`](../../docs/core_catalog/bindings/io.lm2#L3447):**

  ```lm2
  io\input\sdl\GetHaptics(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenHaptic

  </details>

  **Реализация C:** [SDL_haptic.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-150)

  Источник: [SDL_haptic.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-962) · [Адаптер LMX: io.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3439) · [SDL_haptic.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-975) · [Адаптер LMX: io.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3439)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9931ee5c750dd881).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetHaptics](https://wiki.libsdl.org/SDL3/SDL_GetHaptics) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMaxHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3062)

  Получите количество эффектов, которые может сохранить тактильное устройство.

  **Результат:** количество эффектов, которые тактильное устройство может сохранить, или отрицательный error code в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetMaxHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3062):**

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

  Источник: [SDL_haptic.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1125) · [Адаптер LMX: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3054) · [SDL_haptic.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1141) · [Адаптер LMX: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0555cbb375441985).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMaxHapticEffects](https://wiki.libsdl.org/SDL3/SDL_GetMaxHapticEffects) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/io.lm2#L3070)

  Получите количество эффектов, которые тактильное устройство может воспроизводить одновременно.

  **Результат:** количество эффектов, которые тактильное устройство может воспроизводить одновременно, или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/io.lm2#L3070):**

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

  Источник: [SDL_haptic.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1143) · [Адаптер LMX: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3054) · [SDL_haptic.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1157) · [Адаптер LMX: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6cb1713200dacae8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMaxHapticEffectsPlaying](https://wiki.libsdl.org/SDL3/SDL_GetMaxHapticEffectsPlaying) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumHapticAxes`](../../docs/core_catalog/bindings/io.lm2#L3077)

  Получите количество тактильных осей, которые имеет устройство.

  **Результат:** количество осей в случае успеха или -1 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetNumHapticAxes`](../../docs/core_catalog/bindings/io.lm2#L3077):**

  ```lm2
  io\input\sdl\GetNumHapticAxes(input_haptic)
  ```

  <a id="worked-capi_593e02531011d9ea"></a>
  **Пример на LMX · `SDL_GetNumHapticAxes`**

  Для эффекта с направлением на плоскости нужны хотя бы две оси. Проверим открытое устройство обратной связи.

  ```lm2
  int:
      axes := io\input\sdl\GetNumHapticAxes(device)
      enoughAxes := axes >= 2
      failed := axes < 0
  ```

  Значения 0 и 1 означают, что осей мало. При −1 запрос завершился ошибкой и число осей неизвестно.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество тактильных осей может быть полезно при работе с эффектом SDL_HapticDirection.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_haptic.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-504)

  Источник: [SDL_haptic.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1173) · [Адаптер LMX: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3054) · [SDL_haptic.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1185) · [Адаптер LMX: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_593e02531011d9ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumHapticAxes](https://wiki.libsdl.org/SDL3/SDL_GetNumHapticAxes) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HapticEffectSupported`](../../docs/core_catalog/bindings/io.lm2#L2154)

  Проверьте, поддерживается ли эффект тактильным устройством.

  **Результат:** true, если эффект поддерживается, или false, если нет.

  **Форма вызова [`SDL_HapticEffectSupported`](../../docs/core_catalog/bindings/io.lm2#L2154):**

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

  Источник: [SDL_haptic.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1187) · [Адаптер LMX: io.lm2:2145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2145) · [SDL_haptic.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1199) · [Адаптер LMX: io.lm2:2145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f23f865b408f231).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HapticEffectSupported](https://wiki.libsdl.org/SDL3/SDL_HapticEffectSupported) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HapticRumbleSupported`](../../docs/core_catalog/bindings/io.lm2#L3088)

  Проверьте, поддерживается ли вибрация на тактильном устройстве.

  **Результат:** true, если эффект поддерживается, или false, если нет.

  **Форма вызова [`SDL_HapticRumbleSupported`](../../docs/core_catalog/bindings/io.lm2#L3088):**

  ```lm2
  io\input\sdl\HapticRumbleSupported(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_InitHapticRumble

  </details>

  **Реализация C:** [SDL_haptic.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-809)

  Источник: [SDL_haptic.h:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1399) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081) · [SDL_haptic.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1409) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_137e73cd06c206eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HapticRumbleSupported](https://wiki.libsdl.org/SDL3/SDL_HapticRumbleSupported) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\InitHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3095)

  Инициализируйте тактильное устройство для простого воспроизведения грохота.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_InitHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3095):**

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

  Источник: [SDL_haptic.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1411) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081) · [SDL_haptic.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1424) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_580111508b3dddfb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_InitHapticRumble](https://wiki.libsdl.org/SDL3/SDL_InitHapticRumble) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PauseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3102)

  Приостановите тактильное устройство.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_PauseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3102):**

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

  Источник: [SDL_haptic.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1351) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081) · [SDL_haptic.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1368) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ea5d0c1d0d6e730).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PauseHaptic](https://wiki.libsdl.org/SDL3/SDL_PauseHaptic) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PlayHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L2099)

  Запустите простой эффект грохота на тактильном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_PlayHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L2099):**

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

  Источник: [SDL_haptic.h:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1426) · [Адаптер LMX: io.lm2:2088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2088) · [SDL_haptic.h:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1440) · [Адаптер LMX: io.lm2:2088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10761a15d4011f6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PlayHapticRumble](https://wiki.libsdl.org/SDL3/SDL_PlayHapticRumble) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ResumeHaptic`](../../docs/core_catalog/bindings/io.lm2#L3109)

  Возобновите работу тактильного устройства.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ResumeHaptic`](../../docs/core_catalog/bindings/io.lm2#L3109):**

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

  Источник: [SDL_haptic.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1370) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081) · [SDL_haptic.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1383) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a751681b640e5578).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ResumeHaptic](https://wiki.libsdl.org/SDL3/SDL_ResumeHaptic) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RunHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2067)

  Запустите тактильный эффект на связанном с ним тактильном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RunHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2067):**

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

  Источник: [SDL_haptic.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1240) · [Адаптер LMX: io.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2056) · [SDL_haptic.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1262) · [Адаптер LMX: io.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2056)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8da82d7fdebffd84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RunHapticEffect](https://wiki.libsdl.org/SDL3/SDL_RunHapticEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetHapticAutocenter`](../../docs/core_catalog/bindings/io.lm2#L2113)

  Установите глобальный автоцентр устройства.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetHapticAutocenter`](../../docs/core_catalog/bindings/io.lm2#L2113):**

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

  Источник: [SDL_haptic.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1332) · [Адаптер LMX: io.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2104) · [SDL_haptic.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1349) · [Адаптер LMX: io.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b7bf5611f1e56ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetHapticAutocenter](https://wiki.libsdl.org/SDL3/SDL_SetHapticAutocenter) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetHapticGain`](../../docs/core_catalog/bindings/io.lm2#L2126)

  Установите глобальное усиление указанного тактильного устройства.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetHapticGain`](../../docs/core_catalog/bindings/io.lm2#L2126):**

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

  Источник: [SDL_haptic.h:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1310) · [Адаптер LMX: io.lm2:2117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2117) · [SDL_haptic.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1330) · [Адаптер LMX: io.lm2:2117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c68448b042a02dca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetHapticGain](https://wiki.libsdl.org/SDL3/SDL_SetHapticGain) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2040)

  Остановите тактильный эффект на связанном с ним тактильном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StopHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2040):**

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

  Источник: [SDL_haptic.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1264) · [Адаптер LMX: io.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2023) · [SDL_haptic.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1277) · [Адаптер LMX: io.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2023)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea0dbd71c3b9a824).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StopHapticEffect](https://wiki.libsdl.org/SDL3/SDL_StopHapticEffect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3116)

  Остановите все воспроизводимые в данный момент эффекты на тактильном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StopHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3116):**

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

  Источник: [SDL_haptic.h:1385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1385) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081) · [SDL_haptic.h:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1397) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2897dcbc1a784f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StopHapticEffects](https://wiki.libsdl.org/SDL3/SDL_StopHapticEffects) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3123)

  Остановите простой грохот на тактильном устройстве.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StopHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3123):**

  ```lm2
  io\input\sdl\StopHapticRumble(input_haptic)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PlayHapticRumble

  </details>

  **Реализация C:** [SDL_haptic.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=ru#line-890)

  Источник: [SDL_haptic.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1442) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081) · [SDL_haptic.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1453) · [Адаптер LMX: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca6b3636c66a6d00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StopHapticRumble](https://wiki.libsdl.org/SDL3/SDL_StopHapticRumble) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UpdateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2083)

  Обновите свойства эффекта.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_UpdateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2083):**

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

  Источник: [SDL_haptic.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1218) · [Адаптер LMX: io.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2072) · [SDL_haptic.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=ru#line-1238) · [Адаптер LMX: io.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2072)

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

- [`io\input\AddEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1493)

  Добавьте callback, который будет запускаться при добавлении события в queue событий.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_AddEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1493):**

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

  Источник: [SDL_events.h:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1484) · [Адаптер LMX: io.lm2:1484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1484) · [SDL_events.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1514) · [Адаптер LMX: io.lm2:1484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ae8a6736044ea35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddEventWatch](https://wiki.libsdl.org/SDL3/SDL_AddEventWatch) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\EventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1332)

  Запросить состояние обработки событий по type.

  **Результат:** true, если событие обрабатывается, в противном случае — false.

  **Форма вызова [`SDL_EventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1332):**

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

  Источник: [SDL_events.h:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1567) · [Адаптер LMX: io.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1325) · [SDL_events.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1579) · [Адаптер LMX: io.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1325)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_babbe865a77727f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EventEnabled](https://wiki.libsdl.org/SDL3/SDL_EventEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\FilterEvents`](../../docs/core_catalog/bindings/io.lm2#L1505)

  Запустите определенную function фильтра в текущей queue событий, удалив все события, для которых фильтр возвращает false.

  **Форма вызова [`SDL_FilterEvents`](../../docs/core_catalog/bindings/io.lm2#L1505):**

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

  Источник: [SDL_events.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1533) · [Адаптер LMX: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1497) · [SDL_events.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1551) · [Адаптер LMX: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1497)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54c37e9e35951ec0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FilterEvents](https://wiki.libsdl.org/SDL3/SDL_FilterEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\FlushEvent`](../../docs/core_catalog/bindings/io.lm2#L1348)

  Удалить события определенного type из queue событий.

  **Форма вызова [`SDL_FlushEvent`](../../docs/core_catalog/bindings/io.lm2#L1348):**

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

  Источник: [SDL_events.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1206) · [Адаптер LMX: io.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1343) · [SDL_events.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1232) · [Адаптер LMX: io.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1343)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ea0394de74c562e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FlushEvent](https://wiki.libsdl.org/SDL3/SDL_FlushEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\FlushEvents`](../../docs/core_catalog/bindings/io.lm2#L1321)

  Удаление событий различных type из queue событий.

  **Форма вызова [`SDL_FlushEvents`](../../docs/core_catalog/bindings/io.lm2#L1321):**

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

  Источник: [SDL_events.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1234) · [Адаптер LMX: io.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1315) · [SDL_events.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1259) · [Адаптер LMX: io.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1315)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf51a0522001531f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FlushEvents](https://wiki.libsdl.org/SDL3/SDL_FlushEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasEvent`](../../docs/core_catalog/bindings/io.lm2#L1339)

  Проверьте наличие определенного type событий в queue событий.

  **Результат:** true, если события, соответствующие `type`, присутствуют, или false, если события, соответствующие `type`, отсутствуют.

  **Форма вызова [`SDL_HasEvent`](../../docs/core_catalog/bindings/io.lm2#L1339):**

  ```lm2
  io\input\sdl\HasEvent(input_type)
  ```

  <a id="worked-capi_065ff86cf84b71c3"></a>
  **Пример на LMX · `SDL_HasEvent`**

  Сохраним ответ `HasEvent` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\HasEvent(givenType)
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

  Источник: [SDL_events.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1167) · [Адаптер LMX: io.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1325) · [SDL_events.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1183) · [Адаптер LMX: io.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1325)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_065ff86cf84b71c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasEvent](https://wiki.libsdl.org/SDL3/SDL_HasEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasEvents`](../../docs/core_catalog/bindings/io.lm2#L1311)

  Проверьте наличие определенных type событий в queue событий.

  **Результат:** true, если присутствуют события type >= `minType` и <= `maxType`, или false, если нет.

  **Форма вызова [`SDL_HasEvents`](../../docs/core_catalog/bindings/io.lm2#L1311):**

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

  Источник: [SDL_events.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1186) · [Адаптер LMX: io.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1303) · [SDL_events.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1204) · [Адаптер LMX: io.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d1fe25aee6f86df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasEvents](https://wiki.libsdl.org/SDL3/SDL_HasEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PeepEvents`](../../docs/core_catalog/bindings/io.lm2#L1716)

  Проверьте queue событий на наличие сообщений и при необходимости верните их.

  **Результат:** количество фактически сохраненных событий или -1 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_PeepEvents`](../../docs/core_catalog/bindings/io.lm2#L1716):**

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

  Источник: [SDL_events.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1122) · [Адаптер LMX: io.lm2:1700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1700) · [SDL_events.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1164) · [Адаптер LMX: io.lm2:1700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1700)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e16c1015b65b7daa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PeepEvents](https://wiki.libsdl.org/SDL3/SDL_PeepEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PollEvent`](../../docs/core_catalog/bindings/io.lm2#L2811)

  Опрос на предстоящие события.

  **Результат:** true, если произошло событие, или false, если таковых нет.

  **Форма вызова [`SDL_PollEvent`](../../docs/core_catalog/bindings/io.lm2#L2811):**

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

  Источник: [SDL_events.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=ru#line-1548) · [SDL_events.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1261) · [Адаптер LMX: io.lm2:2804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5292c08aae2ce79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PollEvent](https://wiki.libsdl.org/SDL3/SDL_PollEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PumpEvents`](../../docs/core_catalog/bindings/io.lm2#L2754)

  Прокачивайте event loop, собирая события с устройств ввода.

  **Форма вызова [`SDL_PumpEvents`](../../docs/core_catalog/bindings/io.lm2#L2754):**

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

  Источник: [SDL_events.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1086) · [Адаптер LMX: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2743) · [SDL_events.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1106) · [Адаптер LMX: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2743)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_736c81f87746ff71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PumpEvents](https://wiki.libsdl.org/SDL3/SDL_PumpEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PushEvent`](../../docs/core_catalog/bindings/io.lm2#L2819)

  Добавьте событие в queue событий.

  **Результат:** true в случае успеха, false, если событие было отфильтровано или в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Распространенной причиной ошибки является переполнение queue событий.

  **Форма вызова [`SDL_PushEvent`](../../docs/core_catalog/bindings/io.lm2#L2819):**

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

  Источник: [SDL_events.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1366) · [Адаптер LMX: io.lm2:2804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2804) · [SDL_events.h:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1398) · [Адаптер LMX: io.lm2:2804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ea876a78131ed96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PushEvent](https://wiki.libsdl.org/SDL3/SDL_PushEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RegisterEvents`](../../docs/core_catalog/bindings/io.lm2#L1457)

  Выделите набор пользовательских событий и верните начальный номер события для этого набора событий.

  **Результат:** номер начального события или 0, если число событий недопустимо или если осталось недостаточно пользовательских событий.

  **Форма вызова [`SDL_RegisterEvents`](../../docs/core_catalog/bindings/io.lm2#L1457):**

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

  Источник: [SDL_events.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1581) · [Адаптер LMX: io.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1449) · [SDL_events.h:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1595) · [Адаптер LMX: io.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5dab8dfc6cadd020).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RegisterEvents](https://wiki.libsdl.org/SDL3/SDL_RegisterEvents) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RemoveEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1512)

  Удалите callback наблюдения за событиями, добавленный с помощью SDL_AddEventWatch().

  **Форма вызова [`SDL_RemoveEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1512):**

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

  Источник: [SDL_events.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1516) · [Адаптер LMX: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1497) · [SDL_events.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1531) · [Адаптер LMX: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1497)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ea16714a2a148ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RemoveEventWatch](https://wiki.libsdl.org/SDL3/SDL_RemoveEventWatch) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WaitEvent`](../../docs/core_catalog/bindings/io.lm2#L2827)

  Подождите бесконечно до следующего доступного события.

  **Результат:** true в случае успеха или false, если во время ожидания событий произошла ошибка; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitEvent`](../../docs/core_catalog/bindings/io.lm2#L2827):**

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

  Источник: [SDL_events.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1312) · [Адаптер LMX: io.lm2:2804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2804) · [SDL_events.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1334) · [Адаптер LMX: io.lm2:2804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b53ce09f63b4cb45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WaitEvent](https://wiki.libsdl.org/SDL3/SDL_WaitEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WaitEventTimeout`](../../docs/core_catalog/bindings/io.lm2#L1695)

  Дождитесь указанного timeout (в миллисекундах) для следующего доступного события.

  **Результат:** true, если произошло событие, или false, если timeout истек, а событий нет.

  **Форма вызова [`SDL_WaitEventTimeout`](../../docs/core_catalog/bindings/io.lm2#L1695):**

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

  Источник: [SDL_events.h:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1336) · [Адаптер LMX: io.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1686) · [SDL_events.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1364) · [Адаптер LMX: io.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1686)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_063d8839948c4b71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WaitEventTimeout](https://wiki.libsdl.org/SDL3/SDL_WaitEventTimeout) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `event`, `buf`, `buflen` | Event — входное событие. GetEventDescription записывает его описание в buf ёмкостью buflen байтов; GetWindowFromEvent возвращает связанное окно. |
| `filter`, `userdata` | Выходные указатели для установленного фильтра событий и данных, передаваемых ему. |

- [`io\input\GetEventDescription`](../../docs/core_catalog/bindings/io.lm2#L2550)

  Создайте описание события на английском языке.

  **Результат:** количество byte, необходимых для полной string, не считая byte нулевого терминатора.

  **Форма вызова [`SDL_GetEventDescription`](../../docs/core_catalog/bindings/io.lm2#L2550):**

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

  Источник: [SDL_events.h:1613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1613) · [Адаптер LMX: io.lm2:2539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2539) · [SDL_events.h:1643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1643) · [Адаптер LMX: io.lm2:2539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-2539)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81d73f4e47f0f154).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetEventDescription](https://wiki.libsdl.org/SDL3/SDL_GetEventDescription) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1681)

  Запросить текущий фильтр событий.

  **Результат:** true в случае успеха или false, если фильтр событий не установлен.

  **Форма вызова [`SDL_GetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1681):**

  ```lm2
  io\input\sdl\GetEventFilter(input_filter input_userdata)
  ```

  <a id="worked-capi_3c9c003237eaa239"></a>
  **Пример на LMX · `SDL_GetEventFilter`**

  Сохраним ответ `GetEventFilter` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\GetEventFilter(filter userdata)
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

  Источник: [SDL_events.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1465) · [Адаптер LMX: io.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1672) · [SDL_events.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1482) · [Адаптер LMX: io.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1672)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c9c003237eaa239).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetEventFilter](https://wiki.libsdl.org/SDL3/SDL_GetEventFilter) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetWindowFromEvent`](../../docs/core_catalog/bindings/io.lm2#L3389)

  Получить окно, связанное с событием.

  **Результат:** соответствующее окно об успехе или NULL, если его нет.

  **Форма вызова [`SDL_GetWindowFromEvent`](../../docs/core_catalog/bindings/io.lm2#L3389):**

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

  Источник: [SDL_events.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1597) · [Адаптер LMX: io.lm2:3382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3382) · [SDL_events.h:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1611) · [Адаптер LMX: io.lm2:3382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-3382)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e890c010913ace3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowFromEvent](https://wiki.libsdl.org/SDL3/SDL_GetWindowFromEvent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `type`, `enabled` | Type выбирает тип события SDL; enabled включает или выключает его поступление. |
| `filter`, `userdata` | Новый фильтр событий и данные для его вызовов; фильтр решает, пропускать ли событие в очередь. |

- [`io\input\SetEventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1651)

  Установите состояние обработки событий по type.

  **Форма вызова [`SDL_SetEventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1651):**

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

  Источник: [SDL_events.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1553) · [Адаптер LMX: io.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1644) · [SDL_events.h:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1565) · [Адаптер LMX: io.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1644)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7996478c1d2a781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetEventEnabled](https://wiki.libsdl.org/SDL3/SDL_SetEventEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1519)

  Настройте фильтр для обработки всех событий перед их добавлением во внутреннюю queue событий.

  **Форма вызова [`SDL_SetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1519):**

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

  Источник: [SDL_events.h:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1421) · [Адаптер LMX: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1497) · [SDL_events.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=ru#line-1463) · [Адаптер LMX: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=ru#line-1497)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a2221456648e6dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetEventFilter](https://wiki.libsdl.org/SDL3/SDL_SetEventFilter) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md)
