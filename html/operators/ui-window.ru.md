# Окна

Окна — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `w`, `h`, `flags`, `title` | Заголовок, ширина/высота в координатах окна и маска SDL_WindowFlags. |
| `parent`, `offset_x`, `offset_y` | Popup получает родительское окно и смещение относительно его начала координат. |
| `props` | Набор свойств для CreateWindowWithProperties. |
| `window` | Окно, для которого создаётся OpenGL context. |

- [`ui\window\SDL_CreatePopupWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44803) — Создать дочернее всплывающее окно у указанного родителя.
- [`ui\window\SDL_CreateWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45118) — Создать окно с заданными размерами и флагами.
- [`ui\window\SDL_CreateWindowWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45150) — Создать окно с заданными свойствами.
- [`ui\window\SDL_GL_CreateContext`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45963) — Создать контекст OpenGL для окна и сделать его текущим.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `context` | Окно, его surface либо OpenGL context, освобождаемые соответствующей Destroy-функцией. |
| `displayID`, `w`, `h`, `refresh_rate`, `include_high_density_modes`, `closest` | Запрос ближайшего fullscreen-режима: монитор, размеры и частота в герцах. Флаг включает режимы высокой плотности; closest — выходное описание найденного режима. |

- [`ui\window\SDL_DestroyWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45439)
- [`ui\window\SDL_DestroyWindowSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45451) — Уничтожить поверхность, связанную с окном.
- [`ui\window\SDL_GL_DestroyContext`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45975) — Удалить контекст OpenGL.
- [`ui\window\SDL_GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46846) — Найти режим дисплея, наиболее близкий к запрошенному.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Window выбирает окно для запроса захвата клавиатуры/мыши или родителя. GetGrabbedWindow вызывается без аргументов и возвращает окно с захватом.

- [`ui\window\SDL_GetGrabbedWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47990) — Получить окно с активным захватом ввода.
- [`ui\window\SDL_GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50493) — Получить режим захвата клавиатуры окном.
- [`ui\window\SDL_GetWindowMouseGrab`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50533) — Получить режим захвата мыши окном.
- [`ui\window\SDL_GetWindowParent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50569) — Получить родительское окно.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно для показа, скрытия, сворачивания, разворачивания или поднятия. |
| `x`, `y` | Входное положение системного меню в координатах клиентской области окна. |

- [`ui\window\SDL_HideWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51143)
- [`ui\window\SDL_MaximizeWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51963) — Запросить развёртывание окна до максимально доступного размера.
- [`ui\window\SDL_MinimizeWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52011) — Запросить сворачивание окна в значок.
- [`ui\window\SDL_RaiseWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52540)
- [`ui\window\SDL_RestoreWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53613) — Восстановить размеры и положение свёрнутого или развёрнутого окна.
- [`ui\window\SDL_ShowWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55935)
- [`ui\window\SDL_ShowWindowSystemMenu`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55947) — Показать системное меню окна.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Изменяемое окно. |
| `focusable`, `grabbed`, `modal` | Включение возможности фокуса, захвата ввода или модальности окна. |
| `parent` | Новое родительское окно. |

- [`ui\window\SDL_SetWindowFocusable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55446) — Разрешить или запретить окну получать фокус ввода.
- [`ui\window\SDL_SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55512) — Установить режим захвата клавиатуры окном.
- [`ui\window\SDL_SetWindowModal`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55553) — Переключить модальный режим окна.
- [`ui\window\SDL_SetWindowMouseGrab`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55566) — Установить режим захвата мыши окном.
- [`ui\window\SDL_SetWindowParent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55605) — Назначить окно дочерним для указанного родительского окна.

<a id="purpose-geometry"></a>
## Размер, положение и отображение

Размер, положение и режим отображения меняются независимо и могут порождать события окна.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `displayID`, `window` | Монитор или окно, свойства которого запрашиваются. |
| `rect`, `point` | GetDisplayForPoint/Rect читает входную точку/прямоугольник; GetDisplayBounds/UsableBounds записывает границы монитора через rect. |
| `count` | Выходное число мониторов или режимов в возвращённом массиве. |
| `w`, `h`, `x`, `y` | Выходные позиция и размер окна. GetWindowSize использует координаты окна, GetWindowSizeInPixels — пиксели изображения. Minimum/MaximumSize возвращает ограничения размера. |
| `top`, `left`, `bottom`, `right` | Выходные размеры рамки окна по четырём сторонам. |
| `min_aspect`, `max_aspect` | Выходные минимальное/максимальное отношение ширины к высоте. |

- [`ui\window\SDL_EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45641) — Получить активный дисплей EGL.
- [`ui\window\SDL_GetCurrentDisplayMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46896) — Получить сведения о текущем режиме дисплея.
- [`ui\window\SDL_GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46908) — Получить ориентацию дисплея.
- [`ui\window\SDL_GetDesktopDisplayMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47052) — Получить сведения о режиме дисплея рабочего стола.
- [`ui\window\SDL_GetDisplayBounds`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47076) — Получить область рабочего стола, соответствующую дисплею.
- [`ui\window\SDL_GetDisplayContentScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47089) — Получить масштаб содержимого дисплея.
- [`ui\window\SDL_GetDisplayForPoint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47101) — Получить дисплей, содержащий заданную точку.
- [`ui\window\SDL_GetDisplayForRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47113) — Получить дисплей, содержащий основную часть заданного прямоугольника.
- [`ui\window\SDL_GetDisplayForWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47125) — Получить дисплей, на котором находится окно.
- [`ui\window\SDL_GetDisplayName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47137) — Получить имя дисплея в UTF-8.
- [`ui\window\SDL_GetDisplayProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47149) — Получить свойства дисплея.
- [`ui\window\SDL_GetDisplayUsableBounds`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47161) — Получить доступную область рабочего стола на дисплее в экранных координатах.
- [`ui\window\SDL_GetDisplays`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47174) — Получить список подключённых дисплеев.
- [`ui\window\SDL_GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47274) — Получить доступные полноэкранные режимы дисплея.
- [`ui\window\SDL_GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48757) — Получить ориентацию дисплея без поворота.
- [`ui\window\SDL_GetPrimaryDisplay`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49045)
- [`ui\window\SDL_GetWindowAspectRatio`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50378) — Получить соотношение сторон клиентской области окна.
- [`ui\window\SDL_GetWindowBordersSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50392) — Получить размеры рамки и оформления вокруг клиентской области окна.
- [`ui\window\SDL_GetWindowDisplayScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50408) — Получить масштаб содержимого относительно пиксельных размеров окна.
- [`ui\window\SDL_GetWindowFullscreenMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50456) — Получить режим дисплея для видимого полноэкранного окна.
- [`ui\window\SDL_GetWindowMaximumSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50505) — Получить максимальные размеры клиентской области окна.
- [`ui\window\SDL_GetWindowMinimumSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50519) — Получить минимальные размеры клиентской области окна.
- [`ui\window\SDL_GetWindowPixelDensity`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50581) — Получить плотность пикселей окна.
- [`ui\window\SDL_GetWindowPixelFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50593) — Получить формат пикселей окна.
- [`ui\window\SDL_GetWindowPosition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50605) — Получить положение окна.
- [`ui\window\SDL_GetWindowSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50680) — Получить размеры клиентской области окна.
- [`ui\window\SDL_GetWindowSizeInPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50694) — Получить размеры клиентской области окна в пикселях.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно, для которого задаются положение и размеры. |
| `max_w`, `max_h`, `min_w`, `min_h`, `x`, `y`, `w`, `h` | Входные положение, размер и пределы размера в координатах окна. X/y также принимают SDL_WINDOWPOS_CENTERED и SDL_WINDOWPOS_UNDEFINED. |
| `min_aspect`, `max_aspect` | Границы отношения ширины к высоте; 0 снимает соответствующее ограничение. |
| `bordered`, `fullscreen`, `mode`, `resizable` | Флаги рамки, изменения размеров и fullscreen. Mode выбирает fullscreen-режим монитора, NULL — режим рабочего стола. |

- [`ui\window\SDL_SetWindowAspectRatio`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55406) — Запросить изменение соотношения сторон клиентской области окна.
- [`ui\window\SDL_SetWindowBordered`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55420) — Установить состояние рамки окна.
- [`ui\window\SDL_SetWindowFullscreen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55459) — Запросить изменение полноэкранного состояния окна.
- [`ui\window\SDL_SetWindowFullscreenMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55472) — Установить режим дисплея для видимого полноэкранного окна.
- [`ui\window\SDL_SetWindowMaximumSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55525) — Установить максимальные размеры клиентской области окна.
- [`ui\window\SDL_SetWindowMinimumSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55539) — Установить минимальные размеры клиентской области окна.
- [`ui\window\SDL_SetWindowPosition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55618) — Запросить изменение положения окна.
- [`ui\window\SDL_SetWindowResizable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55671) — Разрешить или запретить пользователю изменять размеры окна.
- [`ui\window\SDL_SetWindowSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55697) — Запросить изменение размеров клиентской области окна.

<a id="purpose-properties"></a>
## Параметры, заголовок и оформление

Свойства меняют подпись, ограничения и оформление существующего окна.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно для запроса флагов, заголовка, прозрачности, progress или surface. GetSystemTheme вызывается без аргументов. |
| `vsync` | Выходной интервал вертикальной синхронизации surface. |

- [`ui\window\SDL_EGL_GetWindowSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45664) — Получить поверхность EGL, связанную с окном.
- [`ui\window\SDL_GetSystemTheme`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49981) — Получить текущую системную тему.
- [`ui\window\SDL_GetWindowFlags`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50420) — Получить флаги окна.
- [`ui\window\SDL_GetWindowOpacity`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50557) — Получить непрозрачность окна.
- [`ui\window\SDL_GetWindowProgressState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50619) — Получить состояние индикатора выполнения на значке окна в панели задач.
- [`ui\window\SDL_GetWindowProgressValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50631) — Получить значение индикатора выполнения на значке окна в панели задач.
- [`ui\window\SDL_GetWindowProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50643) — Получить свойства окна.
- [`ui\window\SDL_GetWindowSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50708) — Получить поверхность SDL, связанную с окном.
- [`ui\window\SDL_GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50720) — Получить настройку VSync поверхности окна.
- [`ui\window\SDL_GetWindowTitle`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50733) — Получить заголовок окна.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `icon`, `shape`, `title` | Окно и новые заголовок, изображение значка или форма. Shape = NULL снимает заданную форму окна. |
| `opacity` | Непрозрачность от 0 — полностью прозрачного до 1 — непрозрачного окна. |
| `state`, `value` | SDL_ProgressState выбирает состояние системного индикатора задачи; value задаёт прогресс от 0 до 1. |
| `vsync` | Интервал вертикальной синхронизации surface: 0 отключает ожидание, 1 обновляет каждый цикл. |

- [`ui\window\SDL_SetWindowIcon`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55499) — Установить значок окна.
- [`ui\window\SDL_SetWindowOpacity`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55592) — Установить непрозрачность окна.
- [`ui\window\SDL_SetWindowProgressState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55632) — Установить состояние индикатора выполнения на значке окна в панели задач.
- [`ui\window\SDL_SetWindowProgressValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55645) — Установить значение индикатора выполнения на значке окна в панели задач.
- [`ui\window\SDL_SetWindowShape`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55684) — Установить форму прозрачного окна.
- [`ui\window\SDL_SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55711) — Переключить VSync поверхности окна.
- [`ui\window\SDL_SetWindowTitle`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55724) — Установить заголовок окна.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно с программным surface для обновления или проверки его наличия. |
| `rects`, `numrects` | Входной массив из numrects изменённых прямоугольников surface. |

- [`ui\window\SDL_UpdateWindowSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56576) — Скопировать поверхность окна на экран.
- [`ui\window\SDL_UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56588) — Скопировать выбранные области поверхности окна на экран.
- [`ui\window\SDL_WindowHasSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56942)

<a id="purpose-events"></a>
## События и платформенное окружение

События связывают окно с вводом и изменениями состояния платформы.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `platformAttribCallback`, `surfaceAttribCallback`, `contextAttribCallback`, `userdata` | Обработчики предоставляют дополнительные атрибуты EGL display/surface/context и получают userdata. |
| `attr`, `value`, `interval` | GL attr выбирает задаваемый атрибут, value — его значение. Interval задаёт интервал обмена OpenGL buffers: 0 без ожидания, 1 каждый цикл обновления. |
| `window`, `on_top`, `fill` | Window — изменяемое окно; on_top удерживает его сверху, fill разрешает заполнять документ в браузере. |
| `callback`, `callback_data` | Hit-test обработчик получает позицию в окне и callback_data и определяет действие в этой области. |
| `rect` | Входной прямоугольник ограничения мыши внутри окна; NULL снимает ограничение. |

EnableScreenSaver/DisableScreenSaver/ScreenSaverEnabled не принимают аргументов и управляют системной заставкой.

- [`ui\window\SDL_DisableScreenSaver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45487) — Запретить гашение экрана заставкой.
- [`ui\window\SDL_EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45676) — Установить callbacks, задающие массивы `EGLAttrib` для инициализации EGL.
- [`ui\window\SDL_EnableScreenSaver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45691) — Разрешить гашение экрана заставкой.
- [`ui\window\SDL_GL_SetAttribute`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46083) — Установить атрибут окна OpenGL до создания окна.
- [`ui\window\SDL_GL_SetSwapInterval`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46096) — Установить интервал обмена буферов текущего контекста OpenGL.
- [`ui\window\SDL_ScreenSaverEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53887) — Проверить, включена ли экранная заставка.
- [`ui\window\SDL_SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55393)
- [`ui\window\SDL_SetWindowFillDocument`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55433) — Растянуть окно на всю область текущего документа в Emscripten.
- [`ui\window\SDL_SetWindowHitTest`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55485) — Установить callback, определяющий специальные свойства области окна.
- [`ui\window\SDL_SetWindowMouseRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55579) — Ограничить курсор заданной областью окна.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `proc` | Имя функции OpenGL/EGL, адрес которой запрашивается. |
| `attr`, `value`, `interval` | GetAttribute записывает значение выбранного attr через value; GetSwapInterval записывает интервал обмена через interval. |
| `index`, `id`, `window` | Index выбирает видеодрайвер; id — SDL_WindowID для поиска окна. Window выбирает окно для остальных запросов. |
| `size`, `rect`, `count` | ICCProfile записывает длину возвращённого профиля в байтах через size. SafeArea заполняет rect, GetWindows — число окон через count. |

- [`ui\window\SDL_EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45630) — Получить активную конфигурацию EGL.
- [`ui\window\SDL_EGL_GetProcAddress`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45652) — Получить функцию библиотеки EGL по имени.
- [`ui\window\SDL_GL_GetAttribute`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45999) — Получить фактическое значение атрибута текущего контекста.
- [`ui\window\SDL_GL_GetCurrentContext`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46012) — Получить активный контекст OpenGL.
- [`ui\window\SDL_GL_GetCurrentWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46023) — Получить активное окно OpenGL.
- [`ui\window\SDL_GL_GetProcAddress`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46034) — Получить функцию OpenGL по имени.
- [`ui\window\SDL_GL_GetSwapInterval`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46046) — Получить интервал обмена буферов текущего контекста OpenGL.
- [`ui\window\SDL_GetCurrentVideoDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46957) — Получить имя инициализированного видеодрайвера.
- [`ui\window\SDL_GetNumVideoDrivers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41731) — Получить число видеодрайверов, включённых в сборку SDL.
- [`ui\window\SDL_GetVideoDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50366) — Получить имя встроенного видеодрайвера.
- [`ui\window\SDL_GetWindowFromID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50444) — Найти окно по сохранённому ID.
- [`ui\window\SDL_GetWindowICCProfile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50468) — Получить исходные данные профиля ICC для экрана, на котором находится окно.
- [`ui\window\SDL_GetWindowID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50481) — Получить числовой ID окна.
- [`ui\window\SDL_GetWindowMouseRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50545) — Получить прямоугольник ограничения мыши в окне.
- [`ui\window\SDL_GetWindowSafeArea`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50667) — Получить безопасную область окна.
- [`ui\window\SDL_GetWindows`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50745) — Получить список действительных окон.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `context` | Window — окно для обмена buffers, синхронизации или уведомления. MakeCurrent связывает окно с переданным OpenGL context. |
| `operation` | SDL_FlashOperation выбирает, как привлекать внимание к окну. |
| `extension`, `path` | Extension — проверяемое имя расширения OpenGL; path — библиотека для загрузки, NULL выбирает системную. |

- [`ui\window\SDL_FlashWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45852) — Запросить привлечение внимания пользователя к окну.
- [`ui\window\SDL_GL_ExtensionSupported`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45987) — Проверить поддержку расширения OpenGL текущим контекстом.
- [`ui\window\SDL_GL_LoadLibrary`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46058) — Динамически загрузить библиотеку OpenGL.
- [`ui\window\SDL_GL_MakeCurrent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46070) — Подготовить контекст OpenGL для отрисовки в окне.
- [`ui\window\SDL_GL_SwapWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46108) — Обновить окно после отрисовки OpenGL.
- [`ui\window\SDL_SyncWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56233) — Дождаться завершения ожидающих изменений состояния окна.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Без аргументов. Возвращает атрибуты создаваемого OpenGL context к значениям по умолчанию.

- [`ui\window\SDL_GL_ResetAttributes`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41644) — Вернуть всем ранее установленным атрибутам контекста OpenGL значения по умолчанию.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Без аргументов. Освобождает библиотеку OpenGL, загруженную SDL_GL_LoadLibrary.

- [`ui\window\SDL_GL_UnloadLibrary`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41649) — Выгрузить библиотеку OpenGL, загруженную через `SDL_GL_LoadLibrary()`.

[Все группы операторов](../operators.ru.md)
