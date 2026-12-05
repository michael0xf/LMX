# Окна

Окна — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `ui\window`.

Окно создают с размерами и свойствами, затем обслуживают его события и меняют состояние по запросам пользователя. Положение, видимость и режим отображения задаются отдельно; уничтожение окна завершает время жизни его ресурса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Создание и состояние окон](#purpose-lifecycle)
- [Размер, положение и отображение](#purpose-geometry)
- [Параметры, заголовок и оформление](#purpose-properties)
- [События и платформенное окружение](#purpose-events)

<a id="purpose-lifecycle"></a>
## Создание и состояние окон

Создание возвращает объект окна; его состояние определяет видимость и взаимодействие с окружением.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `ui\window\SDL_CreatePopupWindow` — Создать дочернее всплывающее окно у указанного родителя.
- `ui\window\SDL_CreateWindow` — Создать окно с заданными размерами и флагами.
- `ui\window\SDL_CreateWindowWithProperties` — Создать окно с заданными свойствами.
- `ui\window\SDL_GL_CreateContext` — Создать контекст OpenGL для окна и сделать его текущим.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `ui\window\SDL_DestroyWindow`
- `ui\window\SDL_DestroyWindowSurface` — Уничтожить поверхность, связанную с окном.
- `ui\window\SDL_GL_DestroyContext` — Удалить контекст OpenGL.
- `ui\window\SDL_GetClosestFullscreenDisplayMode` — Найти режим дисплея, наиболее близкий к запрошенному.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\window\SDL_GetGrabbedWindow` — Получить окно с активным захватом ввода.
- `ui\window\SDL_GetWindowKeyboardGrab` — Получить режим захвата клавиатуры окном.
- `ui\window\SDL_GetWindowMouseGrab` — Получить режим захвата мыши окном.
- `ui\window\SDL_GetWindowParent` — Получить родительское окно.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\window\SDL_HideWindow`
- `ui\window\SDL_MaximizeWindow` — Запросить развёртывание окна до максимально доступного размера.
- `ui\window\SDL_MinimizeWindow` — Запросить сворачивание окна в значок.
- `ui\window\SDL_RaiseWindow`
- `ui\window\SDL_RestoreWindow` — Восстановить размеры и положение свёрнутого или развёрнутого окна.
- `ui\window\SDL_ShowWindow`
- `ui\window\SDL_ShowWindowSystemMenu` — Показать системное меню окна.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\window\SDL_SetWindowFocusable` — Разрешить или запретить окну получать фокус ввода.
- `ui\window\SDL_SetWindowKeyboardGrab` — Установить режим захвата клавиатуры окном.
- `ui\window\SDL_SetWindowModal` — Переключить модальный режим окна.
- `ui\window\SDL_SetWindowMouseGrab` — Установить режим захвата мыши окном.
- `ui\window\SDL_SetWindowParent` — Назначить окно дочерним для указанного родительского окна.

<a id="purpose-geometry"></a>
## Размер, положение и отображение

Размер, положение и режим отображения меняются независимо и могут порождать события окна.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\window\SDL_EGL_GetCurrentDisplay` — Получить активный дисплей EGL.
- `ui\window\SDL_GetCurrentDisplayMode` — Получить сведения о текущем режиме дисплея.
- `ui\window\SDL_GetCurrentDisplayOrientation` — Получить ориентацию дисплея.
- `ui\window\SDL_GetDesktopDisplayMode` — Получить сведения о режиме дисплея рабочего стола.
- `ui\window\SDL_GetDisplayBounds` — Получить область рабочего стола, соответствующую дисплею.
- `ui\window\SDL_GetDisplayContentScale` — Получить масштаб содержимого дисплея.
- `ui\window\SDL_GetDisplayForPoint` — Получить дисплей, содержащий заданную точку.
- `ui\window\SDL_GetDisplayForRect` — Получить дисплей, содержащий основную часть заданного прямоугольника.
- `ui\window\SDL_GetDisplayForWindow` — Получить дисплей, на котором находится окно.
- `ui\window\SDL_GetDisplayName` — Получить имя дисплея в UTF-8.
- `ui\window\SDL_GetDisplayProperties` — Получить свойства дисплея.
- `ui\window\SDL_GetDisplayUsableBounds` — Получить доступную область рабочего стола на дисплее в экранных координатах.
- `ui\window\SDL_GetDisplays` — Получить список подключённых дисплеев.
- `ui\window\SDL_GetFullscreenDisplayModes` — Получить доступные полноэкранные режимы дисплея.
- `ui\window\SDL_GetNaturalDisplayOrientation` — Получить ориентацию дисплея без поворота.
- `ui\window\SDL_GetPrimaryDisplay`
- `ui\window\SDL_GetWindowAspectRatio` — Получить соотношение сторон клиентской области окна.
- `ui\window\SDL_GetWindowBordersSize` — Получить размеры рамки и оформления вокруг клиентской области окна.
- `ui\window\SDL_GetWindowDisplayScale` — Получить масштаб содержимого относительно пиксельных размеров окна.
- `ui\window\SDL_GetWindowFullscreenMode` — Получить режим дисплея для видимого полноэкранного окна.
- `ui\window\SDL_GetWindowMaximumSize` — Получить максимальные размеры клиентской области окна.
- `ui\window\SDL_GetWindowMinimumSize` — Получить минимальные размеры клиентской области окна.
- `ui\window\SDL_GetWindowPixelDensity` — Получить плотность пикселей окна.
- `ui\window\SDL_GetWindowPixelFormat` — Получить формат пикселей окна.
- `ui\window\SDL_GetWindowPosition` — Получить положение окна.
- `ui\window\SDL_GetWindowSize` — Получить размеры клиентской области окна.
- `ui\window\SDL_GetWindowSizeInPixels` — Получить размеры клиентской области окна в пикселях.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\window\SDL_SetWindowAspectRatio` — Запросить изменение соотношения сторон клиентской области окна.
- `ui\window\SDL_SetWindowBordered` — Установить состояние рамки окна.
- `ui\window\SDL_SetWindowFullscreen` — Запросить изменение полноэкранного состояния окна.
- `ui\window\SDL_SetWindowFullscreenMode` — Установить режим дисплея для видимого полноэкранного окна.
- `ui\window\SDL_SetWindowMaximumSize` — Установить максимальные размеры клиентской области окна.
- `ui\window\SDL_SetWindowMinimumSize` — Установить минимальные размеры клиентской области окна.
- `ui\window\SDL_SetWindowPosition` — Запросить изменение положения окна.
- `ui\window\SDL_SetWindowResizable` — Разрешить или запретить пользователю изменять размеры окна.
- `ui\window\SDL_SetWindowSize` — Запросить изменение размеров клиентской области окна.

<a id="purpose-properties"></a>
## Параметры, заголовок и оформление

Свойства меняют подпись, ограничения и оформление существующего окна.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\window\SDL_EGL_GetWindowSurface` — Получить поверхность EGL, связанную с окном.
- `ui\window\SDL_GetSystemTheme` — Получить текущую системную тему.
- `ui\window\SDL_GetWindowFlags` — Получить флаги окна.
- `ui\window\SDL_GetWindowOpacity` — Получить непрозрачность окна.
- `ui\window\SDL_GetWindowProgressState` — Получить состояние индикатора выполнения на значке окна в панели задач.
- `ui\window\SDL_GetWindowProgressValue` — Получить значение индикатора выполнения на значке окна в панели задач.
- `ui\window\SDL_GetWindowProperties` — Получить свойства окна.
- `ui\window\SDL_GetWindowSurface` — Получить поверхность SDL, связанную с окном.
- `ui\window\SDL_GetWindowSurfaceVSync` — Получить настройку VSync поверхности окна.
- `ui\window\SDL_GetWindowTitle` — Получить заголовок окна.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\window\SDL_SetWindowIcon` — Установить значок окна.
- `ui\window\SDL_SetWindowOpacity` — Установить непрозрачность окна.
- `ui\window\SDL_SetWindowProgressState` — Установить состояние индикатора выполнения на значке окна в панели задач.
- `ui\window\SDL_SetWindowProgressValue` — Установить значение индикатора выполнения на значке окна в панели задач.
- `ui\window\SDL_SetWindowShape` — Установить форму прозрачного окна.
- `ui\window\SDL_SetWindowSurfaceVSync` — Переключить VSync поверхности окна.
- `ui\window\SDL_SetWindowTitle` — Установить заголовок окна.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\window\SDL_UpdateWindowSurface` — Скопировать поверхность окна на экран.
- `ui\window\SDL_UpdateWindowSurfaceRects` — Скопировать выбранные области поверхности окна на экран.
- `ui\window\SDL_WindowHasSurface`

<a id="purpose-events"></a>
## События и платформенное окружение

События связывают окно с вводом и изменениями состояния платформы.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `ui\window\SDL_DisableScreenSaver` — Запретить гашение экрана заставкой.
- `ui\window\SDL_EGL_SetAttributeCallbacks` — Установить callbacks, задающие массивы `EGLAttrib` для инициализации EGL.
- `ui\window\SDL_EnableScreenSaver` — Разрешить гашение экрана заставкой.
- `ui\window\SDL_GL_SetAttribute` — Установить атрибут окна OpenGL до создания окна.
- `ui\window\SDL_GL_SetSwapInterval` — Установить интервал обмена буферов текущего контекста OpenGL.
- `ui\window\SDL_ScreenSaverEnabled` — Проверить, включена ли экранная заставка.
- `ui\window\SDL_SetWindowAlwaysOnTop`
- `ui\window\SDL_SetWindowFillDocument` — Растянуть окно на всю область текущего документа в Emscripten.
- `ui\window\SDL_SetWindowHitTest` — Установить callback, определяющий специальные свойства области окна.
- `ui\window\SDL_SetWindowMouseRect` — Ограничить курсор заданной областью окна.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `ui\window\SDL_EGL_GetCurrentConfig` — Получить активную конфигурацию EGL.
- `ui\window\SDL_EGL_GetProcAddress` — Получить функцию библиотеки EGL по имени.
- `ui\window\SDL_GL_GetAttribute` — Получить фактическое значение атрибута текущего контекста.
- `ui\window\SDL_GL_GetCurrentContext` — Получить активный контекст OpenGL.
- `ui\window\SDL_GL_GetCurrentWindow` — Получить активное окно OpenGL.
- `ui\window\SDL_GL_GetProcAddress` — Получить функцию OpenGL по имени.
- `ui\window\SDL_GL_GetSwapInterval` — Получить интервал обмена буферов текущего контекста OpenGL.
- `ui\window\SDL_GetCurrentVideoDriver` — Получить имя инициализированного видеодрайвера.
- `ui\window\SDL_GetNumVideoDrivers` — Получить число видеодрайверов, включённых в сборку SDL.
- `ui\window\SDL_GetVideoDriver` — Получить имя встроенного видеодрайвера.
- `ui\window\SDL_GetWindowFromID` — Найти окно по сохранённому ID.
- `ui\window\SDL_GetWindowICCProfile` — Получить исходные данные профиля ICC для экрана, на котором находится окно.
- `ui\window\SDL_GetWindowID` — Получить числовой ID окна.
- `ui\window\SDL_GetWindowMouseRect` — Получить прямоугольник ограничения мыши в окне.
- `ui\window\SDL_GetWindowSafeArea` — Получить безопасную область окна.
- `ui\window\SDL_GetWindows` — Получить список действительных окон.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `ui\window\SDL_FlashWindow` — Запросить привлечение внимания пользователя к окну.
- `ui\window\SDL_GL_ExtensionSupported` — Проверить поддержку расширения OpenGL текущим контекстом.
- `ui\window\SDL_GL_LoadLibrary` — Динамически загрузить библиотеку OpenGL.
- `ui\window\SDL_GL_MakeCurrent` — Подготовить контекст OpenGL для отрисовки в окне.
- `ui\window\SDL_GL_SwapWindow` — Обновить окно после отрисовки OpenGL.
- `ui\window\SDL_SyncWindow` — Дождаться завершения ожидающих изменений состояния окна.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `ui\window\SDL_GL_ResetAttributes` — Вернуть всем ранее установленным атрибутам контекста OpenGL значения по умолчанию.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `ui\window\SDL_GL_UnloadLibrary` — Выгрузить библиотеку OpenGL, загруженную через `SDL_GL_LoadLibrary()`.

[Все группы операторов](../operators.ru.md)
