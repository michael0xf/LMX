# Окна

Окна — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `ui\window`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Содержание

- [Создание и состояние окон](#purpose-lifecycle)
- [Размер, положение и отображение](#purpose-geometry)
- [Параметры, заголовок и оформление](#purpose-properties)
- [События и платформенное окружение](#purpose-events)

<a id="purpose-lifecycle"></a>
## Создание и состояние окон

- [`ui\window\SDL_CreatePopupWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4804) — Создать дочернее всплывающее окно у указанного родителя.
- [`ui\window\SDL_CreateWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4830) — Создать окно с заданными размерами и флагами.
- [`ui\window\SDL_CreateWindowWithProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4832) — Создать окно с заданными свойствами.
- [`ui\window\SDL_DestroyWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4876)
- [`ui\window\SDL_DestroyWindowSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4877) — Уничтожить поверхность, связанную с окном.
- [`ui\window\SDL_GL_CreateContext`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4944) — Создать контекст OpenGL для окна и сделать его текущим.
- [`ui\window\SDL_GL_DestroyContext`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4946) — Удалить контекст OpenGL.
- [`ui\window\SDL_GetClosestFullscreenDisplayMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5071) — Найти режим дисплея, наиболее близкий к запрошенному.
- [`ui\window\SDL_GetGrabbedWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5169) — Получить окно с активным захватом ввода.
- [`ui\window\SDL_GetWindowKeyboardGrab`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5384) — Получить режим захвата клавиатуры окном.
- [`ui\window\SDL_GetWindowMouseGrab`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5387) — Получить режим захвата мыши окном.
- [`ui\window\SDL_GetWindowParent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5390) — Получить родительское окно.
- [`ui\window\SDL_HideWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5466)
- [`ui\window\SDL_MaximizeWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5613) — Запросить развёртывание окна до максимально доступного размера.
- [`ui\window\SDL_MinimizeWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5621) — Запросить сворачивание окна в значок.
- [`ui\window\SDL_RaiseWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5709)
- [`ui\window\SDL_RestoreWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5832) — Восстановить размеры и положение свёрнутого или развёрнутого окна.
- [`ui\window\SDL_SetWindowFocusable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5995) — Разрешить или запретить окну получать фокус ввода.
- [`ui\window\SDL_SetWindowKeyboardGrab`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6000) — Установить режим захвата клавиатуры окном.
- [`ui\window\SDL_SetWindowModal`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6003) — Переключить модальный режим окна.
- [`ui\window\SDL_SetWindowMouseGrab`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6004) — Установить режим захвата мыши окном.
- [`ui\window\SDL_SetWindowParent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6007) — Назначить окно дочерним для указанного родительского окна.
- [`ui\window\SDL_ShowWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6031)
- [`ui\window\SDL_ShowWindowSystemMenu`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6032) — Показать системное меню окна.

<a id="purpose-geometry"></a>
## Размер, положение и отображение

- [`ui\window\SDL_EGL_GetCurrentDisplay`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4895) — Получить активный дисплей EGL.
- [`ui\window\SDL_GetCurrentDisplayMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5076) — Получить сведения о текущем режиме дисплея.
- [`ui\window\SDL_GetCurrentDisplayOrientation`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5077) — Получить ориентацию дисплея.
- [`ui\window\SDL_GetDesktopDisplayMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5092) — Получить сведения о режиме дисплея рабочего стола.
- [`ui\window\SDL_GetDisplayBounds`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5094) — Получить область рабочего стола, соответствующую дисплею.
- [`ui\window\SDL_GetDisplayContentScale`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5095) — Получить масштаб содержимого дисплея.
- [`ui\window\SDL_GetDisplayForPoint`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5096) — Получить дисплей, содержащий заданную точку.
- [`ui\window\SDL_GetDisplayForRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5097) — Получить дисплей, содержащий основную часть заданного прямоугольника.
- [`ui\window\SDL_GetDisplayForWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5098) — Получить дисплей, на котором находится окно.
- [`ui\window\SDL_GetDisplayName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5099) — Получить имя дисплея в UTF-8.
- [`ui\window\SDL_GetDisplayProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5101) — Получить свойства дисплея.
- [`ui\window\SDL_GetDisplayUsableBounds`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5102) — Получить доступную область рабочего стола на дисплее в экранных координатах.
- [`ui\window\SDL_GetDisplays`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5103) — Получить список подключённых дисплеев.
- [`ui\window\SDL_GetFullscreenDisplayModes`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5111) — Получить доступные полноэкранные режимы дисплея.
- [`ui\window\SDL_GetNaturalDisplayOrientation`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5231) — Получить ориентацию дисплея без поворота.
- [`ui\window\SDL_GetPrimaryDisplay`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5262)
- [`ui\window\SDL_GetWindowAspectRatio`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5373) — Получить соотношение сторон клиентской области окна.
- [`ui\window\SDL_GetWindowBordersSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5374) — Получить размеры рамки и оформления вокруг клиентской области окна.
- [`ui\window\SDL_GetWindowDisplayScale`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5377) — Получить масштаб содержимого относительно пиксельных размеров окна.
- [`ui\window\SDL_GetWindowFullscreenMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5381) — Получить режим дисплея для видимого полноэкранного окна.
- [`ui\window\SDL_GetWindowMaximumSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5385) — Получить максимальные размеры клиентской области окна.
- [`ui\window\SDL_GetWindowMinimumSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5386) — Получить минимальные размеры клиентской области окна.
- [`ui\window\SDL_GetWindowPixelDensity`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5391) — Получить плотность пикселей окна.
- [`ui\window\SDL_GetWindowPixelFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5392) — Получить формат пикселей окна.
- [`ui\window\SDL_GetWindowPosition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5393) — Получить положение окна.
- [`ui\window\SDL_GetWindowSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5399) — Получить размеры клиентской области окна.
- [`ui\window\SDL_GetWindowSizeInPixels`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5400) — Получить размеры клиентской области окна в пикселях.
- [`ui\window\SDL_SetWindowAspectRatio`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5991) — Запросить изменение соотношения сторон клиентской области окна.
- [`ui\window\SDL_SetWindowBordered`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5992) — Установить состояние рамки окна.
- [`ui\window\SDL_SetWindowFullscreen`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5996) — Запросить изменение полноэкранного состояния окна.
- [`ui\window\SDL_SetWindowFullscreenMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5997) — Установить режим дисплея для видимого полноэкранного окна.
- [`ui\window\SDL_SetWindowMaximumSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6001) — Установить максимальные размеры клиентской области окна.
- [`ui\window\SDL_SetWindowMinimumSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6002) — Установить минимальные размеры клиентской области окна.
- [`ui\window\SDL_SetWindowPosition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6008) — Запросить изменение положения окна.
- [`ui\window\SDL_SetWindowResizable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6012) — Разрешить или запретить пользователю изменять размеры окна.
- [`ui\window\SDL_SetWindowSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6014) — Запросить изменение размеров клиентской области окна.

<a id="purpose-properties"></a>
## Параметры, заголовок и оформление

- [`ui\window\SDL_EGL_GetWindowSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4897) — Получить поверхность EGL, связанную с окном.
- [`ui\window\SDL_GetSystemTheme`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5339) — Получить текущую системную тему.
- [`ui\window\SDL_GetWindowFlags`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5378) — Получить флаги окна.
- [`ui\window\SDL_GetWindowOpacity`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5389) — Получить непрозрачность окна.
- [`ui\window\SDL_GetWindowProgressState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5394) — Получить состояние индикатора выполнения на значке окна в панели задач.
- [`ui\window\SDL_GetWindowProgressValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5395) — Получить значение индикатора выполнения на значке окна в панели задач.
- [`ui\window\SDL_GetWindowProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5396) — Получить свойства окна.
- [`ui\window\SDL_GetWindowSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5401) — Получить поверхность SDL, связанную с окном.
- [`ui\window\SDL_GetWindowSurfaceVSync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5402) — Получить настройку VSync поверхности окна.
- [`ui\window\SDL_GetWindowTitle`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5403) — Получить заголовок окна.
- [`ui\window\SDL_SetWindowIcon`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5999) — Установить значок окна.
- [`ui\window\SDL_SetWindowOpacity`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6006) — Установить непрозрачность окна.
- [`ui\window\SDL_SetWindowProgressState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6009) — Установить состояние индикатора выполнения на значке окна в панели задач.
- [`ui\window\SDL_SetWindowProgressValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6010) — Установить значение индикатора выполнения на значке окна в панели задач.
- [`ui\window\SDL_SetWindowShape`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6013) — Установить форму прозрачного окна.
- [`ui\window\SDL_SetWindowSurfaceVSync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6015) — Переключить VSync поверхности окна.
- [`ui\window\SDL_SetWindowTitle`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6016) — Установить заголовок окна.
- [`ui\window\SDL_UpdateWindowSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6117) — Скопировать поверхность окна на экран.
- [`ui\window\SDL_UpdateWindowSurfaceRects`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6118) — Скопировать выбранные области поверхности окна на экран.
- [`ui\window\SDL_WindowHasSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6158)

<a id="purpose-events"></a>
## События и платформенное окружение

- [`ui\window\SDL_DisableScreenSaver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4882) — Запретить гашение экрана заставкой.
- [`ui\window\SDL_EGL_GetCurrentConfig`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4894) — Получить активную конфигурацию EGL.
- [`ui\window\SDL_EGL_GetProcAddress`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4896) — Получить функцию библиотеки EGL по имени.
- [`ui\window\SDL_EGL_SetAttributeCallbacks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4898) — Установить callbacks, задающие массивы `EGLAttrib` для инициализации EGL.
- [`ui\window\SDL_EnableScreenSaver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4903) — Разрешить гашение экрана заставкой.
- [`ui\window\SDL_FlashWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4926) — Запросить привлечение внимания пользователя к окну.
- [`ui\window\SDL_GL_ExtensionSupported`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4947) — Проверить поддержку расширения OpenGL текущим контекстом.
- [`ui\window\SDL_GL_GetAttribute`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4948) — Получить фактическое значение атрибута текущего контекста.
- [`ui\window\SDL_GL_GetCurrentContext`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4949) — Получить активный контекст OpenGL.
- [`ui\window\SDL_GL_GetCurrentWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4950) — Получить активное окно OpenGL.
- [`ui\window\SDL_GL_GetProcAddress`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4951) — Получить функцию OpenGL по имени.
- [`ui\window\SDL_GL_GetSwapInterval`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4952) — Получить интервал обмена буферов текущего контекста OpenGL.
- [`ui\window\SDL_GL_LoadLibrary`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4953) — Динамически загрузить библиотеку OpenGL.
- [`ui\window\SDL_GL_MakeCurrent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4954) — Подготовить контекст OpenGL для отрисовки в окне.
- [`ui\window\SDL_GL_ResetAttributes`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4955) — Вернуть всем ранее установленным атрибутам контекста OpenGL значения по умолчанию.
- [`ui\window\SDL_GL_SetAttribute`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4956) — Установить атрибут окна OpenGL до создания окна.
- [`ui\window\SDL_GL_SetSwapInterval`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4957) — Установить интервал обмена буферов текущего контекста OpenGL.
- [`ui\window\SDL_GL_SwapWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4958) — Обновить окно после отрисовки OpenGL.
- [`ui\window\SDL_GL_UnloadLibrary`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4959) — Выгрузить библиотеку OpenGL, загруженную через `SDL_GL_LoadLibrary()`.
- [`ui\window\SDL_GetCurrentVideoDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5081) — Получить имя инициализированного видеодрайвера.
- [`ui\window\SDL_GetNumVideoDrivers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5245) — Получить число видеодрайверов, включённых в сборку SDL.
- [`ui\window\SDL_GetVideoDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5372) — Получить имя встроенного видеодрайвера.
- [`ui\window\SDL_GetWindowFromID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5380) — Найти окно по сохранённому ID.
- [`ui\window\SDL_GetWindowICCProfile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5382) — Получить исходные данные профиля ICC для экрана, на котором находится окно.
- [`ui\window\SDL_GetWindowID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5383) — Получить числовой ID окна.
- [`ui\window\SDL_GetWindowMouseRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5388) — Получить прямоугольник ограничения мыши в окне.
- [`ui\window\SDL_GetWindowSafeArea`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5398) — Получить безопасную область окна.
- [`ui\window\SDL_GetWindows`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5404) — Получить список действительных окон.
- [`ui\window\SDL_ScreenSaverEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5860) — Проверить, включена ли экранная заставка.
- [`ui\window\SDL_SetWindowAlwaysOnTop`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5990)
- [`ui\window\SDL_SetWindowFillDocument`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5994) — Растянуть окно на всю область текущего документа в Emscripten.
- [`ui\window\SDL_SetWindowHitTest`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5998) — Установить callback, определяющий специальные свойства области окна.
- [`ui\window\SDL_SetWindowMouseRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6005) — Ограничить курсор заданной областью окна.
- [`ui\window\SDL_SyncWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6067) — Дождаться завершения ожидающих изменений состояния окна.

[Все группы операторов](../operators.ru.md)
