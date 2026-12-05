# Окна

Окна — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui\window`.

Окно создают с размерами и свойствами, затем обслуживают его события и меняют состояние по запросам пользователя. Положение, видимость и режим отображения задаются отдельно; уничтожение окна завершает время жизни его ресурса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L17483) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`ui\window\CreatePopupWindow`](../../docs/core_catalog/bindings/ui.lm2#L19592) — Создать дочернее всплывающее окно у указанного родителя.
- [`ui\window\CreateWindow`](../../docs/core_catalog/bindings/ui.lm2#L19593) — Создать окно с заданными размерами и флагами.
- [`ui\window\CreateWindowWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L19594) — Создать окно с заданными свойствами.
- [`ui\window\GL_CreateContext`](../../docs/core_catalog/bindings/ui.lm2#L19605) — Создать контекст OpenGL для окна и сделать его текущим.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `context` | Окно, его surface либо OpenGL context, освобождаемые соответствующей Destroy-функцией. |
| `displayID`, `w`, `h`, `refresh_rate`, `include_high_density_modes`, `closest` | Запрос ближайшего fullscreen-режима: монитор, размеры и частота в герцах. Флаг включает режимы высокой плотности; closest — выходное описание найденного режима. |

- [`ui\window\DestroyWindow`](../../docs/core_catalog/bindings/ui.lm2#L19595)
- [`ui\window\DestroyWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L19596) — Уничтожить поверхность, связанную с окном.
- [`ui\window\GL_DestroyContext`](../../docs/core_catalog/bindings/ui.lm2#L19606) — Удалить контекст OpenGL.
- [`ui\window\GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L19620) — Найти режим дисплея, наиболее близкий к запрошенному.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Window выбирает окно для запроса захвата клавиатуры/мыши или родителя. GetGrabbedWindow вызывается без аргументов и возвращает окно с захватом.

- [`ui\window\GetGrabbedWindow`](../../docs/core_catalog/bindings/ui.lm2#L19635) — Получить окно с активным захватом ввода.
- [`ui\window\GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L19649) — Получить режим захвата клавиатуры окном.
- [`ui\window\GetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L19652) — Получить режим захвата мыши окном.
- [`ui\window\GetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L19655) — Получить родительское окно.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно для показа, скрытия, сворачивания, разворачивания или поднятия. |
| `x`, `y` | Входное положение системного меню в координатах клиентской области окна. |

- [`ui\window\HideWindow`](../../docs/core_catalog/bindings/ui.lm2#L19669)
- [`ui\window\MaximizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L19670) — Запросить развёртывание окна до максимально доступного размера.
- [`ui\window\MinimizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L19671) — Запросить сворачивание окна в значок.
- [`ui\window\RaiseWindow`](../../docs/core_catalog/bindings/ui.lm2#L19672)
- [`ui\window\RestoreWindow`](../../docs/core_catalog/bindings/ui.lm2#L19673) — Восстановить размеры и положение свёрнутого или развёрнутого окна.
- [`ui\window\ShowWindow`](../../docs/core_catalog/bindings/ui.lm2#L19700)
- [`ui\window\ShowWindowSystemMenu`](../../docs/core_catalog/bindings/ui.lm2#L19701) — Показать системное меню окна.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Изменяемое окно. |
| `focusable`, `grabbed`, `modal` | Включение возможности фокуса, захвата ввода или модальности окна. |
| `parent` | Новое родительское окно. |

- [`ui\window\SetWindowFocusable`](../../docs/core_catalog/bindings/ui.lm2#L19679) — Разрешить или запретить окну получать фокус ввода.
- [`ui\window\SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L19684) — Установить режим захвата клавиатуры окном.
- [`ui\window\SetWindowModal`](../../docs/core_catalog/bindings/ui.lm2#L19687) — Переключить модальный режим окна.
- [`ui\window\SetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L19688) — Установить режим захвата мыши окном.
- [`ui\window\SetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L19691) — Назначить окно дочерним для указанного родительского окна.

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

- [`ui\window\EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/ui.lm2#L19599) — Получить активный дисплей EGL.
- [`ui\window\GetCurrentDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L19621) — Получить сведения о текущем режиме дисплея.
- [`ui\window\GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L19622) — Получить ориентацию дисплея.
- [`ui\window\GetDesktopDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L19624) — Получить сведения о режиме дисплея рабочего стола.
- [`ui\window\GetDisplayBounds`](../../docs/core_catalog/bindings/ui.lm2#L19625) — Получить область рабочего стола, соответствующую дисплею.
- [`ui\window\GetDisplayContentScale`](../../docs/core_catalog/bindings/ui.lm2#L19626) — Получить масштаб содержимого дисплея.
- [`ui\window\GetDisplayForPoint`](../../docs/core_catalog/bindings/ui.lm2#L19627) — Получить дисплей, содержащий заданную точку.
- [`ui\window\GetDisplayForRect`](../../docs/core_catalog/bindings/ui.lm2#L19628) — Получить дисплей, содержащий основную часть заданного прямоугольника.
- [`ui\window\GetDisplayForWindow`](../../docs/core_catalog/bindings/ui.lm2#L19629) — Получить дисплей, на котором находится окно.
- [`ui\window\GetDisplayName`](../../docs/core_catalog/bindings/ui.lm2#L19630) — Получить имя дисплея в UTF-8.
- [`ui\window\GetDisplayProperties`](../../docs/core_catalog/bindings/ui.lm2#L19631) — Получить свойства дисплея.
- [`ui\window\GetDisplayUsableBounds`](../../docs/core_catalog/bindings/ui.lm2#L19632) — Получить доступную область рабочего стола на дисплее в экранных координатах.
- [`ui\window\GetDisplays`](../../docs/core_catalog/bindings/ui.lm2#L19633) — Получить список подключённых дисплеев.
- [`ui\window\GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/ui.lm2#L19634) — Получить доступные полноэкранные режимы дисплея.
- [`ui\window\GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L19636) — Получить ориентацию дисплея без поворота.
- [`ui\window\GetPrimaryDisplay`](../../docs/core_catalog/bindings/ui.lm2#L19638)
- [`ui\window\GetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L19641) — Получить соотношение сторон клиентской области окна.
- [`ui\window\GetWindowBordersSize`](../../docs/core_catalog/bindings/ui.lm2#L19642) — Получить размеры рамки и оформления вокруг клиентской области окна.
- [`ui\window\GetWindowDisplayScale`](../../docs/core_catalog/bindings/ui.lm2#L19643) — Получить масштаб содержимого относительно пиксельных размеров окна.
- [`ui\window\GetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L19646) — Получить режим дисплея для видимого полноэкранного окна.
- [`ui\window\GetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L19650) — Получить максимальные размеры клиентской области окна.
- [`ui\window\GetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L19651) — Получить минимальные размеры клиентской области окна.
- [`ui\window\GetWindowPixelDensity`](../../docs/core_catalog/bindings/ui.lm2#L19656) — Получить плотность пикселей окна.
- [`ui\window\GetWindowPixelFormat`](../../docs/core_catalog/bindings/ui.lm2#L19657) — Получить формат пикселей окна.
- [`ui\window\GetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L19658) — Получить положение окна.
- [`ui\window\GetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L19663) — Получить размеры клиентской области окна.
- [`ui\window\GetWindowSizeInPixels`](../../docs/core_catalog/bindings/ui.lm2#L19664) — Получить размеры клиентской области окна в пикселях.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно, для которого задаются положение и размеры. |
| `max_w`, `max_h`, `min_w`, `min_h`, `x`, `y`, `w`, `h` | Входные положение, размер и пределы размера в координатах окна. X/y также принимают SDL_WINDOWPOS_CENTERED и SDL_WINDOWPOS_UNDEFINED. |
| `min_aspect`, `max_aspect` | Границы отношения ширины к высоте; 0 снимает соответствующее ограничение. |
| `bordered`, `fullscreen`, `mode`, `resizable` | Флаги рамки, изменения размеров и fullscreen. Mode выбирает fullscreen-режим монитора, NULL — режим рабочего стола. |

- [`ui\window\SetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L19676) — Запросить изменение соотношения сторон клиентской области окна.
- [`ui\window\SetWindowBordered`](../../docs/core_catalog/bindings/ui.lm2#L19677) — Установить состояние рамки окна.
- [`ui\window\SetWindowFullscreen`](../../docs/core_catalog/bindings/ui.lm2#L19680) — Запросить изменение полноэкранного состояния окна.
- [`ui\window\SetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L19681) — Установить режим дисплея для видимого полноэкранного окна.
- [`ui\window\SetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L19685) — Установить максимальные размеры клиентской области окна.
- [`ui\window\SetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L19686) — Установить минимальные размеры клиентской области окна.
- [`ui\window\SetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L19692) — Запросить изменение положения окна.
- [`ui\window\SetWindowResizable`](../../docs/core_catalog/bindings/ui.lm2#L19695) — Разрешить или запретить пользователю изменять размеры окна.
- [`ui\window\SetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L19697) — Запросить изменение размеров клиентской области окна.

<a id="purpose-properties"></a>
## Параметры, заголовок и оформление

Свойства меняют подпись, ограничения и оформление существующего окна.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно для запроса флагов, заголовка, прозрачности, progress или surface. GetSystemTheme вызывается без аргументов. |
| `vsync` | Выходной интервал вертикальной синхронизации surface. |

- [`ui\window\EGL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L19601) — Получить поверхность EGL, связанную с окном.
- [`ui\window\GetSystemTheme`](../../docs/core_catalog/bindings/ui.lm2#L19639) — Получить текущую системную тему.
- [`ui\window\GetWindowFlags`](../../docs/core_catalog/bindings/ui.lm2#L19644) — Получить флаги окна.
- [`ui\window\GetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L19654) — Получить непрозрачность окна.
- [`ui\window\GetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L19659) — Получить состояние индикатора выполнения на значке окна в панели задач.
- [`ui\window\GetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L19660) — Получить значение индикатора выполнения на значке окна в панели задач.
- [`ui\window\GetWindowProperties`](../../docs/core_catalog/bindings/ui.lm2#L19661) — Получить свойства окна.
- [`ui\window\GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L19665) — Получить поверхность SDL, связанную с окном.
- [`ui\window\GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L19666) — Получить настройку VSync поверхности окна.
- [`ui\window\GetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L19667) — Получить заголовок окна.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `icon`, `shape`, `title` | Окно и новые заголовок, изображение значка или форма. Shape = NULL снимает заданную форму окна. |
| `opacity` | Непрозрачность от 0 — полностью прозрачного до 1 — непрозрачного окна. |
| `state`, `value` | SDL_ProgressState выбирает состояние системного индикатора задачи; value задаёт прогресс от 0 до 1. |
| `vsync` | Интервал вертикальной синхронизации surface: 0 отключает ожидание, 1 обновляет каждый цикл. |

- [`ui\window\SetWindowIcon`](../../docs/core_catalog/bindings/ui.lm2#L19683) — Установить значок окна.
- [`ui\window\SetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L19690) — Установить непрозрачность окна.
- [`ui\window\SetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L19693) — Установить состояние индикатора выполнения на значке окна в панели задач.
- [`ui\window\SetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L19694) — Установить значение индикатора выполнения на значке окна в панели задач.
- [`ui\window\SetWindowShape`](../../docs/core_catalog/bindings/ui.lm2#L19696) — Установить форму прозрачного окна.
- [`ui\window\SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L19698) — Переключить VSync поверхности окна.
- [`ui\window\SetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L19699) — Установить заголовок окна.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно с программным surface для обновления или проверки его наличия. |
| `rects`, `numrects` | Входной массив из numrects изменённых прямоугольников surface. |

- [`ui\window\UpdateWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L19703) — Скопировать поверхность окна на экран.
- [`ui\window\UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/ui.lm2#L19704) — Скопировать выбранные области поверхности окна на экран.
- [`ui\window\WindowHasSurface`](../../docs/core_catalog/bindings/ui.lm2#L19705)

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

- [`ui\window\DisableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L19597) — Запретить гашение экрана заставкой.
- [`ui\window\EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/ui.lm2#L19602) — Установить callbacks, задающие массивы `EGLAttrib` для инициализации EGL.
- [`ui\window\EnableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L19603) — Разрешить гашение экрана заставкой.
- [`ui\window\GL_SetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L19616) — Установить атрибут окна OpenGL до создания окна.
- [`ui\window\GL_SetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L19617) — Установить интервал обмена буферов текущего контекста OpenGL.
- [`ui\window\ScreenSaverEnabled`](../../docs/core_catalog/bindings/ui.lm2#L19674) — Проверить, включена ли экранная заставка.
- [`ui\window\SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/ui.lm2#L19675)
- [`ui\window\SetWindowFillDocument`](../../docs/core_catalog/bindings/ui.lm2#L19678) — Растянуть окно на всю область текущего документа в Emscripten.
- [`ui\window\SetWindowHitTest`](../../docs/core_catalog/bindings/ui.lm2#L19682) — Установить callback, определяющий специальные свойства области окна.
- [`ui\window\SetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L19689) — Ограничить курсор заданной областью окна.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `proc` | Имя функции OpenGL/EGL, адрес которой запрашивается. |
| `attr`, `value`, `interval` | GetAttribute записывает значение выбранного attr через value; GetSwapInterval записывает интервал обмена через interval. |
| `index`, `id`, `window` | Index выбирает видеодрайвер; id — SDL_WindowID для поиска окна. Window выбирает окно для остальных запросов. |
| `size`, `rect`, `count` | ICCProfile записывает длину возвращённого профиля в байтах через size. SafeArea заполняет rect, GetWindows — число окон через count. |

- [`ui\window\EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/ui.lm2#L19598) — Получить активную конфигурацию EGL.
- [`ui\window\EGL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L19600) — Получить функцию библиотеки EGL по имени.
- [`ui\window\GL_GetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L19608) — Получить фактическое значение атрибута текущего контекста.
- [`ui\window\GL_GetCurrentContext`](../../docs/core_catalog/bindings/ui.lm2#L19609) — Получить активный контекст OpenGL.
- [`ui\window\GL_GetCurrentWindow`](../../docs/core_catalog/bindings/ui.lm2#L19610) — Получить активное окно OpenGL.
- [`ui\window\GL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L19611) — Получить функцию OpenGL по имени.
- [`ui\window\GL_GetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L19612) — Получить интервал обмена буферов текущего контекста OpenGL.
- [`ui\window\GetCurrentVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L19623) — Получить имя инициализированного видеодрайвера.
- [`ui\window\GetNumVideoDrivers`](../../docs/core_catalog/bindings/ui.lm2#L19637) — Получить число видеодрайверов, включённых в сборку SDL.
- [`ui\window\GetVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L19640) — Получить имя встроенного видеодрайвера.
- [`ui\window\GetWindowFromID`](../../docs/core_catalog/bindings/ui.lm2#L19645) — Найти окно по сохранённому ID.
- [`ui\window\GetWindowICCProfile`](../../docs/core_catalog/bindings/ui.lm2#L19647) — Получить исходные данные профиля ICC для экрана, на котором находится окно.
- [`ui\window\GetWindowID`](../../docs/core_catalog/bindings/ui.lm2#L19648) — Получить числовой ID окна.
- [`ui\window\GetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L19653) — Получить прямоугольник ограничения мыши в окне.
- [`ui\window\GetWindowSafeArea`](../../docs/core_catalog/bindings/ui.lm2#L19662) — Получить безопасную область окна.
- [`ui\window\GetWindows`](../../docs/core_catalog/bindings/ui.lm2#L19668) — Получить список действительных окон.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `context` | Window — окно для обмена buffers, синхронизации или уведомления. MakeCurrent связывает окно с переданным OpenGL context. |
| `operation` | SDL_FlashOperation выбирает, как привлекать внимание к окну. |
| `extension`, `path` | Extension — проверяемое имя расширения OpenGL; path — библиотека для загрузки, NULL выбирает системную. |

- [`ui\window\FlashWindow`](../../docs/core_catalog/bindings/ui.lm2#L19604) — Запросить привлечение внимания пользователя к окну.
- [`ui\window\GL_ExtensionSupported`](../../docs/core_catalog/bindings/ui.lm2#L19607) — Проверить поддержку расширения OpenGL текущим контекстом.
- [`ui\window\GL_LoadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L19613) — Динамически загрузить библиотеку OpenGL.
- [`ui\window\GL_MakeCurrent`](../../docs/core_catalog/bindings/ui.lm2#L19614) — Подготовить контекст OpenGL для отрисовки в окне.
- [`ui\window\GL_SwapWindow`](../../docs/core_catalog/bindings/ui.lm2#L19618) — Обновить окно после отрисовки OpenGL.
- [`ui\window\SyncWindow`](../../docs/core_catalog/bindings/ui.lm2#L19702) — Дождаться завершения ожидающих изменений состояния окна.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Без аргументов. Возвращает атрибуты создаваемого OpenGL context к значениям по умолчанию.

- [`ui\window\GL_ResetAttributes`](../../docs/core_catalog/bindings/ui.lm2#L19615) — Вернуть всем ранее установленным атрибутам контекста OpenGL значения по умолчанию.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Без аргументов. Освобождает библиотеку OpenGL, загруженную SDL_GL_LoadLibrary.

- [`ui\window\GL_UnloadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L19619) — Выгрузить библиотеку OpenGL, загруженную через `SDL_GL_LoadLibrary()`.

[Все группы операторов](../operators.ru.md)
