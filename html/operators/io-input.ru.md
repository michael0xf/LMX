# Устройства ввода

Устройства ввода — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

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

- `io\input\SDL_ClearComposition` — Скрыть окно композиции IME, сохранив подсистему включённой.

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

- `io\input\SDL_GetKeyFromName` — Получить код клавиши по читаемому имени.
- `io\input\SDL_GetKeyName` — Получить читаемое имя клавиши.

### Клавиши и текстовый ввод

Код клавиши и текстовый ввод имеют отдельные представления; используйте форму нужного вида события.

- `io\input\SDL_GetKeyFromScancode` — Получить код клавиши по сканкоду с учётом текущей раскладки.
- `io\input\SDL_GetKeyboardFocus` — Получить окно с текущим фокусом клавиатуры.
- `io\input\SDL_GetKeyboardNameForID` — Получить имя клавиатуры.
- `io\input\SDL_GetKeyboardState` — Получить снимок текущего состояния клавиатуры.
- `io\input\SDL_GetKeyboards` — Получить список подключённых клавиатур.
- `io\input\SDL_GetScancodeFromKey` — Получить сканкод по коду клавиши с учётом текущей раскладки.
- `io\input\SDL_GetScancodeFromName` — Получить сканкод по читаемому имени.
- `io\input\SDL_GetScancodeName` — Получить читаемое имя сканкода.
- `io\input\SDL_GetTextInputArea` — Получить область ввода текста Unicode.
- `io\input\SDL_HasKeyboard`
- `io\input\SDL_HasScreenKeyboardSupport` — Проверить поддержку экранной клавиатуры платформой.
- `io\input\SDL_ResetKeyboard` — Сбросить состояние клавиатуры.
- `io\input\SDL_ScreenKeyboardShown` — Проверить, показана ли экранная клавиатура для заданного окна.
- `io\input\SDL_SetScancodeName` — Задать читаемое имя сканкода.
- `io\input\SDL_SetTextInputArea` — Задать область ввода текста Unicode.
- `io\input\SDL_StartTextInput` — Начать приём событий ввода текста Unicode в окне.
- `io\input\SDL_StartTextInputWithProperties` — Начать приём событий ввода текста Unicode в окне с заданными свойствами ввода.
- `io\input\SDL_StopTextInput` — Остановить приём событий ввода текста в окне.
- `io\input\SDL_TextInputActive` — Проверить, включены ли для окна события ввода текста Unicode.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `io\input\SDL_GetModState` — Получить текущее состояние клавиш-модификаторов.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `io\input\SDL_SetModState` — Задать текущее состояние клавиш-модификаторов.

<a id="purpose-mouse"></a>
## Мышь и курсор

Запросы возвращают положение и кнопки, а настройки задают захват, относительное движение и отображение курсора.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `io\input\SDL_CaptureMouse` — Захватить мышь для отслеживания ввода за пределами окна SDL.
- `io\input\SDL_CursorVisible`
- `io\input\SDL_HasMouse`
- `io\input\SDL_HideCursor`
- `io\input\SDL_ShowCursor`
- `io\input\SDL_WarpMouseGlobal` — Переместить мышь в заданную позицию глобальных экранных координат.
- `io\input\SDL_WarpMouseInWindow` — Переместить курсор мыши в заданную позицию окна.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `io\input\SDL_CreateAnimatedCursor` — Создать анимированный цветной курсор.
- `io\input\SDL_CreateColorCursor` — Создать цветной курсор.
- `io\input\SDL_CreateCursor` — Создать курсор из заданных растровых данных и маски в формате MSB.
- `io\input\SDL_CreateSystemCursor` — Создать системный курсор.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `io\input\SDL_DestroyCursor` — Освободить ранее созданный курсор.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `io\input\SDL_GetCursor` — Получить активный курсор.
- `io\input\SDL_GetDefaultCursor` — Получить курсор по умолчанию.
- `io\input\SDL_GetGlobalMouseState` — Запросить у платформы асинхронное состояние кнопок мыши и позицию системного курсора относительно рабочего стола.
- `io\input\SDL_GetMice` — Получить список подключённых мышей.
- `io\input\SDL_GetMouseFocus` — Получить окно с текущим фокусом мыши.
- `io\input\SDL_GetMouseState` — Получить из кеша SDL состояние кнопок мыши и позицию курсора SDL относительно окна.
- `io\input\SDL_GetRelativeMouseState` — Получить из кеша SDL состояние кнопок мыши и накопленное перемещение с предыдущего вызова.
- `io\input\SDL_GetWindowRelativeMouseMode` — Проверить, включён ли относительный режим мыши для окна.

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

- `io\input\SDL_GetMouseNameForID` — Получить имя мыши.

### Эффекты и индикация

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

- `io\input\SDL_IsMouseHaptic` — Проверить наличие тактильной отдачи у текущей мыши.
- `io\input\SDL_OpenHapticFromMouse` — Попытаться открыть устройство тактильной отдачи текущей мыши.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `io\input\SDL_SetCursor` — Задать активный курсор.
- `io\input\SDL_SetRelativeMouseTransform` — Задать пользовательскую функцию преобразования относительного ввода мыши.
- `io\input\SDL_SetWindowRelativeMouseMode` — Задать относительный режим мыши для окна.

<a id="purpose-gamepad"></a>
## Gamepad и joystick

Joystick предоставляет оси и кнопки устройства; gamepad сопоставляет их стандартным органам управления.

### Раскладка и сопоставление элементов

Сопоставление связывает элементы конкретного устройства со стандартными органами gamepad.

- `io\input\SDL_AddGamepadMapping` — Добавить поддержку неизвестного SDL геймпада или изменить привязки существующего.
- `io\input\SDL_AddGamepadMappingsFromFile` — Загрузить схемы привязок геймпадов из файла.
- `io\input\SDL_AddGamepadMappingsFromIO` — Загрузить схемы привязок геймпадов из `SDL_IOStream`.
- `io\input\SDL_GetGamepadBindings` — Получить привязки геймпада на уровне джойстиков SDL.
- `io\input\SDL_GetGamepadMapping` — Получить текущую схему привязок геймпада.
- `io\input\SDL_GetGamepadMappingForGUID` — Получить строку привязок геймпада по GUID.
- `io\input\SDL_GetGamepadMappingForID` — Получить схему привязок геймпада.
- `io\input\SDL_GetGamepadMappings` — Получить текущие схемы привязок геймпадов.
- `io\input\SDL_ReloadGamepadMappings` — Вернуть базу схем привязок SDL в начальное состояние.
- `io\input\SDL_SetGamepadMapping` — Задать текущую схему привязок джойстика или геймпада.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `io\input\SDL_AttachVirtualJoystick` — Подключить новый виртуальный джойстик.
- `io\input\SDL_DetachVirtualJoystick` — Отключить виртуальный джойстик.
- `io\input\SDL_GamepadConnected` — Проверить, открыт ли геймпад и подключён ли он сейчас.
- `io\input\SDL_GamepadEventsEnabled` — Проверить, включена ли обработка событий геймпадов.
- `io\input\SDL_HasGamepad`
- `io\input\SDL_HasJoystick`
- `io\input\SDL_IsGamepad` — Проверить поддержку заданного джойстика интерфейсом геймпадов.
- `io\input\SDL_IsJoystickVirtual` — Проверить, является ли джойстик виртуальным.
- `io\input\SDL_JoystickConnected` — Получить состояние заданного джойстика.
- `io\input\SDL_JoystickEventsEnabled` — Проверить, включена ли обработка событий джойстиков.
- `io\input\SDL_LockJoysticks` — Заблокировать API джойстиков для атомарного доступа.
- `io\input\SDL_UnlockJoysticks` — Снять блокировку атомарного доступа к API джойстиков.
- `io\input\SDL_UpdateGamepads` — Вручную обработать обновления геймпадов, если цикл событий не используется.
- `io\input\SDL_UpdateJoysticks` — Обновить текущее состояние открытых джойстиков.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `io\input\SDL_CloseGamepad` — Закрыть геймпад, открытый через `SDL_OpenGamepad()`.
- `io\input\SDL_CloseJoystick` — Закрыть джойстик, открытый через `SDL_OpenJoystick()`.

### Оси и направленные органы ввода

Значение оси, шара или hat описывает текущее положение соответствующего органа ввода.

- `io\input\SDL_GamepadHasAxis` — Проверить наличие заданной оси у геймпада.
- `io\input\SDL_GetGamepadAppleSFSymbolsNameForAxis`
- `io\input\SDL_GetGamepadAxis` — Получить текущее состояние оси геймпада.
- `io\input\SDL_GetGamepadAxisFromString` — Преобразовать строку в значение `SDL_GamepadAxis`.
- `io\input\SDL_GetGamepadStringForAxis` — Преобразовать значение `SDL_GamepadAxis` в строку.
- `io\input\SDL_GetJoystickAxis` — Получить текущее состояние оси джойстика.
- `io\input\SDL_GetJoystickAxisInitialState` — Получить начальное состояние оси джойстика.
- `io\input\SDL_GetJoystickBall` — Получить изменение координат трекбола с предыдущего опроса.
- `io\input\SDL_GetJoystickHat` — Получить текущее состояние переключателя POV джойстика.
- `io\input\SDL_GetNumJoystickBalls` — Получить число трекболов джойстика.
- `io\input\SDL_GetNumJoystickHats` — Получить число переключателей POV джойстика.
- `io\input\SDL_SetJoystickVirtualAxis` — Задать состояние оси открытого виртуального джойстика.
- `io\input\SDL_SetJoystickVirtualBall` — Создать движение трекбола на открытом виртуальном джойстике.
- `io\input\SDL_SetJoystickVirtualHat` — Задать состояние переключателя POV открытого виртуального джойстика.

### Кнопки и их обозначения

Функции читают состояния кнопок и связывают их идентификаторы с обозначениями.

- `io\input\SDL_GamepadHasButton` — Проверить наличие заданной кнопки у геймпада.
- `io\input\SDL_GetGamepadAppleSFSymbolsNameForButton`
- `io\input\SDL_GetGamepadButton` — Получить текущее состояние кнопки геймпада.
- `io\input\SDL_GetGamepadButtonFromString` — Преобразовать строку в значение `SDL_GamepadButton`.
- `io\input\SDL_GetGamepadButtonLabel` — Получить обозначение кнопки геймпада.
- `io\input\SDL_GetGamepadButtonLabelForType` — Получить обозначение кнопки геймпада.
- `io\input\SDL_GetGamepadStringForButton` — Преобразовать значение `SDL_GamepadButton` в строку.
- `io\input\SDL_GetJoystickButton` — Получить текущее состояние кнопки джойстика.
- `io\input\SDL_GetNumJoystickButtons` — Получить число кнопок джойстика.
- `io\input\SDL_SetJoystickVirtualButton` — Задать состояние кнопки открытого виртуального джойстика.

### Сенсоры и сенсорные панели

Отдельные функции получают данные сенсоров и контактов панели выбранного устройства.

- `io\input\SDL_GamepadHasSensor`
- `io\input\SDL_GamepadSensorEnabled` — Проверить, включена ли передача данных датчика геймпада.
- `io\input\SDL_GetGamepadSensorData` — Получить текущее состояние датчика геймпада.
- `io\input\SDL_GetGamepadSensorDataRate` — Получить частоту событий датчика геймпада в секунду.
- `io\input\SDL_GetGamepadTouchpadFinger` — Получить текущее состояние касания на тачпаде геймпада.
- `io\input\SDL_GetNumGamepadTouchpadFingers` — Получить максимальное число одновременных касаний тачпада геймпада.
- `io\input\SDL_GetNumGamepadTouchpads` — Получить число тачпадов геймпада.
- `io\input\SDL_SendJoystickVirtualSensorData` — Отправить обновление датчика открытого виртуального джойстика.
- `io\input\SDL_SetGamepadSensorEnabled` — Включить или выключить передачу данных датчика геймпада.
- `io\input\SDL_SetJoystickVirtualTouchpad` — Задать состояние касания тачпада открытого виртуального джойстика.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `io\input\SDL_GetGamepadConnectionState` — Получить состояние подключения геймпада.
- `io\input\SDL_GetGamepadJoystick` — Получить джойстик, лежащий в основе геймпада.
- `io\input\SDL_GetGamepadPowerInfo` — Получить состояние батареи геймпада.
- `io\input\SDL_GetGamepadSteamHandle` — Получить дескриптор Steam Input открытого геймпада, если доступен.
- `io\input\SDL_GetGamepads` — Получить список подключённых геймпадов.
- `io\input\SDL_GetJoystickConnectionState` — Получить состояние подключения джойстика.
- `io\input\SDL_GetJoystickPowerInfo` — Получить состояние батареи джойстика.
- `io\input\SDL_GetJoysticks` — Получить список подключённых джойстиков.

### Идентификация и свойства устройства

Имена, идентификаторы и свойства позволяют выбрать устройство и прочитать его характеристики.

- `io\input\SDL_GetGamepadFirmwareVersion` — Получить версию прошивки открытого геймпада, если доступна.
- `io\input\SDL_GetGamepadFromID` — Получить открытый `SDL_Gamepad` по идентификатору экземпляра джойстика.
- `io\input\SDL_GetGamepadFromPlayerIndex` — Получить `SDL_Gamepad` по индексу игрока.
- `io\input\SDL_GetGamepadGUIDForID` — Получить GUID геймпада, определяемый реализацией.
- `io\input\SDL_GetGamepadID` — Получить идентификатор экземпляра открытого геймпада.
- `io\input\SDL_GetGamepadName` — Получить имя открытого геймпада, определяемое реализацией.
- `io\input\SDL_GetGamepadNameForID` — Получить имя геймпада, определяемое реализацией.
- `io\input\SDL_GetGamepadPath` — Получить путь открытого геймпада, определяемый реализацией.
- `io\input\SDL_GetGamepadPathForID` — Получить путь геймпада, определяемый реализацией.
- `io\input\SDL_GetGamepadPlayerIndex` — Получить индекс игрока для открытого геймпада.
- `io\input\SDL_GetGamepadPlayerIndexForID` — Получить индекс игрока для геймпада.
- `io\input\SDL_GetGamepadProduct` — Получить USB Product ID открытого геймпада, если доступен.
- `io\input\SDL_GetGamepadProductForID` — Получить USB Product ID геймпада, если доступен.
- `io\input\SDL_GetGamepadProductVersion` — Получить версию устройства открытого геймпада, если доступна.
- `io\input\SDL_GetGamepadProductVersionForID` — Получить версию устройства геймпада, если доступна.
- `io\input\SDL_GetGamepadProperties` — Получить свойства открытого геймпада.
- `io\input\SDL_GetGamepadSerial` — Получить серийный номер открытого геймпада, если доступен.
- `io\input\SDL_GetGamepadStringForType` — Преобразовать значение `SDL_GamepadType` в строку.
- `io\input\SDL_GetGamepadType` — Получить тип открытого геймпада.
- `io\input\SDL_GetGamepadTypeForID` — Получить тип геймпада.
- `io\input\SDL_GetGamepadTypeFromString` — Преобразовать строку в значение `SDL_GamepadType`.
- `io\input\SDL_GetGamepadVendor` — Получить USB Vendor ID открытого геймпада, если доступен.
- `io\input\SDL_GetGamepadVendorForID` — Получить USB Vendor ID геймпада, если доступен.
- `io\input\SDL_GetJoystickFirmwareVersion` — Получить версию прошивки открытого джойстика, если доступна.
- `io\input\SDL_GetJoystickFromID` — Получить открытый `SDL_Joystick` по идентификатору экземпляра.
- `io\input\SDL_GetJoystickFromPlayerIndex` — Получить `SDL_Joystick` по индексу игрока.
- `io\input\SDL_GetJoystickGUID` — Получить GUID джойстика, определяемый реализацией.
- `io\input\SDL_GetJoystickGUIDForID` — Получить GUID джойстика, определяемый реализацией.
- `io\input\SDL_GetJoystickGUIDInfo` — Получить сведения об устройстве, закодированные в `SDL_GUID`.
- `io\input\SDL_GetJoystickID` — Получить идентификатор экземпляра открытого джойстика.
- `io\input\SDL_GetJoystickName` — Получить имя джойстика, определяемое реализацией.
- `io\input\SDL_GetJoystickNameForID` — Получить имя джойстика, определяемое реализацией.
- `io\input\SDL_GetJoystickPath` — Получить путь джойстика, определяемый реализацией.
- `io\input\SDL_GetJoystickPathForID` — Получить путь джойстика, определяемый реализацией.
- `io\input\SDL_GetJoystickPlayerIndex` — Получить индекс игрока для открытого джойстика.
- `io\input\SDL_GetJoystickPlayerIndexForID` — Получить индекс игрока для джойстика.
- `io\input\SDL_GetJoystickProduct` — Получить USB Product ID открытого джойстика, если доступен.
- `io\input\SDL_GetJoystickProductForID` — Получить USB Product ID джойстика, если доступен.
- `io\input\SDL_GetJoystickProductVersion` — Получить версию устройства открытого джойстика, если доступна.
- `io\input\SDL_GetJoystickProductVersionForID` — Получить версию устройства джойстика, если доступна.
- `io\input\SDL_GetJoystickProperties` — Получить свойства джойстика.
- `io\input\SDL_GetJoystickSerial` — Получить серийный номер открытого джойстика, если доступен.
- `io\input\SDL_GetJoystickType` — Получить тип открытого джойстика.
- `io\input\SDL_GetJoystickTypeForID` — Получить тип джойстика, если доступен.
- `io\input\SDL_GetJoystickVendor` — Получить USB Vendor ID открытого джойстика, если доступен.
- `io\input\SDL_GetJoystickVendorForID` — Получить USB Vendor ID джойстика, если доступен.
- `io\input\SDL_GetNumJoystickAxes` — Получить число осей управления джойстика.
- `io\input\SDL_GetRealGamepadType` — Получить тип открытого геймпада без учёта переопределения схемой привязок.
- `io\input\SDL_GetRealGamepadTypeForID` — Получить тип геймпада без учёта переопределения схемой привязок.
- `io\input\SDL_SetGamepadPlayerIndex` — Задать индекс игрока для открытого геймпада.
- `io\input\SDL_SetJoystickPlayerIndex` — Задать индекс игрока для открытого джойстика.

### Эффекты и индикация

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

- `io\input\SDL_IsJoystickHaptic` — Проверить наличие тактильной отдачи у джойстика.
- `io\input\SDL_OpenHapticFromJoystick` — Открыть устройство тактильной отдачи джойстика.
- `io\input\SDL_RumbleGamepad` — Запустить вибрацию геймпада.
- `io\input\SDL_RumbleGamepadTriggers` — Запустить вибрацию курков геймпада.
- `io\input\SDL_RumbleJoystick` — Запустить вибрацию.
- `io\input\SDL_RumbleJoystickTriggers` — Запустить вибрацию курков джойстика.
- `io\input\SDL_SendGamepadEffect` — Отправить пакет эффекта, специфичного для геймпада.
- `io\input\SDL_SendJoystickEffect` — Отправить пакет эффекта, специфичного для джойстика.
- `io\input\SDL_SetGamepadLED` — Изменить цвет светодиода геймпада.
- `io\input\SDL_SetJoystickLED` — Изменить цвет светодиода джойстика.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `io\input\SDL_OpenGamepad` — Открыть геймпад.
- `io\input\SDL_OpenJoystick` — Открыть джойстик.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `io\input\SDL_SetGamepadEventsEnabled` — Включить или выключить обработку событий геймпадов.
- `io\input\SDL_SetJoystickEventsEnabled` — Включить или выключить обработку событий джойстиков.

<a id="purpose-touch"></a>
## Сенсорный ввод и перо

Контакт или перо имеет идентификатор и координаты; дополнительные свойства зависят от устройства.

- `io\input\SDL_GetPenDeviceType` — Получить тип устройства заданного пера.
- `io\input\SDL_GetTouchDeviceName` — Получить имя сенсорного устройства, сообщённое драйвером.
- `io\input\SDL_GetTouchDeviceType` — Получить тип заданного сенсорного устройства.
- `io\input\SDL_GetTouchDevices` — Получить список зарегистрированных сенсорных устройств.
- `io\input\SDL_GetTouchFingers` — Получить список активных касаний заданного сенсорного устройства.
- `io\input\SDL_OpenHaptic` — Открыть устройство тактильной отдачи.

<a id="purpose-haptic"></a>
## Тактильная обратная связь

Эффект создают с параметрами, запускают на выбранном устройстве и останавливают или освобождают после использования.

Устройство получает параметры вибрации, тактильного эффекта или световой индикации.

- `io\input\SDL_CloseHaptic` — Закрыть устройство тактильной отдачи, открытое через `SDL_OpenHaptic()`.
- `io\input\SDL_CreateHapticEffect` — Создать новый эффект тактильной отдачи на заданном устройстве.
- `io\input\SDL_DestroyHapticEffect` — Удалить эффект тактильной отдачи на устройстве.
- `io\input\SDL_GetHapticEffectStatus` — Получить состояние текущего эффекта на заданном устройстве тактильной отдачи.
- `io\input\SDL_GetHapticFeatures` — Получить битовую маску возможностей устройства тактильной отдачи.
- `io\input\SDL_GetHapticFromID` — Получить открытый `SDL_Haptic` по идентификатору экземпляра.
- `io\input\SDL_GetHapticID` — Получить идентификатор экземпляра открытого устройства тактильной отдачи.
- `io\input\SDL_GetHapticName` — Получить имя устройства тактильной отдачи, определяемое реализацией.
- `io\input\SDL_GetHapticNameForID` — Получить имя устройства тактильной отдачи, определяемое реализацией.
- `io\input\SDL_GetHaptics` — Получить список подключённых устройств тактильной отдачи.
- `io\input\SDL_GetMaxHapticEffects` — Получить число эффектов, хранимых устройством тактильной отдачи.
- `io\input\SDL_GetMaxHapticEffectsPlaying` — Получить число эффектов, одновременно воспроизводимых устройством тактильной отдачи.
- `io\input\SDL_GetNumHapticAxes` — Получить число осей тактильной отдачи устройства.
- `io\input\SDL_HapticEffectSupported` — Проверить поддержку эффекта устройством тактильной отдачи.
- `io\input\SDL_HapticRumbleSupported` — Проверить поддержку вибрации устройством тактильной отдачи.
- `io\input\SDL_InitHapticRumble` — Подготовить устройство тактильной отдачи к простой вибрации.
- `io\input\SDL_PauseHaptic` — Приостановить устройство тактильной отдачи.
- `io\input\SDL_PlayHapticRumble` — Запустить простую вибрацию на устройстве тактильной отдачи.
- `io\input\SDL_ResumeHaptic` — Возобновить работу устройства тактильной отдачи.
- `io\input\SDL_RunHapticEffect` — Запустить эффект на связанном с ним устройстве тактильной отдачи.
- `io\input\SDL_SetHapticAutocenter` — Задать общий уровень автоцентрирования устройства.
- `io\input\SDL_SetHapticGain` — Задать общий коэффициент усиления устройства тактильной отдачи.
- `io\input\SDL_StopHapticEffect` — Остановить эффект на связанном с ним устройстве тактильной отдачи.
- `io\input\SDL_StopHapticEffects` — Остановить все воспроизводимые эффекты устройства тактильной отдачи.
- `io\input\SDL_StopHapticRumble` — Остановить простую вибрацию устройства тактильной отдачи.
- `io\input\SDL_UpdateHapticEffect` — Обновить свойства эффекта.

<a id="purpose-events"></a>
## События и устройства ввода

Перечисление выбирает устройство, а события сообщают о его подключении и изменениях состояния.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `io\input\SDL_AddEventWatch` — Добавить callback, вызываемый при добавлении события в очередь.
- `io\input\SDL_EventEnabled` — Проверить, включена ли обработка событий заданного типа.
- `io\input\SDL_FilterEvents` — Применить фильтр к текущей очереди событий, удалив события, для которых он вернул `false`.
- `io\input\SDL_FlushEvent` — Удалить из очереди события заданного типа.
- `io\input\SDL_FlushEvents` — Удалить из очереди события диапазона типов.
- `io\input\SDL_HasEvent` — Проверить наличие события заданного типа в очереди.
- `io\input\SDL_HasEvents` — Проверить наличие событий заданных типов в очереди.
- `io\input\SDL_PeepEvents`
- `io\input\SDL_PollEvent` — Получить ожидающие события.
- `io\input\SDL_PumpEvents` — Обработать цикл событий, собрав события устройств ввода.
- `io\input\SDL_PushEvent` — Добавить событие в очередь.
- `io\input\SDL_RegisterEvents` — Выделить набор пользовательских событий и вернуть номер первого события.
- `io\input\SDL_RemoveEventWatch` — Удалить callback наблюдения за событиями, добавленный через `SDL_AddEventWatch()`.
- `io\input\SDL_WaitEvent` — Ожидать следующее событие без ограничения времени.
- `io\input\SDL_WaitEventTimeout` — Ожидать следующее событие не дольше заданного числа миллисекунд.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `io\input\SDL_GetEventDescription` — Получить описание события на английском языке.
- `io\input\SDL_GetEventFilter` — Получить текущий фильтр событий.
- `io\input\SDL_GetWindowFromEvent` — Получить окно, связанное с событием.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `io\input\SDL_SetEventEnabled` — Включить или выключить обработку событий заданного типа.
- `io\input\SDL_SetEventFilter` — Задать фильтр всех событий перед добавлением во внутреннюю очередь.

[Все группы операторов](../operators.ru.md)
