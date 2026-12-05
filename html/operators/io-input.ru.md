# Устройства ввода

Устройства ввода — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `io\input`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Содержание

- [Клавиатура](#purpose-keyboard)
- [Мышь и курсор](#purpose-mouse)
- [Gamepad и joystick](#purpose-gamepad)
- [Сенсорный ввод и перо](#purpose-touch)
- [Тактильная обратная связь](#purpose-haptic)
- [События и устройства ввода](#purpose-events)

<a id="purpose-keyboard"></a>
## Клавиатура

- [`io\input\SDL_ClearComposition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4741) — Скрыть окно композиции IME, сохранив подсистему включённой.
- [`io\input\SDL_GetKeyFromName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5213) — Получить код клавиши по читаемому имени.
- [`io\input\SDL_GetKeyFromScancode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5214) — Получить код клавиши по сканкоду с учётом текущей раскладки.
- [`io\input\SDL_GetKeyName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5215) — Получить читаемое имя клавиши.
- [`io\input\SDL_GetKeyboardFocus`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5216) — Получить окно с текущим фокусом клавиатуры.
- [`io\input\SDL_GetKeyboardNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5217) — Получить имя клавиатуры.
- [`io\input\SDL_GetKeyboardState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5218) — Получить снимок текущего состояния клавиатуры.
- [`io\input\SDL_GetKeyboards`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5219) — Получить список подключённых клавиатур.
- [`io\input\SDL_GetModState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5227) — Получить текущее состояние клавиш-модификаторов.
- [`io\input\SDL_GetScancodeFromKey`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5308) — Получить сканкод по коду клавиши с учётом текущей раскладки.
- [`io\input\SDL_GetScancodeFromName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5309) — Получить сканкод по читаемому имени.
- [`io\input\SDL_GetScancodeName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5310) — Получить читаемое имя сканкода.
- [`io\input\SDL_GetTextInputArea`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5341) — Получить область ввода текста Unicode.
- [`io\input\SDL_HasKeyboard`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5447)
- [`io\input\SDL_HasScreenKeyboardSupport`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5462) — Проверить поддержку экранной клавиатуры платформой.
- [`io\input\SDL_ResetKeyboard`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5830) — Сбросить состояние клавиатуры.
- [`io\input\SDL_ScreenKeyboardShown`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5859) — Проверить, показана ли экранная клавиатура для заданного окна.
- [`io\input\SDL_SetModState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5946) — Задать текущее состояние клавиш-модификаторов.
- [`io\input\SDL_SetScancodeName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5964) — Задать читаемое имя сканкода.
- [`io\input\SDL_SetTextInputArea`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5975) — Задать область ввода текста Unicode.
- [`io\input\SDL_StartTextInput`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6036) — Начать приём событий ввода текста Unicode в окне.
- [`io\input\SDL_StartTextInputWithProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6037) — Начать приём событий ввода текста Unicode в окне с заданными свойствами ввода.
- [`io\input\SDL_StopTextInput`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6043) — Остановить приём событий ввода текста в окне.
- [`io\input\SDL_TextInputActive`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6077) — Проверить, включены ли для окна события ввода текста Unicode.

<a id="purpose-mouse"></a>
## Мышь и курсор

- [`io\input\SDL_CaptureMouse`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4735) — Захватить мышь для отслеживания ввода за пределами окна SDL.
- [`io\input\SDL_CreateAnimatedCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4781) — Создать анимированный цветной курсор.
- [`io\input\SDL_CreateColorCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4784) — Создать цветной курсор.
- [`io\input\SDL_CreateCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4787) — Создать курсор из заданных растровых данных и маски в формате MSB.
- [`io\input\SDL_CreateSystemCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4817) — Создать системный курсор.
- [`io\input\SDL_CursorVisible`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4833)
- [`io\input\SDL_DestroyCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4861) — Освободить ранее созданный курсор.
- [`io\input\SDL_GetCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5082) — Получить активный курсор.
- [`io\input\SDL_GetDefaultCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5089) — Получить курсор по умолчанию.
- [`io\input\SDL_GetGlobalMouseState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5167) — Запросить у платформы асинхронное состояние кнопок мыши и позицию системного курсора относительно рабочего стола.
- [`io\input\SDL_GetMice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5226) — Получить список подключённых мышей.
- [`io\input\SDL_GetMouseFocus`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5228) — Получить окно с текущим фокусом мыши.
- [`io\input\SDL_GetMouseNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5229) — Получить имя мыши.
- [`io\input\SDL_GetMouseState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5230) — Получить из кеша SDL состояние кнопок мыши и позицию курсора SDL относительно окна.
- [`io\input\SDL_GetRelativeMouseState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5281) — Получить из кеша SDL состояние кнопок мыши и накопленное перемещение с предыдущего вызова.
- [`io\input\SDL_GetWindowRelativeMouseMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5397) — Проверить, включён ли относительный режим мыши для окна.
- [`io\input\SDL_HasMouse`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5451)
- [`io\input\SDL_HideCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5465)
- [`io\input\SDL_IsMouseHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5509) — Проверить наличие тактильной отдачи у текущей мыши.
- [`io\input\SDL_OpenHapticFromMouse`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5652) — Попытаться открыть устройство тактильной отдачи текущей мыши.
- [`io\input\SDL_SetCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5902) — Задать активный курсор.
- [`io\input\SDL_SetRelativeMouseTransform`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5952) — Задать пользовательскую функцию преобразования относительного ввода мыши.
- [`io\input\SDL_SetWindowRelativeMouseMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6011) — Задать относительный режим мыши для окна.
- [`io\input\SDL_ShowCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6024)
- [`io\input\SDL_WarpMouseGlobal`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6155) — Переместить мышь в заданную позицию глобальных экранных координат.
- [`io\input\SDL_WarpMouseInWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6156) — Переместить курсор мыши в заданную позицию окна.

<a id="purpose-gamepad"></a>
## Gamepad и joystick

- [`io\input\SDL_AddGamepadMapping`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4638) — Добавить поддержку неизвестного SDL геймпада или изменить привязки существующего.
- [`io\input\SDL_AddGamepadMappingsFromFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4639) — Загрузить схемы привязок геймпадов из файла.
- [`io\input\SDL_AddGamepadMappingsFromIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4640) — Загрузить схемы привязок геймпадов из `SDL_IOStream`.
- [`io\input\SDL_AttachVirtualJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4680) — Подключить новый виртуальный джойстик.
- [`io\input\SDL_CloseGamepad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4751) — Закрыть геймпад, открытый через `SDL_OpenGamepad()`.
- [`io\input\SDL_CloseJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4754) — Закрыть джойстик, открытый через `SDL_OpenJoystick()`.
- [`io\input\SDL_DetachVirtualJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4879) — Отключить виртуальный джойстик.
- [`io\input\SDL_GamepadConnected`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5013) — Проверить, открыт ли геймпад и подключён ли он сейчас.
- [`io\input\SDL_GamepadEventsEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5014) — Проверить, включена ли обработка событий геймпадов.
- [`io\input\SDL_GamepadHasAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5015) — Проверить наличие заданной оси у геймпада.
- [`io\input\SDL_GamepadHasButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5016) — Проверить наличие заданной кнопки у геймпада.
- [`io\input\SDL_GamepadHasSensor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5017)
- [`io\input\SDL_GamepadSensorEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5018) — Проверить, включена ли передача данных датчика геймпада.
- [`io\input\SDL_GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5121)
- [`io\input\SDL_GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5122)
- [`io\input\SDL_GetGamepadAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5123) — Получить текущее состояние оси геймпада.
- [`io\input\SDL_GetGamepadAxisFromString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5124) — Преобразовать строку в значение `SDL_GamepadAxis`.
- [`io\input\SDL_GetGamepadBindings`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5125) — Получить привязки геймпада на уровне джойстиков SDL.
- [`io\input\SDL_GetGamepadButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5126) — Получить текущее состояние кнопки геймпада.
- [`io\input\SDL_GetGamepadButtonFromString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5127) — Преобразовать строку в значение `SDL_GamepadButton`.
- [`io\input\SDL_GetGamepadButtonLabel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5128) — Получить обозначение кнопки геймпада.
- [`io\input\SDL_GetGamepadButtonLabelForType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5129) — Получить обозначение кнопки геймпада.
- [`io\input\SDL_GetGamepadConnectionState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5130) — Получить состояние подключения геймпада.
- [`io\input\SDL_GetGamepadFirmwareVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5131) — Получить версию прошивки открытого геймпада, если доступна.
- [`io\input\SDL_GetGamepadFromID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5132) — Получить открытый `SDL_Gamepad` по идентификатору экземпляра джойстика.
- [`io\input\SDL_GetGamepadFromPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5133) — Получить `SDL_Gamepad` по индексу игрока.
- [`io\input\SDL_GetGamepadGUIDForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5134) — Получить GUID геймпада, определяемый реализацией.
- [`io\input\SDL_GetGamepadID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5135) — Получить идентификатор экземпляра открытого геймпада.
- [`io\input\SDL_GetGamepadJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5136) — Получить джойстик, лежащий в основе геймпада.
- [`io\input\SDL_GetGamepadMapping`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5137) — Получить текущую схему привязок геймпада.
- [`io\input\SDL_GetGamepadMappingForGUID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5138) — Получить строку привязок геймпада по GUID.
- [`io\input\SDL_GetGamepadMappingForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5139) — Получить схему привязок геймпада.
- [`io\input\SDL_GetGamepadMappings`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5140) — Получить текущие схемы привязок геймпадов.
- [`io\input\SDL_GetGamepadName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5141) — Получить имя открытого геймпада, определяемое реализацией.
- [`io\input\SDL_GetGamepadNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5142) — Получить имя геймпада, определяемое реализацией.
- [`io\input\SDL_GetGamepadPath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5143) — Получить путь открытого геймпада, определяемый реализацией.
- [`io\input\SDL_GetGamepadPathForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5144) — Получить путь геймпада, определяемый реализацией.
- [`io\input\SDL_GetGamepadPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5145) — Получить индекс игрока для открытого геймпада.
- [`io\input\SDL_GetGamepadPlayerIndexForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5146) — Получить индекс игрока для геймпада.
- [`io\input\SDL_GetGamepadPowerInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5147) — Получить состояние батареи геймпада.
- [`io\input\SDL_GetGamepadProduct`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5148) — Получить USB Product ID открытого геймпада, если доступен.
- [`io\input\SDL_GetGamepadProductForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5149) — Получить USB Product ID геймпада, если доступен.
- [`io\input\SDL_GetGamepadProductVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5150) — Получить версию устройства открытого геймпада, если доступна.
- [`io\input\SDL_GetGamepadProductVersionForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5151) — Получить версию устройства геймпада, если доступна.
- [`io\input\SDL_GetGamepadProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5152) — Получить свойства открытого геймпада.
- [`io\input\SDL_GetGamepadSensorData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5153) — Получить текущее состояние датчика геймпада.
- [`io\input\SDL_GetGamepadSensorDataRate`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5154) — Получить частоту событий датчика геймпада в секунду.
- [`io\input\SDL_GetGamepadSerial`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5155) — Получить серийный номер открытого геймпада, если доступен.
- [`io\input\SDL_GetGamepadSteamHandle`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5156) — Получить дескриптор Steam Input открытого геймпада, если доступен.
- [`io\input\SDL_GetGamepadStringForAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5157) — Преобразовать значение `SDL_GamepadAxis` в строку.
- [`io\input\SDL_GetGamepadStringForButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5158) — Преобразовать значение `SDL_GamepadButton` в строку.
- [`io\input\SDL_GetGamepadStringForType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5159) — Преобразовать значение `SDL_GamepadType` в строку.
- [`io\input\SDL_GetGamepadTouchpadFinger`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5160) — Получить текущее состояние касания на тачпаде геймпада.
- [`io\input\SDL_GetGamepadType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5161) — Получить тип открытого геймпада.
- [`io\input\SDL_GetGamepadTypeForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5162) — Получить тип геймпада.
- [`io\input\SDL_GetGamepadTypeFromString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5163) — Преобразовать строку в значение `SDL_GamepadType`.
- [`io\input\SDL_GetGamepadVendor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5164) — Получить USB Vendor ID открытого геймпада, если доступен.
- [`io\input\SDL_GetGamepadVendorForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5165) — Получить USB Vendor ID геймпада, если доступен.
- [`io\input\SDL_GetGamepads`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5166) — Получить список подключённых геймпадов.
- [`io\input\SDL_GetJoystickAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5182) — Получить текущее состояние оси джойстика.
- [`io\input\SDL_GetJoystickAxisInitialState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5183) — Получить начальное состояние оси джойстика.
- [`io\input\SDL_GetJoystickBall`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5184) — Получить изменение координат трекбола с предыдущего опроса.
- [`io\input\SDL_GetJoystickButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5185) — Получить текущее состояние кнопки джойстика.
- [`io\input\SDL_GetJoystickConnectionState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5186) — Получить состояние подключения джойстика.
- [`io\input\SDL_GetJoystickFirmwareVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5187) — Получить версию прошивки открытого джойстика, если доступна.
- [`io\input\SDL_GetJoystickFromID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5188) — Получить открытый `SDL_Joystick` по идентификатору экземпляра.
- [`io\input\SDL_GetJoystickFromPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5189) — Получить `SDL_Joystick` по индексу игрока.
- [`io\input\SDL_GetJoystickGUID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5190) — Получить GUID джойстика, определяемый реализацией.
- [`io\input\SDL_GetJoystickGUIDForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5191) — Получить GUID джойстика, определяемый реализацией.
- [`io\input\SDL_GetJoystickGUIDInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5192) — Получить сведения об устройстве, закодированные в `SDL_GUID`.
- [`io\input\SDL_GetJoystickHat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5193) — Получить текущее состояние переключателя POV джойстика.
- [`io\input\SDL_GetJoystickID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5194) — Получить идентификатор экземпляра открытого джойстика.
- [`io\input\SDL_GetJoystickName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5195) — Получить имя джойстика, определяемое реализацией.
- [`io\input\SDL_GetJoystickNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5196) — Получить имя джойстика, определяемое реализацией.
- [`io\input\SDL_GetJoystickPath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5197) — Получить путь джойстика, определяемый реализацией.
- [`io\input\SDL_GetJoystickPathForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5198) — Получить путь джойстика, определяемый реализацией.
- [`io\input\SDL_GetJoystickPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5199) — Получить индекс игрока для открытого джойстика.
- [`io\input\SDL_GetJoystickPlayerIndexForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5200) — Получить индекс игрока для джойстика.
- [`io\input\SDL_GetJoystickPowerInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5201) — Получить состояние батареи джойстика.
- [`io\input\SDL_GetJoystickProduct`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5202) — Получить USB Product ID открытого джойстика, если доступен.
- [`io\input\SDL_GetJoystickProductForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5203) — Получить USB Product ID джойстика, если доступен.
- [`io\input\SDL_GetJoystickProductVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5204) — Получить версию устройства открытого джойстика, если доступна.
- [`io\input\SDL_GetJoystickProductVersionForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5205) — Получить версию устройства джойстика, если доступна.
- [`io\input\SDL_GetJoystickProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5206) — Получить свойства джойстика.
- [`io\input\SDL_GetJoystickSerial`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5207) — Получить серийный номер открытого джойстика, если доступен.
- [`io\input\SDL_GetJoystickType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5208) — Получить тип открытого джойстика.
- [`io\input\SDL_GetJoystickTypeForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5209) — Получить тип джойстика, если доступен.
- [`io\input\SDL_GetJoystickVendor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5210) — Получить USB Vendor ID открытого джойстика, если доступен.
- [`io\input\SDL_GetJoystickVendorForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5211) — Получить USB Vendor ID джойстика, если доступен.
- [`io\input\SDL_GetJoysticks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5212) — Получить список подключённых джойстиков.
- [`io\input\SDL_GetNumGamepadTouchpadFingers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5236) — Получить максимальное число одновременных касаний тачпада геймпада.
- [`io\input\SDL_GetNumGamepadTouchpads`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5237) — Получить число тачпадов геймпада.
- [`io\input\SDL_GetNumJoystickAxes`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5239) — Получить число осей управления джойстика.
- [`io\input\SDL_GetNumJoystickBalls`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5240) — Получить число трекболов джойстика.
- [`io\input\SDL_GetNumJoystickButtons`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5241) — Получить число кнопок джойстика.
- [`io\input\SDL_GetNumJoystickHats`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5242) — Получить число переключателей POV джойстика.
- [`io\input\SDL_GetRealGamepadType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5270) — Получить тип открытого геймпада без учёта переопределения схемой привязок.
- [`io\input\SDL_GetRealGamepadTypeForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5271) — Получить тип геймпада без учёта переопределения схемой привязок.
- [`io\input\SDL_HasGamepad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5443)
- [`io\input\SDL_HasJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5446)
- [`io\input\SDL_IsGamepad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5505) — Проверить поддержку заданного джойстика интерфейсом геймпадов.
- [`io\input\SDL_IsJoystickHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5506) — Проверить наличие тактильной отдачи у джойстика.
- [`io\input\SDL_IsJoystickVirtual`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5507) — Проверить, является ли джойстик виртуальным.
- [`io\input\SDL_JoystickConnected`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5517) — Получить состояние заданного джойстика.
- [`io\input\SDL_JoystickEventsEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5519) — Проверить, включена ли обработка событий джойстиков.
- [`io\input\SDL_LockJoysticks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5576) — Заблокировать API джойстиков для атомарного доступа.
- [`io\input\SDL_OpenGamepad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5649) — Открыть геймпад.
- [`io\input\SDL_OpenHapticFromJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5651) — Открыть устройство тактильной отдачи джойстика.
- [`io\input\SDL_OpenJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5654) — Открыть джойстик.
- [`io\input\SDL_ReloadGamepadMappings`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5755) — Вернуть базу схем привязок SDL в начальное состояние.
- [`io\input\SDL_RumbleGamepad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5837) — Запустить вибрацию геймпада.
- [`io\input\SDL_RumbleGamepadTriggers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5838) — Запустить вибрацию курков геймпада.
- [`io\input\SDL_RumbleJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5839) — Запустить вибрацию.
- [`io\input\SDL_RumbleJoystickTriggers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5840) — Запустить вибрацию курков джойстика.
- [`io\input\SDL_SendGamepadEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5869) — Отправить пакет эффекта, специфичного для геймпада.
- [`io\input\SDL_SendJoystickEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5870) — Отправить пакет эффекта, специфичного для джойстика.
- [`io\input\SDL_SendJoystickVirtualSensorData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5871) — Отправить обновление датчика открытого виртуального джойстика.
- [`io\input\SDL_SetGamepadEventsEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5920) — Включить или выключить обработку событий геймпадов.
- [`io\input\SDL_SetGamepadLED`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5921) — Изменить цвет светодиода геймпада.
- [`io\input\SDL_SetGamepadMapping`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5922) — Задать текущую схему привязок джойстика или геймпада.
- [`io\input\SDL_SetGamepadPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5923) — Задать индекс игрока для открытого геймпада.
- [`io\input\SDL_SetGamepadSensorEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5924) — Включить или выключить передачу данных датчика геймпада.
- [`io\input\SDL_SetJoystickEventsEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5930) — Включить или выключить обработку событий джойстиков.
- [`io\input\SDL_SetJoystickLED`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5931) — Изменить цвет светодиода джойстика.
- [`io\input\SDL_SetJoystickPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5932) — Задать индекс игрока для открытого джойстика.
- [`io\input\SDL_SetJoystickVirtualAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5933) — Задать состояние оси открытого виртуального джойстика.
- [`io\input\SDL_SetJoystickVirtualBall`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5934) — Создать движение трекбола на открытом виртуальном джойстике.
- [`io\input\SDL_SetJoystickVirtualButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5935) — Задать состояние кнопки открытого виртуального джойстика.
- [`io\input\SDL_SetJoystickVirtualHat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5936) — Задать состояние переключателя POV открытого виртуального джойстика.
- [`io\input\SDL_SetJoystickVirtualTouchpad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5937) — Задать состояние касания тачпада открытого виртуального джойстика.
- [`io\input\SDL_UnlockJoysticks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6099) — Снять блокировку атомарного доступа к API джойстиков.
- [`io\input\SDL_UpdateGamepads`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6110) — Вручную обработать обновления геймпадов, если цикл событий не используется.
- [`io\input\SDL_UpdateJoysticks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6112) — Обновить текущее состояние открытых джойстиков.

<a id="purpose-touch"></a>
## Сенсорный ввод и перо

- [`io\input\SDL_GetPenDeviceType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5249) — Получить тип устройства заданного пера.
- [`io\input\SDL_GetTouchDeviceName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5357) — Получить имя сенсорного устройства, сообщённое драйвером.
- [`io\input\SDL_GetTouchDeviceType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5358) — Получить тип заданного сенсорного устройства.
- [`io\input\SDL_GetTouchDevices`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5359) — Получить список зарегистрированных сенсорных устройств.
- [`io\input\SDL_GetTouchFingers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5360) — Получить список активных касаний заданного сенсорного устройства.
- [`io\input\SDL_OpenHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5650) — Открыть устройство тактильной отдачи.

<a id="purpose-haptic"></a>
## Тактильная обратная связь

- [`io\input\SDL_CloseHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4752) — Закрыть устройство тактильной отдачи, открытое через `SDL_OpenHaptic()`.
- [`io\input\SDL_CreateHapticEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4801) — Создать новый эффект тактильной отдачи на заданном устройстве.
- [`io\input\SDL_DestroyHapticEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4865) — Удалить эффект тактильной отдачи на устройстве.
- [`io\input\SDL_GetHapticEffectStatus`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5170) — Получить состояние текущего эффекта на заданном устройстве тактильной отдачи.
- [`io\input\SDL_GetHapticFeatures`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5171) — Получить битовую маску возможностей устройства тактильной отдачи.
- [`io\input\SDL_GetHapticFromID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5172) — Получить открытый `SDL_Haptic` по идентификатору экземпляра.
- [`io\input\SDL_GetHapticID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5173) — Получить идентификатор экземпляра открытого устройства тактильной отдачи.
- [`io\input\SDL_GetHapticName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5174) — Получить имя устройства тактильной отдачи, определяемое реализацией.
- [`io\input\SDL_GetHapticNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5175) — Получить имя устройства тактильной отдачи, определяемое реализацией.
- [`io\input\SDL_GetHaptics`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5176) — Получить список подключённых устройств тактильной отдачи.
- [`io\input\SDL_GetMaxHapticEffects`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5223) — Получить число эффектов, хранимых устройством тактильной отдачи.
- [`io\input\SDL_GetMaxHapticEffectsPlaying`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5224) — Получить число эффектов, одновременно воспроизводимых устройством тактильной отдачи.
- [`io\input\SDL_GetNumHapticAxes`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5238) — Получить число осей тактильной отдачи устройства.
- [`io\input\SDL_HapticEffectSupported`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5410) — Проверить поддержку эффекта устройством тактильной отдачи.
- [`io\input\SDL_HapticRumbleSupported`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5424) — Проверить поддержку вибрации устройством тактильной отдачи.
- [`io\input\SDL_InitHapticRumble`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5491) — Подготовить устройство тактильной отдачи к простой вибрации.
- [`io\input\SDL_PauseHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5671) — Приостановить устройство тактильной отдачи.
- [`io\input\SDL_PlayHapticRumble`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5674) — Запустить простую вибрацию на устройстве тактильной отдачи.
- [`io\input\SDL_ResumeHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5835) — Возобновить работу устройства тактильной отдачи.
- [`io\input\SDL_RunHapticEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5842) — Запустить эффект на связанном с ним устройстве тактильной отдачи.
- [`io\input\SDL_SetHapticAutocenter`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5925) — Задать общий уровень автоцентрирования устройства.
- [`io\input\SDL_SetHapticGain`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5926) — Задать общий коэффициент усиления устройства тактильной отдачи.
- [`io\input\SDL_StopHapticEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6040) — Остановить эффект на связанном с ним устройстве тактильной отдачи.
- [`io\input\SDL_StopHapticEffects`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6041) — Остановить все воспроизводимые эффекты устройства тактильной отдачи.
- [`io\input\SDL_StopHapticRumble`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6042) — Остановить простую вибрацию устройства тактильной отдачи.
- [`io\input\SDL_UpdateHapticEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6111) — Обновить свойства эффекта.

<a id="purpose-events"></a>
## События и устройства ввода

- [`io\input\SDL_AddEventWatch`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4637) — Добавить callback, вызываемый при добавлении события в очередь.
- [`io\input\SDL_EventEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4915) — Проверить, включена ли обработка событий заданного типа.
- [`io\input\SDL_FilterEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4925) — Применить фильтр к текущей очереди событий, удалив события, для которых он вернул `false`.
- [`io\input\SDL_FlushEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4929) — Удалить из очереди события заданного типа.
- [`io\input\SDL_FlushEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4930) — Удалить из очереди события диапазона типов.
- [`io\input\SDL_GetEventDescription`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5108) — Получить описание события на английском языке.
- [`io\input\SDL_GetEventFilter`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5109) — Получить текущий фильтр событий.
- [`io\input\SDL_GetWindowFromEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5379) — Получить окно, связанное с событием.
- [`io\input\SDL_HasEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5440) — Проверить наличие события заданного типа в очереди.
- [`io\input\SDL_HasEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5441) — Проверить наличие событий заданных типов в очереди.
- [`io\input\SDL_PeepEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5672)
- [`io\input\SDL_PollEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5678) — Получить ожидающие события.
- [`io\input\SDL_PumpEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5682) — Обработать цикл событий, собрав события устройств ввода.
- [`io\input\SDL_PushEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5683) — Добавить событие в очередь.
- [`io\input\SDL_RegisterEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5744) — Выделить набор пользовательских событий и вернуть номер первого события.
- [`io\input\SDL_RemoveEventWatch`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5756) — Удалить callback наблюдения за событиями, добавленный через `SDL_AddEventWatch()`.
- [`io\input\SDL_SetEventEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5907) — Включить или выключить обработку событий заданного типа.
- [`io\input\SDL_SetEventFilter`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5908) — Задать фильтр всех событий перед добавлением во внутреннюю очередь.
- [`io\input\SDL_WaitEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6146) — Ожидать следующее событие без ограничения времени.
- [`io\input\SDL_WaitEventTimeout`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6147) — Ожидать следующее событие не дольше заданного числа миллисекунд.

[Все группы операторов](../operators.ru.md)
