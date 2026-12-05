# Устройства ввода

Устройства ввода — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io\input`.

События сообщают об изменениях ввода, а запрос состояния возвращает текущее положение, кнопку или ось. Выберите устройство, обработайте события и используйте его шкалы и идентификаторы; gamepad предоставляет стандартную раскладку поверх конкретного joystick.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L471) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`io\input\ClearComposition`](../../docs/core_catalog/bindings/io.lm2#L4645) — Скрыть окно композиции IME, сохранив подсистему включённой.

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

Name — текстовое имя клавиши для GetKeyFromName; key — SDL_Keycode для обратного преобразования GetKeyName.

- [`io\input\GetKeyFromName`](../../docs/core_catalog/bindings/io.lm2#L4757) — Получить код клавиши по читаемому имени.
- [`io\input\GetKeyName`](../../docs/core_catalog/bindings/io.lm2#L4759) — Получить читаемое имя клавиши.

### Клавиши и текстовый ввод

Код клавиши и текстовый ввод имеют отдельные представления; используйте форму нужного вида события.

| Аргументы | Назначение и применение |
| --- | --- |
| `scancode`, `key`, `name` | Scancode обозначает физическую клавишу, key — SDL_Keycode. Name используется для поиска по имени или назначения имени scancode. |
| `modstate`, `key_event` | GetKeyFromScancode получает маску модификаторов и key_event: true для значения в событиях клавиатуры. GetScancodeFromKey, наоборот, записывает требуемые модификаторы через modstate. |
| `instance_id`, `numkeys`, `count` | Instance_id выбирает клавиатуру; count принимает длину списка клавиатур, numkeys — длину возвращённого массива состояний клавиш. |
| `window`, `props` | Window выбирает окно текстового ввода; props задаёт свойства StartTextInputWithProperties. Start/Stop включает и выключает ввод, Active/ScreenKeyboardShown запрашивает состояние. |
| `rect`, `cursor` | SetTextInputArea получает прямоугольник в координатах окна и смещение курсора относительно rect.x. GetTextInputArea записывает эти значения через выходные указатели rect/cursor. |

- [`io\input\GetKeyFromScancode`](../../docs/core_catalog/bindings/io.lm2#L4758) — Получить код клавиши по сканкоду с учётом текущей раскладки.
- [`io\input\GetKeyboardFocus`](../../docs/core_catalog/bindings/io.lm2#L4760) — Получить окно с текущим фокусом клавиатуры.
- [`io\input\GetKeyboardNameForID`](../../docs/core_catalog/bindings/io.lm2#L4761) — Получить имя клавиатуры.
- [`io\input\GetKeyboardState`](../../docs/core_catalog/bindings/io.lm2#L4762) — Получить снимок текущего состояния клавиатуры.
- [`io\input\GetKeyboards`](../../docs/core_catalog/bindings/io.lm2#L4763) — Получить список подключённых клавиатур.
- [`io\input\GetScancodeFromKey`](../../docs/core_catalog/bindings/io.lm2#L4782) — Получить сканкод по коду клавиши с учётом текущей раскладки.
- [`io\input\GetScancodeFromName`](../../docs/core_catalog/bindings/io.lm2#L4783) — Получить сканкод по читаемому имени.
- [`io\input\GetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L4784) — Получить читаемое имя сканкода.
- [`io\input\GetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L4785) — Получить область ввода текста Unicode.
- [`io\input\HasKeyboard`](../../docs/core_catalog/bindings/io.lm2#L4798)
- [`io\input\HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/io.lm2#L4800) — Проверить поддержку экранной клавиатуры платформой.
- [`io\input\ResetKeyboard`](../../docs/core_catalog/bindings/io.lm2#L4824) — Сбросить состояние клавиатуры.
- [`io\input\ScreenKeyboardShown`](../../docs/core_catalog/bindings/io.lm2#L4831) — Проверить, показана ли экранная клавиатура для заданного окна.
- [`io\input\SetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L4855) — Задать читаемое имя сканкода.
- [`io\input\SetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L4856) — Задать область ввода текста Unicode.
- [`io\input\StartTextInput`](../../docs/core_catalog/bindings/io.lm2#L4859) — Начать приём событий ввода текста Unicode в окне.
- [`io\input\StartTextInputWithProperties`](../../docs/core_catalog/bindings/io.lm2#L4860) — Начать приём событий ввода текста Unicode в окне с заданными свойствами ввода.
- [`io\input\StopTextInput`](../../docs/core_catalog/bindings/io.lm2#L4864) — Остановить приём событий ввода текста в окне.
- [`io\input\TextInputActive`](../../docs/core_catalog/bindings/io.lm2#L4865) — Проверить, включены ли для окна события ввода текста Unicode.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Без аргументов. Возвращает текущую маску модификаторов клавиатуры SDL_Keymod.

- [`io\input\GetModState`](../../docs/core_catalog/bindings/io.lm2#L4767) — Получить текущее состояние клавиш-модификаторов.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Modstate — новая маска модификаторов SDL_Keymod, сохраняемая как текущее состояние.

- [`io\input\SetModState`](../../docs/core_catalog/bindings/io.lm2#L4853) — Задать текущее состояние клавиш-модификаторов.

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

- [`io\input\CaptureMouse`](../../docs/core_catalog/bindings/io.lm2#L4644) — Захватить мышь для отслеживания ввода за пределами окна SDL.
- [`io\input\CursorVisible`](../../docs/core_catalog/bindings/io.lm2#L4654)
- [`io\input\HasMouse`](../../docs/core_catalog/bindings/io.lm2#L4799)
- [`io\input\HideCursor`](../../docs/core_catalog/bindings/io.lm2#L4801)
- [`io\input\ShowCursor`](../../docs/core_catalog/bindings/io.lm2#L4858)
- [`io\input\WarpMouseGlobal`](../../docs/core_catalog/bindings/io.lm2#L4872) — Переместить мышь в заданную позицию глобальных экранных координат.
- [`io\input\WarpMouseInWindow`](../../docs/core_catalog/bindings/io.lm2#L4873) — Переместить курсор мыши в заданную позицию окна.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `mask`, `w`, `h` | CreateCursor читает два битовых массива на w × h пикселей: цвет data и маску mask. Ширина w кратна 8, биты упакованы по строкам. |
| `frames`, `frame_count`, `surface` | CreateColorCursor получает изображение surface. CreateAnimatedCursor читает массив frames из frame_count описаний кадров с их длительностями. |
| `hot_x`, `hot_y` | Положение активной точки внутри изображения в пикселях: 0 ≤ hot_x < ширина, 0 ≤ hot_y < высота. |
| `id` | SDL_SystemCursor выбирает стандартный системный курсор. |

- [`io\input\CreateAnimatedCursor`](../../docs/core_catalog/bindings/io.lm2#L4649) — Создать анимированный цветной курсор.
- [`io\input\CreateColorCursor`](../../docs/core_catalog/bindings/io.lm2#L4650) — Создать цветной курсор.
- [`io\input\CreateCursor`](../../docs/core_catalog/bindings/io.lm2#L4651) — Создать курсор из заданных растровых данных и маски в формате MSB.
- [`io\input\CreateSystemCursor`](../../docs/core_catalog/bindings/io.lm2#L4653) — Создать системный курсор.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Cursor — созданный SDL-курсор, память которого освобождается.

- [`io\input\DestroyCursor`](../../docs/core_catalog/bindings/io.lm2#L4655) — Освободить ранее созданный курсор.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `x`, `y` | Выходные указатели. GetGlobalMouseState возвращает экранную позицию, GetMouseState — позицию в окне с фокусом, GetRelativeMouseState — накопленное смещение с предыдущего вызова. |
| `window` | Окно, у которого запрашивается относительный режим мыши. |
| `count` | Выходная длина массива ID мышей, возвращённого GetMice. |

GetCursor/GetDefaultCursor/GetMouseFocus вызываются без аргументов и возвращают текущий курсор, курсор по умолчанию или окно с фокусом мыши.

- [`io\input\GetCursor`](../../docs/core_catalog/bindings/io.lm2#L4668) — Получить активный курсор.
- [`io\input\GetDefaultCursor`](../../docs/core_catalog/bindings/io.lm2#L4669) — Получить курсор по умолчанию.
- [`io\input\GetGlobalMouseState`](../../docs/core_catalog/bindings/io.lm2#L4718) — Запросить у платформы асинхронное состояние кнопок мыши и позицию системного курсора относительно рабочего стола.
- [`io\input\GetMice`](../../docs/core_catalog/bindings/io.lm2#L4766) — Получить список подключённых мышей.
- [`io\input\GetMouseFocus`](../../docs/core_catalog/bindings/io.lm2#L4768) — Получить окно с текущим фокусом мыши.
- [`io\input\GetMouseState`](../../docs/core_catalog/bindings/io.lm2#L4770) — Получить из кеша SDL состояние кнопок мыши и позицию курсора SDL относительно окна.
- [`io\input\GetRelativeMouseState`](../../docs/core_catalog/bindings/io.lm2#L4781) — Получить из кеша SDL состояние кнопок мыши и накопленное перемещение с предыдущего вызова.
- [`io\input\GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L4791) — Проверить, включён ли относительный режим мыши для окна.

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

Instance_id — SDL_MouseID мыши, имя которой запрашивается.

- [`io\input\GetMouseNameForID`](../../docs/core_catalog/bindings/io.lm2#L4769) — Получить имя мыши.

### Эффекты и индикация

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

Без аргументов. IsMouseHaptic проверяет поддержку тактильной обратной связи, OpenHapticFromMouse открывает устройство для управления эффектами мыши.

- [`io\input\IsMouseHaptic`](../../docs/core_catalog/bindings/io.lm2#L4806) — Проверить наличие тактильной отдачи у текущей мыши.
- [`io\input\OpenHapticFromMouse`](../../docs/core_catalog/bindings/io.lm2#L4813) — Попытаться открыть устройство тактильной отдачи текущей мыши.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `cursor` | Курсор, который SetCursor делает текущим. |
| `window`, `enabled` | Window выбирает окно; enabled включает или выключает относительный режим мыши. |
| `callback`, `userdata` | Callback преобразует относительное движение мыши и получает userdata; NULL возвращает стандартное преобразование. |

- [`io\input\SetCursor`](../../docs/core_catalog/bindings/io.lm2#L4835) — Задать активный курсор.
- [`io\input\SetRelativeMouseTransform`](../../docs/core_catalog/bindings/io.lm2#L4854) — Задать пользовательскую функцию преобразования относительного ввода мыши.
- [`io\input\SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L4857) — Задать относительный режим мыши для окна.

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

- [`io\input\AddGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L4640) — Добавить поддержку неизвестного SDL геймпада или изменить привязки существующего.
- [`io\input\AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/io.lm2#L4641) — Загрузить схемы привязок геймпадов из файла.
- [`io\input\AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/io.lm2#L4642) — Загрузить схемы привязок геймпадов из `SDL_IOStream`.
- [`io\input\GetGamepadBindings`](../../docs/core_catalog/bindings/io.lm2#L4676) — Получить привязки геймпада на уровне джойстиков SDL.
- [`io\input\GetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L4688) — Получить текущую схему привязок геймпада.
- [`io\input\GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/io.lm2#L4689) — Получить строку привязок геймпада по GUID.
- [`io\input\GetGamepadMappingForID`](../../docs/core_catalog/bindings/io.lm2#L4690) — Получить схему привязок геймпада.
- [`io\input\GetGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L4691) — Получить текущие схемы привязок геймпадов.
- [`io\input\ReloadGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L4822) — Вернуть базу схем привязок SDL в начальное состояние.
- [`io\input\SetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L4840) — Задать текущую схему привязок джойстика или геймпада.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `desc` | Описание виртуального joystick: органы управления и обработчики устройства для AttachVirtualJoystick. |
| `instance_id` | ID устройства для отключения виртуального joystick или проверки его вида. |
| `gamepad`, `joystick` | Открытое устройство, подключение которого проверяет Connected. |

Has*/EventsEnabled запрашивают наличие устройств и включённость событий; Update* обновляет состояние. LockJoysticks/UnlockJoysticks образуют парную блокировку доступа к joystick. Эти операции не принимают аргументов.

- [`io\input\AttachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L4643) — Подключить новый виртуальный джойстик.
- [`io\input\DetachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L4657) — Отключить виртуальный джойстик.
- [`io\input\GamepadConnected`](../../docs/core_catalog/bindings/io.lm2#L4662) — Проверить, открыт ли геймпад и подключён ли он сейчас.
- [`io\input\GamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L4663) — Проверить, включена ли обработка событий геймпадов.
- [`io\input\HasGamepad`](../../docs/core_catalog/bindings/io.lm2#L4796)
- [`io\input\HasJoystick`](../../docs/core_catalog/bindings/io.lm2#L4797)
- [`io\input\IsGamepad`](../../docs/core_catalog/bindings/io.lm2#L4803) — Проверить поддержку заданного джойстика интерфейсом геймпадов.
- [`io\input\IsJoystickVirtual`](../../docs/core_catalog/bindings/io.lm2#L4805) — Проверить, является ли джойстик виртуальным.
- [`io\input\JoystickConnected`](../../docs/core_catalog/bindings/io.lm2#L4807) — Получить состояние заданного джойстика.
- [`io\input\JoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L4808) — Проверить, включена ли обработка событий джойстиков.
- [`io\input\LockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L4809) — Заблокировать API джойстиков для атомарного доступа.
- [`io\input\UnlockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L4866) — Снять блокировку атомарного доступа к API джойстиков.
- [`io\input\UpdateGamepads`](../../docs/core_catalog/bindings/io.lm2#L4867) — Вручную обработать обновления геймпадов, если цикл событий не используется.
- [`io\input\UpdateJoysticks`](../../docs/core_catalog/bindings/io.lm2#L4869) — Обновить текущее состояние открытых джойстиков.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Gamepad или joystick — открытое устройство, которое закрывает соответствующая функция.

- [`io\input\CloseGamepad`](../../docs/core_catalog/bindings/io.lm2#L4646) — Закрыть геймпад, открытый через `SDL_OpenGamepad()`.
- [`io\input\CloseJoystick`](../../docs/core_catalog/bindings/io.lm2#L4648) — Закрыть джойстик, открытый через `SDL_OpenJoystick()`.

### Оси и направленные органы ввода

Значение оси, шара или hat описывает текущее положение соответствующего органа ввода.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `joystick` | Открытое устройство для чтения состояния; SetJoystickVirtual* получает виртуальный joystick. |
| `axis`, `str`, `ball`, `hat` | Axis у gamepad — SDL_GamepadAxis, у joystick — индекс от 0; ball и hat также выбираются индексом. Str — имя оси для преобразования из строки. |
| `state`, `dx`, `dy` | Выходы: начальное значение оси в state или относительное перемещение trackball в dx/dy. |
| `value`, `xrel`, `yrel` | Входы виртуального устройства: value задаёт значение оси Sint16 либо маску SDL_HAT_*; xrel/yrel — относительное движение trackball. |

- [`io\input\GamepadHasAxis`](../../docs/core_catalog/bindings/io.lm2#L4664) — Проверить наличие заданной оси у геймпада.
- [`io\input\GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/io.lm2#L4672)
- [`io\input\GetGamepadAxis`](../../docs/core_catalog/bindings/io.lm2#L4674) — Получить текущее состояние оси геймпада.
- [`io\input\GetGamepadAxisFromString`](../../docs/core_catalog/bindings/io.lm2#L4675) — Преобразовать строку в значение `SDL_GamepadAxis`.
- [`io\input\GetGamepadStringForAxis`](../../docs/core_catalog/bindings/io.lm2#L4708) — Преобразовать значение `SDL_GamepadAxis` в строку.
- [`io\input\GetJoystickAxis`](../../docs/core_catalog/bindings/io.lm2#L4726) — Получить текущее состояние оси джойстика.
- [`io\input\GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/io.lm2#L4727) — Получить начальное состояние оси джойстика.
- [`io\input\GetJoystickBall`](../../docs/core_catalog/bindings/io.lm2#L4728) — Получить изменение координат трекбола с предыдущего опроса.
- [`io\input\GetJoystickHat`](../../docs/core_catalog/bindings/io.lm2#L4737) — Получить текущее состояние переключателя POV джойстика.
- [`io\input\GetNumJoystickBalls`](../../docs/core_catalog/bindings/io.lm2#L4775) — Получить число трекболов джойстика.
- [`io\input\GetNumJoystickHats`](../../docs/core_catalog/bindings/io.lm2#L4777) — Получить число переключателей POV джойстика.
- [`io\input\SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/io.lm2#L4848) — Задать состояние оси открытого виртуального джойстика.
- [`io\input\SetJoystickVirtualBall`](../../docs/core_catalog/bindings/io.lm2#L4849) — Создать движение трекбола на открытом виртуальном джойстике.
- [`io\input\SetJoystickVirtualHat`](../../docs/core_catalog/bindings/io.lm2#L4851) — Задать состояние переключателя POV открытого виртуального джойстика.

### Кнопки и их обозначения

Функции читают состояния кнопок и связывают их идентификаторы с обозначениями.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `button`, `joystick` | Открытое устройство и выбранная кнопка. У gamepad используется SDL_GamepadButton, у joystick — индекс от 0. |
| `str`, `type` | Str — имя кнопки для преобразования; type — SDL_GamepadType для выбора обозначения кнопки по виду контроллера. |
| `down` | Новое состояние кнопки виртуального joystick: true — нажата, false — отпущена. |

- [`io\input\GamepadHasButton`](../../docs/core_catalog/bindings/io.lm2#L4665) — Проверить наличие заданной кнопки у геймпада.
- [`io\input\GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/io.lm2#L4673)
- [`io\input\GetGamepadButton`](../../docs/core_catalog/bindings/io.lm2#L4677) — Получить текущее состояние кнопки геймпада.
- [`io\input\GetGamepadButtonFromString`](../../docs/core_catalog/bindings/io.lm2#L4678) — Преобразовать строку в значение `SDL_GamepadButton`.
- [`io\input\GetGamepadButtonLabel`](../../docs/core_catalog/bindings/io.lm2#L4679) — Получить обозначение кнопки геймпада.
- [`io\input\GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/io.lm2#L4680) — Получить обозначение кнопки геймпада.
- [`io\input\GetGamepadStringForButton`](../../docs/core_catalog/bindings/io.lm2#L4709) — Преобразовать значение `SDL_GamepadButton` в строку.
- [`io\input\GetJoystickButton`](../../docs/core_catalog/bindings/io.lm2#L4729) — Получить текущее состояние кнопки джойстика.
- [`io\input\GetNumJoystickButtons`](../../docs/core_catalog/bindings/io.lm2#L4776) — Получить число кнопок джойстика.
- [`io\input\SetJoystickVirtualButton`](../../docs/core_catalog/bindings/io.lm2#L4850) — Задать состояние кнопки открытого виртуального джойстика.

### Сенсоры и сенсорные панели

Отдельные функции получают данные сенсоров и контактов панели выбранного устройства.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `type`, `joystick`, `enabled` | Устройство и SDL_SensorType выбирают сенсор; enabled включает получение его данных. |
| `data`, `num_values`, `sensor_timestamp` | GetGamepadSensorData записывает num_values значений float в data. SendJoystickVirtualSensorData читает этот массив; sensor_timestamp задаёт время измерения в наносекундах. |
| `touchpad`, `finger` | Индексы панели и пальца выбирают контакт. |
| `down`, `x`, `y`, `pressure` | GetGamepadTouchpadFinger записывает состояние контакта; SetJoystickVirtualTouchpad получает новые значения. X/y нормированы от 0 до 1 от верхнего левого угла, pressure задаёт давление, down — наличие контакта. |

GetGamepadSensorDataRate возвращает частоту обновления сенсора в герцах.

- [`io\input\GamepadHasSensor`](../../docs/core_catalog/bindings/io.lm2#L4666)
- [`io\input\GamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L4667) — Проверить, включена ли передача данных датчика геймпада.
- [`io\input\GetGamepadSensorData`](../../docs/core_catalog/bindings/io.lm2#L4704) — Получить текущее состояние датчика геймпада.
- [`io\input\GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/io.lm2#L4705) — Получить частоту событий датчика геймпада в секунду.
- [`io\input\GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/io.lm2#L4711) — Получить текущее состояние касания на тачпаде геймпада.
- [`io\input\GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/io.lm2#L4771) — Получить максимальное число одновременных касаний тачпада геймпада.
- [`io\input\GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/io.lm2#L4772) — Получить число тачпадов геймпада.
- [`io\input\SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/io.lm2#L4834) — Отправить обновление датчика открытого виртуального джойстика.
- [`io\input\SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L4842) — Включить или выключить передачу данных датчика геймпада.
- [`io\input\SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/io.lm2#L4852) — Задать состояние касания тачпада открытого виртуального джойстика.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `joystick` | Открытое устройство для запроса соединения, питания либо связанного joystick/Steam handle. |
| `percent` | Выходной заряд в процентах; -1 означает, что оценка неизвестна. |
| `count` | Выходное число ID в возвращённом списке устройств. |

- [`io\input\GetGamepadConnectionState`](../../docs/core_catalog/bindings/io.lm2#L4681) — Получить состояние подключения геймпада.
- [`io\input\GetGamepadJoystick`](../../docs/core_catalog/bindings/io.lm2#L4687) — Получить джойстик, лежащий в основе геймпада.
- [`io\input\GetGamepadPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L4698) — Получить состояние батареи геймпада.
- [`io\input\GetGamepadSteamHandle`](../../docs/core_catalog/bindings/io.lm2#L4707) — Получить дескриптор Steam Input открытого геймпада, если доступен.
- [`io\input\GetGamepads`](../../docs/core_catalog/bindings/io.lm2#L4717) — Получить список подключённых геймпадов.
- [`io\input\GetJoystickConnectionState`](../../docs/core_catalog/bindings/io.lm2#L4730) — Получить состояние подключения джойстика.
- [`io\input\GetJoystickPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L4745) — Получить состояние батареи джойстика.
- [`io\input\GetJoysticks`](../../docs/core_catalog/bindings/io.lm2#L4756) — Получить список подключённых джойстиков.

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

| Аргументы | Назначение и применение |
| --- | --- |
| `gamepad`, `instance_id`, `joystick` | Открытое устройство или его ID для запроса имени, свойств и идентификаторов. |
| `player_index` | Номер игрока: вход при поиске устройства или назначении номера через Set*PlayerIndex. |
| `guid`, `vendor`, `product`, `version`, `crc16` | GetJoystickGUIDInfo разбирает входной GUID и записывает vendor/product/version/crc16 через выходные указатели. |
| `type`, `str` | SDL_GamepadType и его строковое имя для взаимного преобразования. |

- [`io\input\GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L4682) — Получить версию прошивки открытого геймпада, если доступна.
- [`io\input\GetGamepadFromID`](../../docs/core_catalog/bindings/io.lm2#L4683) — Получить открытый `SDL_Gamepad` по идентификатору экземпляра джойстика.
- [`io\input\GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4684) — Получить `SDL_Gamepad` по индексу игрока.
- [`io\input\GetGamepadGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L4685) — Получить GUID геймпада, определяемый реализацией.
- [`io\input\GetGamepadID`](../../docs/core_catalog/bindings/io.lm2#L4686) — Получить идентификатор экземпляра открытого геймпада.
- [`io\input\GetGamepadName`](../../docs/core_catalog/bindings/io.lm2#L4692) — Получить имя открытого геймпада, определяемое реализацией.
- [`io\input\GetGamepadNameForID`](../../docs/core_catalog/bindings/io.lm2#L4693) — Получить имя геймпада, определяемое реализацией.
- [`io\input\GetGamepadPath`](../../docs/core_catalog/bindings/io.lm2#L4694) — Получить путь открытого геймпада, определяемый реализацией.
- [`io\input\GetGamepadPathForID`](../../docs/core_catalog/bindings/io.lm2#L4695) — Получить путь геймпада, определяемый реализацией.
- [`io\input\GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4696) — Получить индекс игрока для открытого геймпада.
- [`io\input\GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L4697) — Получить индекс игрока для геймпада.
- [`io\input\GetGamepadProduct`](../../docs/core_catalog/bindings/io.lm2#L4699) — Получить USB Product ID открытого геймпада, если доступен.
- [`io\input\GetGamepadProductForID`](../../docs/core_catalog/bindings/io.lm2#L4700) — Получить USB Product ID геймпада, если доступен.
- [`io\input\GetGamepadProductVersion`](../../docs/core_catalog/bindings/io.lm2#L4701) — Получить версию устройства открытого геймпада, если доступна.
- [`io\input\GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L4702) — Получить версию устройства геймпада, если доступна.
- [`io\input\GetGamepadProperties`](../../docs/core_catalog/bindings/io.lm2#L4703) — Получить свойства открытого геймпада.
- [`io\input\GetGamepadSerial`](../../docs/core_catalog/bindings/io.lm2#L4706) — Получить серийный номер открытого геймпада, если доступен.
- [`io\input\GetGamepadStringForType`](../../docs/core_catalog/bindings/io.lm2#L4710) — Преобразовать значение `SDL_GamepadType` в строку.
- [`io\input\GetGamepadType`](../../docs/core_catalog/bindings/io.lm2#L4712) — Получить тип открытого геймпада.
- [`io\input\GetGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L4713) — Получить тип геймпада.
- [`io\input\GetGamepadTypeFromString`](../../docs/core_catalog/bindings/io.lm2#L4714) — Преобразовать строку в значение `SDL_GamepadType`.
- [`io\input\GetGamepadVendor`](../../docs/core_catalog/bindings/io.lm2#L4715) — Получить USB Vendor ID открытого геймпада, если доступен.
- [`io\input\GetGamepadVendorForID`](../../docs/core_catalog/bindings/io.lm2#L4716) — Получить USB Vendor ID геймпада, если доступен.
- [`io\input\GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L4731) — Получить версию прошивки открытого джойстика, если доступна.
- [`io\input\GetJoystickFromID`](../../docs/core_catalog/bindings/io.lm2#L4732) — Получить открытый `SDL_Joystick` по идентификатору экземпляра.
- [`io\input\GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4733) — Получить `SDL_Joystick` по индексу игрока.
- [`io\input\GetJoystickGUID`](../../docs/core_catalog/bindings/io.lm2#L4734) — Получить GUID джойстика, определяемый реализацией.
- [`io\input\GetJoystickGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L4735) — Получить GUID джойстика, определяемый реализацией.
- [`io\input\GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/io.lm2#L4736) — Получить сведения об устройстве, закодированные в `SDL_GUID`.
- [`io\input\GetJoystickID`](../../docs/core_catalog/bindings/io.lm2#L4738) — Получить идентификатор экземпляра открытого джойстика.
- [`io\input\GetJoystickName`](../../docs/core_catalog/bindings/io.lm2#L4739) — Получить имя джойстика, определяемое реализацией.
- [`io\input\GetJoystickNameForID`](../../docs/core_catalog/bindings/io.lm2#L4740) — Получить имя джойстика, определяемое реализацией.
- [`io\input\GetJoystickPath`](../../docs/core_catalog/bindings/io.lm2#L4741) — Получить путь джойстика, определяемый реализацией.
- [`io\input\GetJoystickPathForID`](../../docs/core_catalog/bindings/io.lm2#L4742) — Получить путь джойстика, определяемый реализацией.
- [`io\input\GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4743) — Получить индекс игрока для открытого джойстика.
- [`io\input\GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L4744) — Получить индекс игрока для джойстика.
- [`io\input\GetJoystickProduct`](../../docs/core_catalog/bindings/io.lm2#L4746) — Получить USB Product ID открытого джойстика, если доступен.
- [`io\input\GetJoystickProductForID`](../../docs/core_catalog/bindings/io.lm2#L4747) — Получить USB Product ID джойстика, если доступен.
- [`io\input\GetJoystickProductVersion`](../../docs/core_catalog/bindings/io.lm2#L4748) — Получить версию устройства открытого джойстика, если доступна.
- [`io\input\GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L4749) — Получить версию устройства джойстика, если доступна.
- [`io\input\GetJoystickProperties`](../../docs/core_catalog/bindings/io.lm2#L4750) — Получить свойства джойстика.
- [`io\input\GetJoystickSerial`](../../docs/core_catalog/bindings/io.lm2#L4751) — Получить серийный номер открытого джойстика, если доступен.
- [`io\input\GetJoystickType`](../../docs/core_catalog/bindings/io.lm2#L4752) — Получить тип открытого джойстика.
- [`io\input\GetJoystickTypeForID`](../../docs/core_catalog/bindings/io.lm2#L4753) — Получить тип джойстика, если доступен.
- [`io\input\GetJoystickVendor`](../../docs/core_catalog/bindings/io.lm2#L4754) — Получить USB Vendor ID открытого джойстика, если доступен.
- [`io\input\GetJoystickVendorForID`](../../docs/core_catalog/bindings/io.lm2#L4755) — Получить USB Vendor ID джойстика, если доступен.
- [`io\input\GetNumJoystickAxes`](../../docs/core_catalog/bindings/io.lm2#L4774) — Получить число осей управления джойстика.
- [`io\input\GetRealGamepadType`](../../docs/core_catalog/bindings/io.lm2#L4779) — Получить тип открытого геймпада без учёта переопределения схемой привязок.
- [`io\input\GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L4780) — Получить тип геймпада без учёта переопределения схемой привязок.
- [`io\input\SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4841) — Задать индекс игрока для открытого геймпада.
- [`io\input\SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4847) — Задать индекс игрока для открытого джойстика.

### Эффекты и индикация

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

| Аргументы | Назначение и применение |
| --- | --- |
| `joystick`, `gamepad` | Открытое устройство, которому отправляются эффекты или цвет LED. |
| `low_frequency_rumble`, `high_frequency_rumble`, `duration_ms`, `left_rumble`, `right_rumble` | Сила соответствующих моторов задаётся Uint16 от 0 до 65535, длительность — в миллисекундах. Нулевые силы останавливают вибрацию. |
| `data`, `size` | Send*Effect читает описание эффекта из входного буфера на size байтов; формат зависит от устройства. |
| `red`, `green`, `blue` | Входные компоненты LED от 0 до 255. |

- [`io\input\IsJoystickHaptic`](../../docs/core_catalog/bindings/io.lm2#L4804) — Проверить наличие тактильной отдачи у джойстика.
- [`io\input\OpenHapticFromJoystick`](../../docs/core_catalog/bindings/io.lm2#L4812) — Открыть устройство тактильной отдачи джойстика.
- [`io\input\RumbleGamepad`](../../docs/core_catalog/bindings/io.lm2#L4826) — Запустить вибрацию геймпада.
- [`io\input\RumbleGamepadTriggers`](../../docs/core_catalog/bindings/io.lm2#L4827) — Запустить вибрацию курков геймпада.
- [`io\input\RumbleJoystick`](../../docs/core_catalog/bindings/io.lm2#L4828) — Запустить вибрацию.
- [`io\input\RumbleJoystickTriggers`](../../docs/core_catalog/bindings/io.lm2#L4829) — Запустить вибрацию курков джойстика.
- [`io\input\SendGamepadEffect`](../../docs/core_catalog/bindings/io.lm2#L4832) — Отправить пакет эффекта, специфичного для геймпада.
- [`io\input\SendJoystickEffect`](../../docs/core_catalog/bindings/io.lm2#L4833) — Отправить пакет эффекта, специфичного для джойстика.
- [`io\input\SetGamepadLED`](../../docs/core_catalog/bindings/io.lm2#L4839) — Изменить цвет светодиода геймпада.
- [`io\input\SetJoystickLED`](../../docs/core_catalog/bindings/io.lm2#L4846) — Изменить цвет светодиода джойстика.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Instance_id — SDL_JoystickID устройства; Open возвращает открытый gamepad или joystick для следующих операций.

- [`io\input\OpenGamepad`](../../docs/core_catalog/bindings/io.lm2#L4810) — Открыть геймпад.
- [`io\input\OpenJoystick`](../../docs/core_catalog/bindings/io.lm2#L4814) — Открыть джойстик.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

Enabled включает или выключает события gamepad либо joystick.

- [`io\input\SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L4838) — Включить или выключить обработку событий геймпадов.
- [`io\input\SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L4845) — Включить или выключить обработку событий джойстиков.

<a id="purpose-touch"></a>
## Сенсорный ввод и перо

Контакт или перо имеет идентификатор и координаты; дополнительные свойства зависят от устройства.

| Аргументы | Назначение и применение |
| --- | --- |
| `instance_id` | SDL_PenID для запроса вида пера либо SDL_HapticID для открытия тактильного устройства. |
| `touchID` | Сенсорное устройство для запроса имени, типа или текущих контактов. |
| `count` | Выходное число устройств или пальцев в возвращённом массиве. |

- [`io\input\GetPenDeviceType`](../../docs/core_catalog/bindings/io.lm2#L4778) — Получить тип устройства заданного пера.
- [`io\input\GetTouchDeviceName`](../../docs/core_catalog/bindings/io.lm2#L4786) — Получить имя сенсорного устройства, сообщённое драйвером.
- [`io\input\GetTouchDeviceType`](../../docs/core_catalog/bindings/io.lm2#L4787) — Получить тип заданного сенсорного устройства.
- [`io\input\GetTouchDevices`](../../docs/core_catalog/bindings/io.lm2#L4788) — Получить список зарегистрированных сенсорных устройств.
- [`io\input\GetTouchFingers`](../../docs/core_catalog/bindings/io.lm2#L4789) — Получить список активных касаний заданного сенсорного устройства.
- [`io\input\OpenHaptic`](../../docs/core_catalog/bindings/io.lm2#L4811) — Открыть устройство тактильной отдачи.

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

- [`io\input\CloseHaptic`](../../docs/core_catalog/bindings/io.lm2#L4647) — Закрыть устройство тактильной отдачи, открытое через `SDL_OpenHaptic()`.
- [`io\input\CreateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L4652) — Создать новый эффект тактильной отдачи на заданном устройстве.
- [`io\input\DestroyHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L4656) — Удалить эффект тактильной отдачи на устройстве.
- [`io\input\GetHapticEffectStatus`](../../docs/core_catalog/bindings/io.lm2#L4719) — Получить состояние текущего эффекта на заданном устройстве тактильной отдачи.
- [`io\input\GetHapticFeatures`](../../docs/core_catalog/bindings/io.lm2#L4720) — Получить битовую маску возможностей устройства тактильной отдачи.
- [`io\input\GetHapticFromID`](../../docs/core_catalog/bindings/io.lm2#L4721) — Получить открытый `SDL_Haptic` по идентификатору экземпляра.
- [`io\input\GetHapticID`](../../docs/core_catalog/bindings/io.lm2#L4722) — Получить идентификатор экземпляра открытого устройства тактильной отдачи.
- [`io\input\GetHapticName`](../../docs/core_catalog/bindings/io.lm2#L4723) — Получить имя устройства тактильной отдачи, определяемое реализацией.
- [`io\input\GetHapticNameForID`](../../docs/core_catalog/bindings/io.lm2#L4724) — Получить имя устройства тактильной отдачи, определяемое реализацией.
- [`io\input\GetHaptics`](../../docs/core_catalog/bindings/io.lm2#L4725) — Получить список подключённых устройств тактильной отдачи.
- [`io\input\GetMaxHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L4764) — Получить число эффектов, хранимых устройством тактильной отдачи.
- [`io\input\GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/io.lm2#L4765) — Получить число эффектов, одновременно воспроизводимых устройством тактильной отдачи.
- [`io\input\GetNumHapticAxes`](../../docs/core_catalog/bindings/io.lm2#L4773) — Получить число осей тактильной отдачи устройства.
- [`io\input\HapticEffectSupported`](../../docs/core_catalog/bindings/io.lm2#L4792) — Проверить поддержку эффекта устройством тактильной отдачи.
- [`io\input\HapticRumbleSupported`](../../docs/core_catalog/bindings/io.lm2#L4793) — Проверить поддержку вибрации устройством тактильной отдачи.
- [`io\input\InitHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L4802) — Подготовить устройство тактильной отдачи к простой вибрации.
- [`io\input\PauseHaptic`](../../docs/core_catalog/bindings/io.lm2#L4815) — Приостановить устройство тактильной отдачи.
- [`io\input\PlayHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L4817) — Запустить простую вибрацию на устройстве тактильной отдачи.
- [`io\input\ResumeHaptic`](../../docs/core_catalog/bindings/io.lm2#L4825) — Возобновить работу устройства тактильной отдачи.
- [`io\input\RunHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L4830) — Запустить эффект на связанном с ним устройстве тактильной отдачи.
- [`io\input\SetHapticAutocenter`](../../docs/core_catalog/bindings/io.lm2#L4843) — Задать общий уровень автоцентрирования устройства.
- [`io\input\SetHapticGain`](../../docs/core_catalog/bindings/io.lm2#L4844) — Задать общий коэффициент усиления устройства тактильной отдачи.
- [`io\input\StopHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L4861) — Остановить эффект на связанном с ним устройстве тактильной отдачи.
- [`io\input\StopHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L4862) — Остановить все воспроизводимые эффекты устройства тактильной отдачи.
- [`io\input\StopHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L4863) — Остановить простую вибрацию устройства тактильной отдачи.
- [`io\input\UpdateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L4868) — Обновить свойства эффекта.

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

- [`io\input\AddEventWatch`](../../docs/core_catalog/bindings/io.lm2#L4639) — Добавить callback, вызываемый при добавлении события в очередь.
- [`io\input\EventEnabled`](../../docs/core_catalog/bindings/io.lm2#L4658) — Проверить, включена ли обработка событий заданного типа.
- [`io\input\FilterEvents`](../../docs/core_catalog/bindings/io.lm2#L4659) — Применить фильтр к текущей очереди событий, удалив события, для которых он вернул `false`.
- [`io\input\FlushEvent`](../../docs/core_catalog/bindings/io.lm2#L4660) — Удалить из очереди события заданного типа.
- [`io\input\FlushEvents`](../../docs/core_catalog/bindings/io.lm2#L4661) — Удалить из очереди события диапазона типов.
- [`io\input\HasEvent`](../../docs/core_catalog/bindings/io.lm2#L4794) — Проверить наличие события заданного типа в очереди.
- [`io\input\HasEvents`](../../docs/core_catalog/bindings/io.lm2#L4795) — Проверить наличие событий заданных типов в очереди.
- [`io\input\PeepEvents`](../../docs/core_catalog/bindings/io.lm2#L4816)
- [`io\input\PollEvent`](../../docs/core_catalog/bindings/io.lm2#L4818) — Получить ожидающие события.
- [`io\input\PumpEvents`](../../docs/core_catalog/bindings/io.lm2#L4819) — Обработать цикл событий, собрав события устройств ввода.
- [`io\input\PushEvent`](../../docs/core_catalog/bindings/io.lm2#L4820) — Добавить событие в очередь.
- [`io\input\RegisterEvents`](../../docs/core_catalog/bindings/io.lm2#L4821) — Выделить набор пользовательских событий и вернуть номер первого события.
- [`io\input\RemoveEventWatch`](../../docs/core_catalog/bindings/io.lm2#L4823) — Удалить callback наблюдения за событиями, добавленный через `SDL_AddEventWatch()`.
- [`io\input\WaitEvent`](../../docs/core_catalog/bindings/io.lm2#L4870) — Ожидать следующее событие без ограничения времени.
- [`io\input\WaitEventTimeout`](../../docs/core_catalog/bindings/io.lm2#L4871) — Ожидать следующее событие не дольше заданного числа миллисекунд.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `event`, `buf`, `buflen` | Event — входное событие. GetEventDescription записывает его описание в buf ёмкостью buflen байтов; GetWindowFromEvent возвращает связанное окно. |
| `filter`, `userdata` | Выходные указатели для установленного фильтра событий и данных, передаваемых ему. |

- [`io\input\GetEventDescription`](../../docs/core_catalog/bindings/io.lm2#L4670) — Получить описание события на английском языке.
- [`io\input\GetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L4671) — Получить текущий фильтр событий.
- [`io\input\GetWindowFromEvent`](../../docs/core_catalog/bindings/io.lm2#L4790) — Получить окно, связанное с событием.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `type`, `enabled` | Type выбирает тип события SDL; enabled включает или выключает его поступление. |
| `filter`, `userdata` | Новый фильтр событий и данные для его вызовов; фильтр решает, пропускать ли событие в очередь. |

- [`io\input\SetEventEnabled`](../../docs/core_catalog/bindings/io.lm2#L4836) — Включить или выключить обработку событий заданного типа.
- [`io\input\SetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L4837) — Задать фильтр всех событий перед добавлением во внутреннюю очередь.

[Все группы операторов](../operators.ru.md)
