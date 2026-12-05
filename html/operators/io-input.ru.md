# Устройства ввода

Устройства ввода — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io\input`.

События сообщают об изменениях ввода, а запрос состояния возвращает текущее положение, кнопку или ось. Выберите устройство, обработайте события и используйте его шкалы и идентификаторы; gamepad предоставляет стандартную раскладку поверх конкретного joystick.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`io\input\SDL_ClearComposition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44110) — Скрыть окно композиции IME, сохранив подсистему включённой.

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

Name — текстовое имя клавиши для GetKeyFromName; key — SDL_Keycode для обратного преобразования GetKeyName.

- [`io\input\SDL_GetKeyFromName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48532) — Получить код клавиши по читаемому имени.
- [`io\input\SDL_GetKeyName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48558) — Получить читаемое имя клавиши.

### Клавиши и текстовый ввод

Код клавиши и текстовый ввод имеют отдельные представления; используйте форму нужного вида события.

| Аргументы | Назначение и применение |
| --- | --- |
| `scancode`, `key`, `name` | Scancode обозначает физическую клавишу, key — SDL_Keycode. Name используется для поиска по имени или назначения имени scancode. |
| `modstate`, `key_event` | GetKeyFromScancode получает маску модификаторов и key_event: true для значения в событиях клавиатуры. GetScancodeFromKey, наоборот, записывает требуемые модификаторы через modstate. |
| `instance_id`, `numkeys`, `count` | Instance_id выбирает клавиатуру; count принимает длину списка клавиатур, numkeys — длину возвращённого массива состояний клавиш. |
| `window`, `props` | Window выбирает окно текстового ввода; props задаёт свойства StartTextInputWithProperties. Start/Stop включает и выключает ввод, Active/ScreenKeyboardShown запрашивает состояние. |
| `rect`, `cursor` | SetTextInputArea получает прямоугольник в координатах окна и смещение курсора относительно rect.x. GetTextInputArea записывает эти значения через выходные указатели rect/cursor. |

- [`io\input\SDL_GetKeyFromScancode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48544) — Получить код клавиши по сканкоду с учётом текущей раскладки.
- [`io\input\SDL_GetKeyboardFocus`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48570) — Получить окно с текущим фокусом клавиатуры.
- [`io\input\SDL_GetKeyboardNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48581) — Получить имя клавиатуры.
- [`io\input\SDL_GetKeyboardState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48593) — Получить снимок текущего состояния клавиатуры.
- [`io\input\SDL_GetKeyboards`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48605) — Получить список подключённых клавиатур.
- [`io\input\SDL_GetScancodeFromKey`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49616) — Получить сканкод по коду клавиши с учётом текущей раскладки.
- [`io\input\SDL_GetScancodeFromName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49629) — Получить сканкод по читаемому имени.
- [`io\input\SDL_GetScancodeName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49641) — Получить читаемое имя сканкода.
- [`io\input\SDL_GetTextInputArea`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50004) — Получить область ввода текста Unicode.
- [`io\input\SDL_HasKeyboard`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50950)
- [`io\input\SDL_HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51121) — Проверить поддержку экранной клавиатуры платформой.
- [`io\input\SDL_ResetKeyboard`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41831) — Сбросить состояние клавиатуры.
- [`io\input\SDL_ScreenKeyboardShown`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53875) — Проверить, показана ли экранная клавиатура для заданного окна.
- [`io\input\SDL_SetScancodeName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55057) — Задать читаемое имя сканкода.
- [`io\input\SDL_SetTextInputArea`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55205) — Задать область ввода текста Unicode.
- [`io\input\SDL_StartTextInput`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55997) — Начать приём событий ввода текста Unicode в окне.
- [`io\input\SDL_StartTextInputWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56009) — Начать приём событий ввода текста Unicode в окне с заданными свойствами ввода.
- [`io\input\SDL_StopTextInput`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56085) — Остановить приём событий ввода текста в окне.
- [`io\input\SDL_TextInputActive`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56257) — Проверить, включены ли для окна события ввода текста Unicode.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Без аргументов. Возвращает текущую маску модификаторов клавиатуры SDL_Keymod.

- [`io\input\SDL_GetModState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48710) — Получить текущее состояние клавиш-модификаторов.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Modstate — новая маска модификаторов SDL_Keymod, сохраняемая как текущее состояние.

- [`io\input\SDL_SetModState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54808) — Задать текущее состояние клавиш-модификаторов.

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

- [`io\input\SDL_CaptureMouse`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44062) — Захватить мышь для отслеживания ввода за пределами окна SDL.
- [`io\input\SDL_CursorVisible`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45162)
- [`io\input\SDL_HasMouse`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50994)
- [`io\input\SDL_HideCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51132)
- [`io\input\SDL_ShowCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55830)
- [`io\input\SDL_WarpMouseGlobal`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56903) — Переместить мышь в заданную позицию глобальных экранных координат.
- [`io\input\SDL_WarpMouseInWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56916) — Переместить курсор мыши в заданную позицию окна.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `mask`, `w`, `h` | CreateCursor читает два битовых массива на w × h пикселей: цвет data и маску mask. Ширина w кратна 8, биты упакованы по строкам. |
| `frames`, `frame_count`, `surface` | CreateColorCursor получает изображение surface. CreateAnimatedCursor читает массив frames из frame_count описаний кадров с их длительностями. |
| `hot_x`, `hot_y` | Положение активной точки внутри изображения в пикселях: 0 ≤ hot_x < ширина, 0 ≤ hot_y < высота. |
| `id` | SDL_SystemCursor выбирает стандартный системный курсор. |

- [`io\input\SDL_CreateAnimatedCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44519) — Создать анимированный цветной курсор.
- [`io\input\SDL_CreateColorCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44558) — Создать цветной курсор.
- [`io\input\SDL_CreateCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44583) — Создать курсор из заданных растровых данных и маски в формате MSB.
- [`io\input\SDL_CreateSystemCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44971) — Создать системный курсор.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Cursor — созданный SDL-курсор, память которого освобождается.

- [`io\input\SDL_DestroyCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45258) — Освободить ранее созданный курсор.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `x`, `y` | Выходные указатели. GetGlobalMouseState возвращает экранную позицию, GetMouseState — позицию в окне с фокусом, GetRelativeMouseState — накопленное смещение с предыдущего вызова. |
| `window` | Окно, у которого запрашивается относительный режим мыши. |
| `count` | Выходная длина массива ID мышей, возвращённого GetMice. |

GetCursor/GetDefaultCursor/GetMouseFocus вызываются без аргументов и возвращают текущий курсор, курсор по умолчанию или окно с фокусом мыши.

- [`io\input\SDL_GetCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46968) — Получить активный курсор.
- [`io\input\SDL_GetDefaultCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47017) — Получить курсор по умолчанию.
- [`io\input\SDL_GetGlobalMouseState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47966) — Запросить у платформы асинхронное состояние кнопок мыши и позицию системного курсора относительно рабочего стола.
- [`io\input\SDL_GetMice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48698) — Получить список подключённых мышей.
- [`io\input\SDL_GetMouseFocus`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48721) — Получить окно с текущим фокусом мыши.
- [`io\input\SDL_GetMouseState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48744) — Получить из кеша SDL состояние кнопок мыши и позицию курсора SDL относительно окна.
- [`io\input\SDL_GetRelativeMouseState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49293) — Получить из кеша SDL состояние кнопок мыши и накопленное перемещение с предыдущего вызова.
- [`io\input\SDL_GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50655) — Проверить, включён ли относительный режим мыши для окна.

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

Instance_id — SDL_MouseID мыши, имя которой запрашивается.

- [`io\input\SDL_GetMouseNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48732) — Получить имя мыши.

### Эффекты и индикация

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

Без аргументов. IsMouseHaptic проверяет поддержку тактильной обратной связи, OpenHapticFromMouse открывает устройство для управления эффектами мыши.

- [`io\input\SDL_IsMouseHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51390) — Проверить наличие тактильной отдачи у текущей мыши.
- [`io\input\SDL_OpenHapticFromMouse`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52140) — Попытаться открыть устройство тактильной отдачи текущей мыши.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `cursor` | Курсор, который SetCursor делает текущим. |
| `window`, `enabled` | Window выбирает окно; enabled включает или выключает относительный режим мыши. |
| `callback`, `userdata` | Callback преобразует относительное движение мыши и получает userdata; NULL возвращает стандартное преобразование. |

- [`io\input\SDL_SetCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54225) — Задать активный курсор.
- [`io\input\SDL_SetRelativeMouseTransform`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54891) — Задать пользовательскую функцию преобразования относительного ввода мыши.
- [`io\input\SDL_SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55658) — Задать относительный режим мыши для окна.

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

- [`io\input\SDL_AddGamepadMapping`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43427) — Добавить поддержку неизвестного SDL геймпада или изменить привязки существующего.
- [`io\input\SDL_AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43439) — Загрузить схемы привязок геймпадов из файла.
- [`io\input\SDL_AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43451) — Загрузить схемы привязок геймпадов из `SDL_IOStream`.
- [`io\input\SDL_GetGamepadBindings`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47447) — Получить привязки геймпада на уровне джойстиков SDL.
- [`io\input\SDL_GetGamepadMapping`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47595) — Получить текущую схему привязок геймпада.
- [`io\input\SDL_GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47607) — Получить строку привязок геймпада по GUID.
- [`io\input\SDL_GetGamepadMappingForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47619) — Получить схему привязок геймпада.
- [`io\input\SDL_GetGamepadMappings`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47631) — Получить текущие схемы привязок геймпадов.
- [`io\input\SDL_ReloadGamepadMappings`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53063) — Вернуть базу схем привязок SDL в начальное состояние.
- [`io\input\SDL_SetGamepadMapping`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54494) — Задать текущую схему привязок джойстика или геймпада.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `desc` | Описание виртуального joystick: органы управления и обработчики устройства для AttachVirtualJoystick. |
| `instance_id` | ID устройства для отключения виртуального joystick или проверки его вида. |
| `gamepad`, `joystick` | Открытое устройство, подключение которого проверяет Connected. |

Has*/EventsEnabled запрашивают наличие устройств и включённость событий; Update* обновляет состояние. LockJoysticks/UnlockJoysticks образуют парную блокировку доступа к joystick. Эти операции не принимают аргументов.

- [`io\input\SDL_AttachVirtualJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43599) — Подключить новый виртуальный джойстик.
- [`io\input\SDL_DetachVirtualJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45475) — Отключить виртуальный джойстик.
- [`io\input\SDL_GamepadConnected`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46200) — Проверить, открыт ли геймпад и подключён ли он сейчас.
- [`io\input\SDL_GamepadEventsEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46212) — Проверить, включена ли обработка событий геймпадов.
- [`io\input\SDL_HasGamepad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50928)
- [`io\input\SDL_HasJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50939)
- [`io\input\SDL_IsGamepad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51343) — Проверить поддержку заданного джойстика интерфейсом геймпадов.
- [`io\input\SDL_IsJoystickVirtual`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51367) — Проверить, является ли джойстик виртуальным.
- [`io\input\SDL_JoystickConnected`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51423) — Получить состояние заданного джойстика.
- [`io\input\SDL_JoystickEventsEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51435) — Проверить, включена ли обработка событий джойстиков.
- [`io\input\SDL_LockJoysticks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41761) — Заблокировать API джойстиков для атомарного доступа.
- [`io\input\SDL_UnlockJoysticks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41859) — Снять блокировку атомарного доступа к API джойстиков.
- [`io\input\SDL_UpdateGamepads`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41869) — Вручную обработать обновления геймпадов, если цикл событий не используется.
- [`io\input\SDL_UpdateJoysticks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41874) — Обновить текущее состояние открытых джойстиков.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Gamepad или joystick — открытое устройство, которое закрывает соответствующая функция.

- [`io\input\SDL_CloseGamepad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44213) — Закрыть геймпад, открытый через `SDL_OpenGamepad()`.
- [`io\input\SDL_CloseJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44249) — Закрыть джойстик, открытый через `SDL_OpenJoystick()`.

### Оси и направленные органы ввода

Значение оси, шара или hat описывает текущее положение соответствующего органа ввода.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `joystick` | Открытое устройство для чтения состояния; SetJoystickVirtual* получает виртуальный joystick. |
| `axis`, `str`, `ball`, `hat` | Axis у gamepad — SDL_GamepadAxis, у joystick — индекс от 0; ball и hat также выбираются индексом. Str — имя оси для преобразования из строки. |
| `state`, `dx`, `dy` | Выходы: начальное значение оси в state или относительное перемещение trackball в dx/dy. |
| `value`, `xrel`, `yrel` | Входы виртуального устройства: value задаёт значение оси Sint16 либо маску SDL_HAT_*; xrel/yrel — относительное движение trackball. |

- [`io\input\SDL_GamepadHasAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46223) — Проверить наличие заданной оси у геймпада.
- [`io\input\SDL_GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47396)
- [`io\input\SDL_GetGamepadAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47422) — Получить текущее состояние оси геймпада.
- [`io\input\SDL_GetGamepadAxisFromString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47435) — Преобразовать строку в значение `SDL_GamepadAxis`.
- [`io\input\SDL_GetGamepadStringForAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47840) — Преобразовать значение `SDL_GamepadAxis` в строку.
- [`io\input\SDL_GetJoystickAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48147) — Получить текущее состояние оси джойстика.
- [`io\input\SDL_GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48160) — Получить начальное состояние оси джойстика.
- [`io\input\SDL_GetJoystickBall`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48174) — Получить изменение координат трекбола с предыдущего опроса.
- [`io\input\SDL_GetJoystickHat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48290) — Получить текущее состояние переключателя POV джойстика.
- [`io\input\SDL_GetNumJoystickBalls`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48818) — Получить число трекболов джойстика.
- [`io\input\SDL_GetNumJoystickHats`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48842) — Получить число переключателей POV джойстика.
- [`io\input\SDL_SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54640) — Задать состояние оси открытого виртуального джойстика.
- [`io\input\SDL_SetJoystickVirtualBall`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54654) — Создать движение трекбола на открытом виртуальном джойстике.
- [`io\input\SDL_SetJoystickVirtualHat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54683) — Задать состояние переключателя POV открытого виртуального джойстика.

### Кнопки и их обозначения

Функции читают состояния кнопок и связывают их идентификаторы с обозначениями.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `button`, `joystick` | Открытое устройство и выбранная кнопка. У gamepad используется SDL_GamepadButton, у joystick — индекс от 0. |
| `str`, `type` | Str — имя кнопки для преобразования; type — SDL_GamepadType для выбора обозначения кнопки по виду контроллера. |
| `down` | Новое состояние кнопки виртуального joystick: true — нажата, false — отпущена. |

- [`io\input\SDL_GamepadHasButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46236) — Проверить наличие заданной кнопки у геймпада.
- [`io\input\SDL_GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47409)
- [`io\input\SDL_GetGamepadButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47460) — Получить текущее состояние кнопки геймпада.
- [`io\input\SDL_GetGamepadButtonFromString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47473) — Преобразовать строку в значение `SDL_GamepadButton`.
- [`io\input\SDL_GetGamepadButtonLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47485) — Получить обозначение кнопки геймпада.
- [`io\input\SDL_GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47498) — Получить обозначение кнопки геймпада.
- [`io\input\SDL_GetGamepadStringForButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47852) — Преобразовать значение `SDL_GamepadButton` в строку.
- [`io\input\SDL_GetJoystickButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48189) — Получить текущее состояние кнопки джойстика.
- [`io\input\SDL_GetNumJoystickButtons`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48830) — Получить число кнопок джойстика.
- [`io\input\SDL_SetJoystickVirtualButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54669) — Задать состояние кнопки открытого виртуального джойстика.

### Сенсоры и сенсорные панели

Отдельные функции получают данные сенсоров и контактов панели выбранного устройства.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `type`, `joystick`, `enabled` | Устройство и SDL_SensorType выбирают сенсор; enabled включает получение его данных. |
| `data`, `num_values`, `sensor_timestamp` | GetGamepadSensorData записывает num_values значений float в data. SendJoystickVirtualSensorData читает этот массив; sensor_timestamp задаёт время измерения в наносекундах. |
| `touchpad`, `finger` | Индексы панели и пальца выбирают контакт. |
| `down`, `x`, `y`, `pressure` | GetGamepadTouchpadFinger записывает состояние контакта; SetJoystickVirtualTouchpad получает новые значения. X/y нормированы от 0 до 1 от верхнего левого угла, pressure задаёт давление, down — наличие контакта. |

GetGamepadSensorDataRate возвращает частоту обновления сенсора в герцах.

- [`io\input\SDL_GamepadHasSensor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46249)
- [`io\input\SDL_GamepadSensorEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46262) — Проверить, включена ли передача данных датчика геймпада.
- [`io\input\SDL_GetGamepadSensorData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47788) — Получить текущее состояние датчика геймпада.
- [`io\input\SDL_GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47803) — Получить частоту событий датчика геймпада в секунду.
- [`io\input\SDL_GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47876) — Получить текущее состояние касания на тачпаде геймпада.
- [`io\input\SDL_GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48769) — Получить максимальное число одновременных касаний тачпада геймпада.
- [`io\input\SDL_GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48782) — Получить число тачпадов геймпада.
- [`io\input\SDL_SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53953) — Отправить обновление датчика открытого виртуального джойстика.
- [`io\input\SDL_SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54520) — Включить или выключить передачу данных датчика геймпада.
- [`io\input\SDL_SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54697) — Задать состояние касания тачпада открытого виртуального джойстика.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `joystick` | Открытое устройство для запроса соединения, питания либо связанного joystick/Steam handle. |
| `percent` | Выходной заряд в процентах; -1 означает, что оценка неизвестна. |
| `count` | Выходное число ID в возвращённом списке устройств. |

- [`io\input\SDL_GetGamepadConnectionState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47511) — Получить состояние подключения геймпада.
- [`io\input\SDL_GetGamepadJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47583) — Получить джойстик, лежащий в основе геймпада.
- [`io\input\SDL_GetGamepadPowerInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47715) — Получить состояние батареи геймпада.
- [`io\input\SDL_GetGamepadSteamHandle`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47828) — Получить дескриптор Steam Input открытого геймпада, если доступен.
- [`io\input\SDL_GetGamepads`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47954) — Получить список подключённых геймпадов.
- [`io\input\SDL_GetJoystickConnectionState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48202) — Получить состояние подключения джойстика.
- [`io\input\SDL_GetJoystickPowerInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48387) — Получить состояние батареи джойстика.
- [`io\input\SDL_GetJoysticks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48520) — Получить список подключённых джойстиков.

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `instance_id`, `joystick` | Открытое устройство или его ID для запроса имени, свойств и идентификаторов. |
| `player_index` | Номер игрока: вход при поиске устройства или назначении номера через Set*PlayerIndex. |
| `guid`, `vendor`, `product`, `version`, `crc16` | GetJoystickGUIDInfo разбирает входной GUID и записывает vendor/product/version/crc16 через выходные указатели. |
| `type`, `str` | SDL_GamepadType и его строковое имя для взаимного преобразования. |

- [`io\input\SDL_GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47523) — Получить версию прошивки открытого геймпада, если доступна.
- [`io\input\SDL_GetGamepadFromID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47535) — Получить открытый `SDL_Gamepad` по идентификатору экземпляра джойстика.
- [`io\input\SDL_GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47547) — Получить `SDL_Gamepad` по индексу игрока.
- [`io\input\SDL_GetGamepadGUIDForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47559) — Получить GUID геймпада, определяемый реализацией.
- [`io\input\SDL_GetGamepadID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47571) — Получить идентификатор экземпляра открытого геймпада.
- [`io\input\SDL_GetGamepadName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47643) — Получить имя открытого геймпада, определяемое реализацией.
- [`io\input\SDL_GetGamepadNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47655) — Получить имя геймпада, определяемое реализацией.
- [`io\input\SDL_GetGamepadPath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47667) — Получить путь открытого геймпада, определяемый реализацией.
- [`io\input\SDL_GetGamepadPathForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47679) — Получить путь геймпада, определяемый реализацией.
- [`io\input\SDL_GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47691) — Получить индекс игрока для открытого геймпада.
- [`io\input\SDL_GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47703) — Получить индекс игрока для геймпада.
- [`io\input\SDL_GetGamepadProduct`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47728) — Получить USB Product ID открытого геймпада, если доступен.
- [`io\input\SDL_GetGamepadProductForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47740) — Получить USB Product ID геймпада, если доступен.
- [`io\input\SDL_GetGamepadProductVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47752) — Получить версию устройства открытого геймпада, если доступна.
- [`io\input\SDL_GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47764) — Получить версию устройства геймпада, если доступна.
- [`io\input\SDL_GetGamepadProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47776) — Получить свойства открытого геймпада.
- [`io\input\SDL_GetGamepadSerial`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47816) — Получить серийный номер открытого геймпада, если доступен.
- [`io\input\SDL_GetGamepadStringForType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47864) — Преобразовать значение `SDL_GamepadType` в строку.
- [`io\input\SDL_GetGamepadType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47894) — Получить тип открытого геймпада.
- [`io\input\SDL_GetGamepadTypeForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47906) — Получить тип геймпада.
- [`io\input\SDL_GetGamepadTypeFromString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47918) — Преобразовать строку в значение `SDL_GamepadType`.
- [`io\input\SDL_GetGamepadVendor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47930) — Получить USB Vendor ID открытого геймпада, если доступен.
- [`io\input\SDL_GetGamepadVendorForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47942) — Получить USB Vendor ID геймпада, если доступен.
- [`io\input\SDL_GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48214) — Получить версию прошивки открытого джойстика, если доступна.
- [`io\input\SDL_GetJoystickFromID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48226) — Получить открытый `SDL_Joystick` по идентификатору экземпляра.
- [`io\input\SDL_GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48238) — Получить `SDL_Joystick` по индексу игрока.
- [`io\input\SDL_GetJoystickGUID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48250) — Получить GUID джойстика, определяемый реализацией.
- [`io\input\SDL_GetJoystickGUIDForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48262) — Получить GUID джойстика, определяемый реализацией.
- [`io\input\SDL_GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48274) — Получить сведения об устройстве, закодированные в `SDL_GUID`.
- [`io\input\SDL_GetJoystickID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48303) — Получить идентификатор экземпляра открытого джойстика.
- [`io\input\SDL_GetJoystickName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48315) — Получить имя джойстика, определяемое реализацией.
- [`io\input\SDL_GetJoystickNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48327) — Получить имя джойстика, определяемое реализацией.
- [`io\input\SDL_GetJoystickPath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48339) — Получить путь джойстика, определяемый реализацией.
- [`io\input\SDL_GetJoystickPathForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48351) — Получить путь джойстика, определяемый реализацией.
- [`io\input\SDL_GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48363) — Получить индекс игрока для открытого джойстика.
- [`io\input\SDL_GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48375) — Получить индекс игрока для джойстика.
- [`io\input\SDL_GetJoystickProduct`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48400) — Получить USB Product ID открытого джойстика, если доступен.
- [`io\input\SDL_GetJoystickProductForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48412) — Получить USB Product ID джойстика, если доступен.
- [`io\input\SDL_GetJoystickProductVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48424) — Получить версию устройства открытого джойстика, если доступна.
- [`io\input\SDL_GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48436) — Получить версию устройства джойстика, если доступна.
- [`io\input\SDL_GetJoystickProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48448) — Получить свойства джойстика.
- [`io\input\SDL_GetJoystickSerial`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48460) — Получить серийный номер открытого джойстика, если доступен.
- [`io\input\SDL_GetJoystickType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48472) — Получить тип открытого джойстика.
- [`io\input\SDL_GetJoystickTypeForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48484) — Получить тип джойстика, если доступен.
- [`io\input\SDL_GetJoystickVendor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48496) — Получить USB Vendor ID открытого джойстика, если доступен.
- [`io\input\SDL_GetJoystickVendorForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48508) — Получить USB Vendor ID джойстика, если доступен.
- [`io\input\SDL_GetNumJoystickAxes`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48806) — Получить число осей управления джойстика.
- [`io\input\SDL_GetRealGamepadType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49151) — Получить тип открытого геймпада без учёта переопределения схемой привязок.
- [`io\input\SDL_GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49163) — Получить тип геймпада без учёта переопределения схемой привязок.
- [`io\input\SDL_SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54507) — Задать индекс игрока для открытого геймпада.
- [`io\input\SDL_SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54627) — Задать индекс игрока для открытого джойстика.

### Эффекты и индикация

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

| Аргументы | Назначение и применение |
| --- | --- |
| `joystick`, `gamepad` | Открытое устройство, которому отправляются эффекты или цвет LED. |
| `low_frequency_rumble`, `high_frequency_rumble`, `duration_ms`, `left_rumble`, `right_rumble` | Сила соответствующих моторов задаётся Uint16 от 0 до 65535, длительность — в миллисекундах. Нулевые силы останавливают вибрацию. |
| `data`, `size` | Send*Effect читает описание эффекта из входного буфера на size байтов; формат зависит от устройства. |
| `red`, `green`, `blue` | Входные компоненты LED от 0 до 255. |

- [`io\input\SDL_IsJoystickHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51355) — Проверить наличие тактильной отдачи у джойстика.
- [`io\input\SDL_OpenHapticFromJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52128) — Открыть устройство тактильной отдачи джойстика.
- [`io\input\SDL_RumbleGamepad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53674) — Запустить вибрацию геймпада.
- [`io\input\SDL_RumbleGamepadTriggers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53689) — Запустить вибрацию курков геймпада.
- [`io\input\SDL_RumbleJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53704) — Запустить вибрацию.
- [`io\input\SDL_RumbleJoystickTriggers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53719) — Запустить вибрацию курков джойстика.
- [`io\input\SDL_SendGamepadEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53925) — Отправить пакет эффекта, специфичного для геймпада.
- [`io\input\SDL_SendJoystickEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53939) — Отправить пакет эффекта, специфичного для джойстика.
- [`io\input\SDL_SetGamepadLED`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54479) — Изменить цвет светодиода геймпада.
- [`io\input\SDL_SetJoystickLED`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54612) — Изменить цвет светодиода джойстика.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Instance_id — SDL_JoystickID устройства; Open возвращает открытый gamepad или joystick для следующих операций.

- [`io\input\SDL_OpenGamepad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52104) — Открыть геймпад.
- [`io\input\SDL_OpenJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52164) — Открыть джойстик.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Enabled включает или выключает события gamepad либо joystick.

- [`io\input\SDL_SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54467) — Включить или выключить обработку событий геймпадов.
- [`io\input\SDL_SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54600) — Включить или выключить обработку событий джойстиков.

<a id="purpose-touch"></a>
## Сенсорный ввод и перо

Контакт или перо имеет идентификатор и координаты; дополнительные свойства зависят от устройства.

| Аргументы | Назначение и применение |
| --- | --- |
| `instance_id` | SDL_PenID для запроса вида пера либо SDL_HapticID для открытия тактильного устройства. |
| `touchID` | Сенсорное устройство для запроса имени, типа или текущих контактов. |
| `count` | Выходное число устройств или пальцев в возвращённом массиве. |

- [`io\input\SDL_GetPenDeviceType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48896) — Получить тип устройства заданного пера.
- [`io\input\SDL_GetTouchDeviceName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50196) — Получить имя сенсорного устройства, сообщённое драйвером.
- [`io\input\SDL_GetTouchDeviceType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50208) — Получить тип заданного сенсорного устройства.
- [`io\input\SDL_GetTouchDevices`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50220) — Получить список зарегистрированных сенсорных устройств.
- [`io\input\SDL_GetTouchFingers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50232) — Получить список активных касаний заданного сенсорного устройства.
- [`io\input\SDL_OpenHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52116) — Открыть устройство тактильной отдачи.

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

- [`io\input\SDL_CloseHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44225) — Закрыть устройство тактильной отдачи, открытое через `SDL_OpenHaptic()`.
- [`io\input\SDL_CreateHapticEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44767) — Создать новый эффект тактильной отдачи на заданном устройстве.
- [`io\input\SDL_DestroyHapticEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45306) — Удалить эффект тактильной отдачи на устройстве.
- [`io\input\SDL_GetHapticEffectStatus`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48001) — Получить состояние текущего эффекта на заданном устройстве тактильной отдачи.
- [`io\input\SDL_GetHapticFeatures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48014) — Получить битовую маску возможностей устройства тактильной отдачи.
- [`io\input\SDL_GetHapticFromID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48026) — Получить открытый `SDL_Haptic` по идентификатору экземпляра.
- [`io\input\SDL_GetHapticID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48038) — Получить идентификатор экземпляра открытого устройства тактильной отдачи.
- [`io\input\SDL_GetHapticName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48050) — Получить имя устройства тактильной отдачи, определяемое реализацией.
- [`io\input\SDL_GetHapticNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48062) — Получить имя устройства тактильной отдачи, определяемое реализацией.
- [`io\input\SDL_GetHaptics`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48074) — Получить список подключённых устройств тактильной отдачи.
- [`io\input\SDL_GetMaxHapticEffects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48659) — Получить число эффектов, хранимых устройством тактильной отдачи.
- [`io\input\SDL_GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48671) — Получить число эффектов, одновременно воспроизводимых устройством тактильной отдачи.
- [`io\input\SDL_GetNumHapticAxes`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48794) — Получить число осей тактильной отдачи устройства.
- [`io\input\SDL_HapticEffectSupported`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50788) — Проверить поддержку эффекта устройством тактильной отдачи.
- [`io\input\SDL_HapticRumbleSupported`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50801) — Проверить поддержку вибрации устройством тактильной отдачи.
- [`io\input\SDL_InitHapticRumble`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51245) — Подготовить устройство тактильной отдачи к простой вибрации.
- [`io\input\SDL_PauseHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52275) — Приостановить устройство тактильной отдачи.
- [`io\input\SDL_PlayHapticRumble`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52303) — Запустить простую вибрацию на устройстве тактильной отдачи.
- [`io\input\SDL_ResumeHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53649) — Возобновить работу устройства тактильной отдачи.
- [`io\input\SDL_RunHapticEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53749) — Запустить эффект на связанном с ним устройстве тактильной отдачи.
- [`io\input\SDL_SetHapticAutocenter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54534) — Задать общий уровень автоцентрирования устройства.
- [`io\input\SDL_SetHapticGain`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54547) — Задать общий коэффициент усиления устройства тактильной отдачи.
- [`io\input\SDL_StopHapticEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56048) — Остановить эффект на связанном с ним устройстве тактильной отдачи.
- [`io\input\SDL_StopHapticEffects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56061) — Остановить все воспроизводимые эффекты устройства тактильной отдачи.
- [`io\input\SDL_StopHapticRumble`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56073) — Остановить простую вибрацию устройства тактильной отдачи.
- [`io\input\SDL_UpdateHapticEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56530) — Обновить свойства эффекта.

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

- [`io\input\SDL_AddEventWatch`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43414) — Добавить callback, вызываемый при добавлении события в очередь.
- [`io\input\SDL_EventEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45798) — Проверить, включена ли обработка событий заданного типа.
- [`io\input\SDL_FilterEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45839) — Применить фильтр к текущей очереди событий, удалив события, для которых он вернул `false`.
- [`io\input\SDL_FlushEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45890) — Удалить из очереди события заданного типа.
- [`io\input\SDL_FlushEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45902) — Удалить из очереди события диапазона типов.
- [`io\input\SDL_HasEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50891) — Проверить наличие события заданного типа в очереди.
- [`io\input\SDL_HasEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50903) — Проверить наличие событий заданных типов в очереди.
- [`io\input\SDL_PeepEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52287)
- [`io\input\SDL_PollEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52343) — Получить ожидающие события.
- [`io\input\SDL_PumpEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41811) — Обработать цикл событий, собрав события устройств ввода.
- [`io\input\SDL_PushEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52400) — Добавить событие в очередь.
- [`io\input\SDL_RegisterEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52921) — Выделить набор пользовательских событий и вернуть номер первого события.
- [`io\input\SDL_RemoveEventWatch`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53074) — Удалить callback наблюдения за событиями, добавленный через `SDL_AddEventWatch()`.
- [`io\input\SDL_WaitEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56786) — Ожидать следующее событие без ограничения времени.
- [`io\input\SDL_WaitEventTimeout`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56798) — Ожидать следующее событие не дольше заданного числа миллисекунд.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `event`, `buf`, `buflen` | Event — входное событие. GetEventDescription записывает его описание в buf ёмкостью buflen байтов; GetWindowFromEvent возвращает связанное окно. |
| `filter`, `userdata` | Выходные указатели для установленного фильтра событий и данных, передаваемых ему. |

- [`io\input\SDL_GetEventDescription`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47233) — Получить описание события на английском языке.
- [`io\input\SDL_GetEventFilter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47247) — Получить текущий фильтр событий.
- [`io\input\SDL_GetWindowFromEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50432) — Получить окно, связанное с событием.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `type`, `enabled` | Type выбирает тип события SDL; enabled включает или выключает его поступление. |
| `filter`, `userdata` | Новый фильтр событий и данные для его вызовов; фильтр решает, пропускать ли событие в очередь. |

- [`io\input\SDL_SetEventEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54291) — Включить или выключить обработку событий заданного типа.
- [`io\input\SDL_SetEventFilter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54304) — Задать фильтр всех событий перед добавлением во внутреннюю очередь.

[Все группы операторов](../operators.ru.md)
