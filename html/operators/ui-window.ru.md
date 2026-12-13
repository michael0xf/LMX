# Окна

Окна — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui\window`.

Окно создают с размерами и свойствами, затем обслуживают его события и меняют состояние по запросам пользователя. Положение, видимость и режим отображения задаются отдельно; уничтожение окна завершает время жизни его ресурса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L14076) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`ui\window\CreatePopupWindow`](../../docs/core_catalog/bindings/ui.lm2#L14827)

  Создать дочернее всплывающее окно указанного родительского окна.

  **Результат:** Созданное окно или NULL при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreatePopupWindow`](../../docs/core_catalog/bindings/ui.lm2#L14827):**

  ```lm2
  ui\window\sdl\CreatePopupWindow(input_parent input_offset_x input_offset_y input_w input_h input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Размер окна задается по запросу и может отличаться от ожидаемого в зависимости от макета рабочего стола и политик оконного менеджера. Ваше приложение должно быть готово к работе с окном любого размера.

  parameter flags **должен** содержать хотя бы одно из следующих значений:

  - `SDL_WINDOW_TOOLTIP`: всплывающее окно представляет собой всплывающую подсказку и не передает никаких событий ввода.
  - `SDL_WINDOW_POPUP_MENU`: Всплывающее окно представляет собой всплывающее меню. Самое верхнее всплывающее меню неявно получит фокус клавиатуры.

  Следующие flag не имеют отношения к созданию всплывающего окна и будут
  проигнорировано:

  - `SDL_WINDOW_MINIMIZED`
  - `SDL_WINDOW_MAXIMIZED`
  - `SDL_WINDOW_FULLSCREEN`
  - `SDL_WINDOW_BORDERLESS`

  Следующие flag несовместимы с созданием всплывающего окна и приведут к сбою:

  - `SDL_WINDOW_UTILITY`
  - `SDL_WINDOW_MODAL`

  Родительский parameter **должен** быть ненулевым и являться допустимым окном. Родителем всплывающего окна может быть обычное окно верхнего уровня или другое всплывающее окно.

  Всплывающие окна нельзя сворачивать, разворачивать, делать полноэкранными, поднимать, мигать, делать модальным окном, быть родительским окном верхнего уровня или захватывать мышь и/или клавиатуру. Попытки сделать это потерпят неудачу.

  Всплывающие окна неявно не имеют рамки/оформлений и не отображаются на панели задач/док-станции или в списках окон, таких как меню Alt-Tab.

  По умолчанию позиции всплывающих окон будут автоматически ограничены, чтобы все окно оставалось в границах отображения. Это можно переопределить с помощью свойства `SDL_PROP_WINDOW_CREATE_CONSTRAIN_POPUP_BOOLEAN`.

  По умолчанию всплывающие меню автоматически захватывают фокус клавиатуры от родительского элемента при отображении. Это поведение можно переопределить, установив flag `SDL_WINDOW_NOT_FOCUSABLE`, установив для свойства `SDL_PROP_WINDOW_CREATE_FOCUSABLE_BOOLEAN` значение false или переключив его после создания с помощью function `SDL_SetWindowFocusable()`.

  Если родительское окно скрыто или уничтожено, любые дочерние всплывающие окна также будут рекурсивно скрыты или уничтожены. Дочерние всплывающие окна, не скрытые явно, будут восстановлены при отображении родительского.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateWindow
  са: SDL_CreateWindowWithProperties
  са: SDL_DestroyWindow
  са: SDL_GetWindowParent

  </details>

  **Реализация C:** [SDL_video.c:2631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2631)

  Источник: [SDL_video.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1186) · [Адаптер LMX: ui.lm2:14809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14809) · [SDL_video.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1260) · [Адаптер LMX: ui.lm2:14809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14809)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4a398f50981b274).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreatePopupWindow](https://wiki.libsdl.org/SDL3/SDL_CreatePopupWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\CreateWindow`](../../docs/core_catalog/bindings/ui.lm2#L14604)

  Создать окно с указанными размерами и flag.

  **Результат:** Созданное окно или NULL при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateWindow`](../../docs/core_catalog/bindings/ui.lm2#L14604):**

  ```lm2
  ui\window\sdl\CreateWindow(input_title input_w input_h input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запрошенный размер окна может отличаться от фактического из-за расположения рабочего стола и правил оконного менеджера. Приложение должно быть готово работать с окном любого размера.

  В `flags` можно объединять следующие flag побитовой операцией ИЛИ:

  - `SDL_WINDOW_FULLSCREEN`: полноэкранное окно с разрешением рабочего стола.
  - `SDL_WINDOW_OPENGL`: окно, которое можно использовать с context OpenGL.
  - `SDL_WINDOW_HIDDEN`: окно не видно.
  - `SDL_WINDOW_BORDERLESS`: окно без оформления.
  - `SDL_WINDOW_RESIZABLE`: размер окна можно менять.
  - `SDL_WINDOW_MINIMIZED`: окно свёрнуто.
  - `SDL_WINDOW_MAXIMIZED`: окно развёрнуто.
  - `SDL_WINDOW_MOUSE_GRABBED`: окно захватило фокус мыши.
  - `SDL_WINDOW_INPUT_FOCUS`: окно имеет фокус ввода.
  - `SDL_WINDOW_MOUSE_FOCUS`: окно имеет фокус мыши.
  - `SDL_WINDOW_EXTERNAL`: окно создано вне SDL.
  - `SDL_WINDOW_MODAL`: модальное окно.
  - `SDL_WINDOW_HIGH_PIXEL_DENSITY`: окно по возможности использует buffer с высокой плотностью пикселей.
  - `SDL_WINDOW_MOUSE_CAPTURE`: окно захватило мышь (не связано с MOUSE_GRABBED).
  - `SDL_WINDOW_ALWAYS_ON_TOP`: окно должно всегда находиться поверх остальных.
  - `SDL_WINDOW_UTILITY`: служебное окно, которое не показывается на панели задач и в списке окон.
  - `SDL_WINDOW_TOOLTIP`: всплывающая подсказка, не получающая фокус мыши или клавиатуры; требуется родительское окно.
  - `SDL_WINDOW_POPUP_MENU`: всплывающее меню; требуется родительское окно.
  - `SDL_WINDOW_KEYBOARD_GRABBED`: окно захватило ввод с клавиатуры.
  - `SDL_WINDOW_VULKAN`: окно, которое можно использовать с instance Vulkan.
  - `SDL_WINDOW_METAL`: окно, которое можно использовать с instance Metal.
  - `SDL_WINDOW_TRANSPARENT`: окно с прозрачным buffer.
  - `SDL_WINDOW_NOT_FOCUSABLE`: окно не должно получать фокус.

  SDL_Window будет показано, если flag SDL_WINDOW_HIDDEN не установлен. Если при создании окно скрыто, позже его можно показать вызовом SDL_ShowWindow().

  В macOS от Apple **необходимо** установить свойство NSHighResolutionCapable в Info.plist в YES, иначе поверхность рисования OpenGL не будет поддерживать High-DPI.

  На дисплее с высокой плотностью пикселей размер окна в пикселях может отличаться от его размера в оконных координатах. SDL_GetWindowSize() возвращает размер клиентской области в оконных координатах, а SDL_GetWindowSizeInPixels() или SDL_GetRenderOutputSize() — размер области рисования в пикселях. Размер области рисования может меняться после создания окна; при получении события SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED его следует запросить заново.

  Если при создании окна указан flag SDL_WINDOW_OPENGL или SDL_WINDOW_VULKAN, вызывается соответствующая function LoadLibrary (SDL_GL_LoadLibrary или SDL_Vulkan_LoadLibrary). Соответствующая function UnloadLibrary вызывается из SDL_DestroyWindow().

  Если указан SDL_WINDOW_VULKAN, а работающий драйвер Vulkan отсутствует, SDL_CreateWindow() завершится ошибкой, поскольку SDL_Vulkan_LoadLibrary() завершится ошибкой.

  Если SDL_WINDOW_METAL указан в операционной системе без поддержки Metal, SDL_CreateWindow() завершится ошибкой.

  Если вы собираетесь использовать окно с SDL_Renderer, создавайте его через SDL_CreateWindowAndRenderer(), чтобы избежать мерцания окна.

  На устройствах, отличных от Apple, SDL требует либо не компоновать приложение с loader Vulkan, либо использовать его в виде динамической библиотеки. Это ограничение может быть снято в будущей версии SDL.

  thread: function следует вызывать только в main thread.

  Функция доступна с версии SDL 3.2.0.

  См. также: SDL_CreateWindowAndRenderer
  См. также: SDL_CreatePopupWindow
  См. также: SDL_CreateWindowWithProperties
  См. также: SDL_DestroyWindow

  </details>

  **Реализация C:** [SDL_video.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2616)

  Источник: [SDL_video.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1097) · [Адаптер LMX: ui.lm2:14591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14591) · [SDL_video.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1184) · [Адаптер LMX: ui.lm2:14591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14591)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_023dfde9080721a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateWindow](https://wiki.libsdl.org/SDL3/SDL_CreateWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\CreateWindowWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L14340)

  Создайте окно с указанными свойствами.

  **Результат:** Созданное окно или NULL при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateWindowWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L14340):**

  ```lm2
  ui\window\sdl\CreateWindowWithProperties(input_props)
  ```

  <a id="worked-capi_de01ce8c18a99101"></a>
  **Пример на LMX · `SDL_CreateWindowWithProperties`**

  Сохраним адрес, возвращённый `CreateWindowWithProperties`, и проверим его перед обращением к данным.

  ```lm2
  @ui\window\sdl\SDL_Window: address := ui\window\sdl\CreateWindowWithProperties(props)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Размер окна задается по запросу и может отличаться от ожидаемого в зависимости от макета рабочего стола и политик оконного менеджера. Ваше приложение должно быть готово к работе с окном любого размера.

  Вот поддерживаемые свойства:

  - `SDL_PROP_WINDOW_CREATE_ALWAYS_ON_TOP_BOOLEAN`: true, если окно всегда должно быть сверху.
  - `SDL_PROP_WINDOW_CREATE_BORDERLESS_BOOLEAN`: true, если окно не имеет оформления.
  - `SDL_PROP_WINDOW_CREATE_CONSTRAIN_POPUP_BOOLEAN`: true, если type окон "tooltip" и "menu" должны быть автоматически ограничены так, чтобы полностью находиться в пределах границ отображения (по умолчанию), false, если никаких ограничений на положение не требуется.
  - `SDL_PROP_WINDOW_CREATE_EXTERNAL_GRAPHICS_CONTEXT_BOOLEAN`: true, если окно будет использоваться с графическим context, управляемым извне.
  - `SDL_PROP_WINDOW_CREATE_FOCUSABLE_BOOLEAN`: true, если окно должно принимать ввод с клавиатуры (по умолчанию true)
  - `SDL_PROP_WINDOW_CREATE_FULLSCREEN_BOOLEAN`: true, если окно должно запускаться в полноэкранном режиме при разрешении рабочего стола.
  - `SDL_PROP_WINDOW_CREATE_HEIGHT_NUMBER`: высота окна.
  - `SDL_PROP_WINDOW_CREATE_HIDDEN_BOOLEAN`: true, если окно должно быть скрыто.
  - `SDL_PROP_WINDOW_CREATE_HIGH_PIXEL_DENSITY_BOOLEAN`: true, если окно использует buffer с высокой плотностью пикселей, если это возможно.
  - `SDL_PROP_WINDOW_CREATE_MAXIMIZED_BOOLEAN`: true, если окно должно запускаться развернутым.
  - `SDL_PROP_WINDOW_CREATE_MENU_BOOLEAN`: true, если окно представляет собой всплывающее меню.
  - `SDL_PROP_WINDOW_CREATE_METAL_BOOLEAN`: true, если окно будет использоваться с рендерингом металла.
  - `SDL_PROP_WINDOW_CREATE_MINIMIZED_BOOLEAN`: true, если окно должно начинаться свернутым.
  - `SDL_PROP_WINDOW_CREATE_MODAL_BOOLEAN`: true, если окно является модальным по отношению к своему родительскому элементу.
  - `SDL_PROP_WINDOW_CREATE_MOUSE_GRABBED_BOOLEAN`: true, если окно начинается с захвата фокуса мыши.
  - `SDL_PROP_WINDOW_CREATE_OPENGL_BOOLEAN`: true, если окно будет использоваться с рендерингом OpenGL.
  - `SDL_PROP_WINDOW_CREATE_PARENT_POINTER`: SDL_Window, который будет родительским для этого окна, требуется для окон со свойствами "tooltip", "menu",
   и "modal".
  - `SDL_PROP_WINDOW_CREATE_RESIZABLE_BOOLEAN`: true, если размер окна должен изменяться.
  - `SDL_PROP_WINDOW_CREATE_TITLE_STRING`: заголовок окна в кодировке UTF-8
  .
  - `SDL_PROP_WINDOW_CREATE_TRANSPARENT_BOOLEAN`: true, если окно отображается прозрачным в областях с альфа-каналом 0
  - `SDL_PROP_WINDOW_CREATE_TOOLTIP_BOOLEAN`: , true, если окно представляет собой всплывающую подсказку.
  - `SDL_PROP_WINDOW_CREATE_UTILITY_BOOLEAN`: true, если окно является служебным и не отображается на панели задач и в списке окон.
  - `SDL_PROP_WINDOW_CREATE_VULKAN_BOOLEAN`: true, если окно будет использоваться с рендерингом Vulkan.
  - `SDL_PROP_WINDOW_CREATE_WIDTH_NUMBER`: ширина окна.
  - `SDL_PROP_WINDOW_CREATE_X_NUMBER`: положение окна по оси X (`SDL_WINDOWPOS_CENTERED`) по умолчанию равно `SDL_WINDOWPOS_UNDEFINED`. Это значение относится к родительскому элементу для окон с набором свойств "tooltip" или "menu".
  - `SDL_PROP_WINDOW_CREATE_Y_NUMBER`: положение окна по оси Y (`SDL_WINDOWPOS_CENTERED`) по умолчанию равно `SDL_WINDOWPOS_UNDEFINED`. Это значение относится к родительскому элементу для окон с набором свойств "tooltip" или "menu".

  Это дополнительные поддерживаемые свойства macOS:

  - `SDL_PROP_WINDOW_CREATE_COCOA_WINDOW_POINTER`: `(__unsafe_unretained)` NSWindow, связанного с окном, если вы хотите обернуть существующее окно.
  - `SDL_PROP_WINDOW_CREATE_COCOA_VIEW_POINTER`: `(__unsafe_unretained)` NSView, связанный с окном, по умолчанию имеет значение `[window contentView]`.

  Это дополнительные поддерживаемые свойства в iOS, tvOS,  и visionOS:

  - `SDL_PROP_WINDOW_CREATE_WINDOWSCENE_POINTER`: . `(__unsafe_unretained)` UIWindowScene, связанный с окном, по умолчанию соответствует сцене активного окна.

  Это дополнительные поддерживаемые свойства на Wayland:

  - `SDL_PROP_WINDOW_CREATE_WAYLAND_SURFACE_ROLE_CUSTOM_BOOLEAN` - true, если приложение хочет использовать поверхность Wayland для пользовательской роли и не хочет, чтобы она была прикреплена к окну верхнего уровня XDG. См. [README-wayland](README-wayland) для получения дополнительной информации об использовании пользовательских поверхностей.
  - `SDL_PROP_WINDOW_CREATE_WAYLAND_CREATE_EGL_WINDOW_BOOLEAN` — true, если приложение хочет, чтобы связанный object `wl_egl_window` был создан и прикреплен к окну, даже если у окна не установлено свойство OpenGL или flag `SDL_WINDOW_OPENGL`.
  - `SDL_PROP_WINDOW_CREATE_WAYLAND_WL_SURFACE_POINTER` - wl_surface, связанный с окном, если вы хотите обернуть существующее окно. Дополнительную информацию см. в [README-wayland](README-wayland).

  Это дополнительные поддерживаемые свойства в Windows:

  - `SDL_PROP_WINDOW_CREATE_WIN32_HWND_POINTER`: HWND, связанный с окном, если вы хотите обернуть существующее окно.
  - `SDL_PROP_WINDOW_CREATE_WIN32_PIXEL_FORMAT_HWND_POINTER`: необязательно, еще одно окно для совместного использования format пикселей, полезно для окон OpenGL.

  Это дополнительные поддерживаемые свойства с X11:

  - `SDL_PROP_WINDOW_CREATE_X11_WINDOW_NUMBER`: , связанным с окном X11.
  с окном, если вы хотите обернуть существующее окно.

  Окно отображается неявно, если свойство "hidden" не установлено.

  Это дополнительные свойства, поддерживаемые Emscripten:

  - `SDL_PROP_WINDOW_CREATE_EMSCRIPTEN_CANVAS_ID_STRING`: идентификатор, присвоенный элементу холста. Это должно начинаться со знака '#'.
  - `SDL_PROP_WINDOW_CREATE_EMSCRIPTEN_KEYBOARD_ELEMENT_STRING`: переопределить элемент binding для ввода с клавиатуры для этого холста. Переменная может быть одной из:
  - "#window": object окна JavaScript (по умолчанию).
  - "#document": object документа JavaScript.
  - "#screen": object javascript window.screen.
  - "#canvas": элемент холста WebGL.
  - "#none": вообще ничего не привязывать
  - любая другая string без ведущего знака # применяется к элементу на странице с этим ID. Окна со свойствами "tooltip" и "menu" являются всплывающими окнами и имеют поведение и рекомендации, описанные в SDL_CreatePopupWindow().

  Если это окно создается для использования с SDL_Renderer, вам не следует добавлять графическое свойство API (`SDL_PROP_WINDOW_CREATE_OPENGL_BOOLEAN` и т. д.), поскольку SDL будет обрабатывать это внутри себя при выборе средства визуализации. Однако в этот момент SDL может потребоваться воссоздать ваше окно, что может привести к тому, что окно ненадолго появится, а затем начнет мерцать при воссоздании. Правильный подход к этому — создать окно со свойством `SDL_PROP_WINDOW_CREATE_HIDDEN_BOOLEAN`, установленным в true, затем создать средство рендеринга, а затем показать окно с помощью SDL_ShowWindow().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProperties
  са: SDL_CreateWindow
  са: SDL_DestroyWindow

  </details>

  **Реализация C:** [SDL_video.c:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2390)

  Источник: [SDL_video.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1262) · [Адаптер LMX: ui.lm2:14333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14333) · [SDL_video.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1409) · [Адаптер LMX: ui.lm2:14333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14333)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de01ce8c18a99101).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateWindowWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateWindowWithProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_CreateContext`](../../docs/core_catalog/bindings/ui.lm2#L15341)

  Создайте context OpenGL для окна OpenGL и сделайте его текущим.

  **Результат:** context OpenGL, связанный с `window` или NULL, в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GL_CreateContext`](../../docs/core_catalog/bindings/ui.lm2#L15341):**

  ```lm2
  ui\window\sdl\GL_CreateContext(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  context OpenGL будет создан с текущими состояниями, установленными с помощью SDL_GL_SetAttribute().

  Указанный SDL_Window должен быть создан с flag SDL_WINDOW_OPENGL, иначе создание context завершится неудачно.

  Пользователи Windows, плохо знакомые с OpenGL, должны учитывать, что по историческим причинам function GL, добавленные после версии OpenGL 1.1, недоступны по умолчанию.
  Эти function должны быть загружены во время выполнения либо с помощью библиотеки обработки расширений OpenGL, либо с помощью SDL_GL_GetProcAddress() и связанных с ней function.

  SDL_GLContext непрозрачен для приложения.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_DestroyContext
  са: SDL_GL_MakeCurrent

  </details>

  **Реализация C:** [SDL_video.c:5425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5425)

  Источник: [SDL_video.h:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3266) · [Адаптер LMX: ui.lm2:15333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15333) · [SDL_video.h:3294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3294) · [Адаптер LMX: ui.lm2:15333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15333)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d535af6b551188c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_CreateContext](https://wiki.libsdl.org/SDL3/SDL_GL_CreateContext) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `context` | Окно, его surface либо OpenGL context, освобождаемые соответствующей Destroy-функцией. |
| `displayID`, `w`, `h`, `refresh_rate`, `include_high_density_modes`, `closest` | Запрос ближайшего fullscreen-режима: монитор, размеры и частота в герцах. Флаг включает режимы высокой плотности; closest — выходное описание найденного режима. |

- [`ui\window\DestroyWindow`](../../docs/core_catalog/bindings/ui.lm2#L15580)

  Уничтожить окно.

  **Форма вызова [`SDL_DestroyWindow`](../../docs/core_catalog/bindings/ui.lm2#L15580):**

  ```lm2
  ui\window\sdl\DestroyWindow(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Все принадлежащие этому окну дочерние окна тоже уничтожаются рекурсивно.

  На некоторых платформах видимое окно может оставаться на экране до следующей обработки событий SDL, хотя SDL_Window уже недействительно после этого вызова.

  thread: function следует вызывать только в main thread.

  Функция доступна с версии SDL 3.2.0.

  См. также: SDL_CreatePopupWindow
  См. также: SDL_CreateWindow
  См. также: SDL_CreateWindowWithProperties

  </details>

  **Реализация C:** [SDL_video.c:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4518)

  Источник: [SDL_video.h:2998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2998) · [Адаптер LMX: ui.lm2:15575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15575) · [SDL_video.h:3018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3018) · [Адаптер LMX: ui.lm2:15575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15575)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff413660a8ba1d71).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyWindow](https://wiki.libsdl.org/SDL3/SDL_DestroyWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\DestroyWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15454)

  Уничтожьте поверхность, связанную с окном.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_DestroyWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15454):**

  ```lm2
  ui\window\sdl\DestroyWindowSurface(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowSurface
  са: SDL_WindowHasSurface

  </details>

  **Реализация C:** [SDL_video.c:3777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3777)

  Источник: [SDL_video.h:2533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2533) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2547) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e7403f779159b36).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyWindowSurface](https://wiki.libsdl.org/SDL3/SDL_DestroyWindowSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_DestroyContext`](../../docs/core_catalog/bindings/ui.lm2#L14278)

  Удалить context OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_DestroyContext`](../../docs/core_catalog/bindings/ui.lm2#L14278):**

  ```lm2
  ui\window\sdl\GL_DestroyContext(input_context)
  ```

  <a id="worked-capi_841dc1780a6cd5c1"></a>
  **Пример на LMX · `SDL_GL_DestroyContext`**

  Сохраним ответ `GL_DestroyContext` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GL_DestroyContext(context)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_CreateContext

  </details>

  **Реализация C:** [SDL_video.c:5636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5636)

  Источник: [SDL_video.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3473) · [Адаптер LMX: ui.lm2:14271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14271) · [SDL_video.h:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3486) · [Адаптер LMX: ui.lm2:14271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_841dc1780a6cd5c1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_DestroyContext](https://wiki.libsdl.org/SDL3/SDL_GL_DestroyContext) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14502)

  Получите максимальное соответствие запрошенному режиму отображения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14502):**

  ```lm2
  ui\window\sdl\GetClosestFullscreenDisplayMode(input_displayID input_w input_h input_refresh_rate input_include_high_density_modes input_closest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Доступные режимы отображения сканируются, и `closest` заполняется ближайшим режимом, соответствующим запрошенному режиму, и возвращается. format режима и частота обновления по умолчанию соответствуют режиму рабочего стола, если для них установлено значение 0. Режимы сканируются, при этом размер является первым приоритетом, format — вторым приоритетом и, наконец, проверяется частота обновления. Если все доступные режимы слишком малы, возвращается false.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDisplays
  са: SDL_GetFullscreenDisplayModes

  </details>

  **Реализация C:** [SDL_video.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1373)

  Источник: [SDL_video.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-835) · [Адаптер LMX: ui.lm2:14484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14484) · [SDL_video.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-864) · [Адаптер LMX: ui.lm2:14484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f060c7c63ad7d668).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetClosestFullscreenDisplayMode](https://wiki.libsdl.org/SDL3/SDL_GetClosestFullscreenDisplayMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

Window выбирает окно для запроса захвата клавиатуры/мыши или родителя. GetGrabbedWindow вызывается без аргументов и возвращает окно с захватом.

- [`ui\window\GetGrabbedWindow`](../../docs/core_catalog/bindings/ui.lm2#L15267)

  Получите окно, в котором в данный момент включен захват ввода.

  **Результат:** окно, если ввод захвачен, или NULL в противном случае.

  **Форма вызова [`SDL_GetGrabbedWindow`](../../docs/core_catalog/bindings/ui.lm2#L15267):**

  ```lm2
  ui\window\sdl\GetGrabbedWindow()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowMouseGrab
  са: SDL_SetWindowKeyboardGrab

  </details>

  **Реализация C:** [SDL_video.c:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4092)

  Источник: [SDL_video.h:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2633) · [Адаптер LMX: ui.lm2:15252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15252) · [SDL_video.h:2645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2645) · [Адаптер LMX: ui.lm2:15252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b5eaa71ae5abe42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetGrabbedWindow](https://wiki.libsdl.org/SDL3/SDL_GetGrabbedWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L15468)

  Получить режим захвата клавиатуры окна.

  **Результат:** true, если клавиатура схвачена, и false в противном случае.

  **Форма вызова [`SDL_GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L15468):**

  ```lm2
  ui\window\sdl\GetWindowKeyboardGrab(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowKeyboardGrab

  </details>

  **Реализация C:** [SDL_video.c:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4080)

  Источник: [SDL_video.h:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2602) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2614) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3e246742a18fbcf4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowKeyboardGrab](https://wiki.libsdl.org/SDL3/SDL_GetWindowKeyboardGrab) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L15475)

  Получить режим захвата окна мышью.

  **Результат:** true, если мышь схвачена, и false в противном случае.

  **Форма вызова [`SDL_GetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L15475):**

  ```lm2
  ui\window\sdl\GetWindowMouseGrab(input_window)
  ```

  <a id="worked-capi_337f2c18ea84971a"></a>
  **Пример на LMX · `SDL_GetWindowMouseGrab`**

  Сохраним ответ `GetWindowMouseGrab` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GetWindowMouseGrab(window)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowMouseRect
  са: SDL_SetWindowMouseRect
  са: SDL_SetWindowMouseGrab
  са: SDL_SetWindowKeyboardGrab

  </details>

  **Реализация C:** [SDL_video.c:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4086)

  Источник: [SDL_video.h:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2616) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2631) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_337f2c18ea84971a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowMouseGrab](https://wiki.libsdl.org/SDL3/SDL_GetWindowMouseGrab) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15293)

  Получить родителя окна.

  **Результат:** родительский элемент окна в случае успеха или NULL, если у окна нет родительского элемента.

  **Форма вызова [`SDL_GetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15293):**

  ```lm2
  ui\window\sdl\GetWindowParent(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreatePopupWindow

  </details>

  **Реализация C:** [SDL_video.c:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2908)

  Источник: [SDL_video.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1486) · [Адаптер LMX: ui.lm2:15286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15286) · [SDL_video.h:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1499) · [Адаптер LMX: ui.lm2:15286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8cca8153f89a9b5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowParent](https://wiki.libsdl.org/SDL3/SDL_GetWindowParent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно для показа, скрытия, сворачивания, разворачивания или поднятия. |
| `x`, `y` | Входное положение системного меню в координатах клиентской области окна. |

- [`ui\window\HideWindow`](../../docs/core_catalog/bindings/ui.lm2#L15482)

  Скрыть окно.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_HideWindow`](../../docs/core_catalog/bindings/ui.lm2#L15482):**

  ```lm2
  ui\window\sdl\HideWindow(input_window)
  ```

  <a id="worked-capi_42b9e9b998bc06d6"></a>
  **Пример на LMX · `SDL_HideWindow`**

  Сохраним ответ `HideWindow` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\HideWindow(window)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ShowWindow
  са: SDL_WINDOW_HIDDEN

  </details>

  **Реализация C:** [SDL_video.c:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3451)

  Источник: [SDL_video.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2201) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2215) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42b9e9b998bc06d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HideWindow](https://wiki.libsdl.org/SDL3/SDL_HideWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\MaximizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15489)

  Попросите сделать окно как можно больше.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_MaximizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15489):**

  ```lm2
  ui\window\sdl\MaximizeWindow(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окна без изменения размера не могут быть развернуты. В окне должен быть установлен flag SDL_WINDOW_RESIZABLE, иначе это не будет иметь никакого эффекта.

  В некоторых оконных системах этот запрос является асинхронным, и новое состояние окна может не быть применено сразу после возврата этой function. Если требуется немедленное изменение, вызовите SDL_SyncWindow(), чтобы заблокировать его до тех пор, пока изменения не вступят в силу.

  При изменении состояния окна будет генерироваться событие SDL_EVENT_WINDOW_MAXIMIZED. Обратите внимание: поскольку это всего лишь запрос, оконная система может запретить изменение состояния.

  При развертывании окна соблюдение ограничений, установленных с помощью SDL_SetWindowMaximumSize(), зависит от политики оконного менеджера. Win32 и macOS применяют ограничения при развертывании, тогда как оконные менеджеры X11 и Wayland могут различаться.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_MinimizeWindow
  са: SDL_RestoreWindow
  са: SDL_SyncWindow

  </details>

  **Реализация C:** [SDL_video.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3499)

  Источник: [SDL_video.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2237) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2269) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e9fe59da07f791d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_MaximizeWindow](https://wiki.libsdl.org/SDL3/SDL_MaximizeWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\MinimizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15496)

  Попросите свернуть окно до пиктограммы.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_MinimizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15496):**

  ```lm2
  ui\window\sdl\MinimizeWindow(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если окно находится в полноэкранном состоянии, этот запрос не имеет прямого эффекта.
  Это может изменить состояние, в которое возвращается окно при выходе из полноэкранного режима.

  В некоторых оконных системах этот запрос является асинхронным, и новое состояние окна может не быть применено сразу после возврата этой function. Если требуется немедленное изменение, вызовите SDL_SyncWindow(), чтобы заблокировать его до тех пор, пока изменения не вступят в силу.

  При изменении состояния окна будет генерироваться событие SDL_EVENT_WINDOW_MINIMIZED. Обратите внимание: поскольку это всего лишь запрос, оконная система может запретить изменение состояния.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_MaximizeWindow
  са: SDL_RestoreWindow
  са: SDL_SyncWindow

  </details>

  **Реализация C:** [SDL_video.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3522)

  Источник: [SDL_video.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2271) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2298) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9718a8ab7633345).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_MinimizeWindow](https://wiki.libsdl.org/SDL3/SDL_MinimizeWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\RaiseWindow`](../../docs/core_catalog/bindings/ui.lm2#L15503)

  Запросите, чтобы окно было поднято над другими окнами и получило фокус ввода.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RaiseWindow`](../../docs/core_catalog/bindings/ui.lm2#L15503):**

  ```lm2
  ui\window\sdl\RaiseWindow(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Результат этого запроса зависит от политики диспетчера окон рабочего стола, особенно если открытие запрошенного окна приведет к перехвату фокуса у другого приложения. Если окно успешно открывается и получает фокус ввода, будет генерироваться событие SDL_EVENT_WINDOW_FOCUS_GAINED, и в окне будет установлен flag SDL_WINDOW_INPUT_FOCUS.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3486)

  Источник: [SDL_video.h:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2217) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2235) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e38566175c5660fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RaiseWindow](https://wiki.libsdl.org/SDL3/SDL_RaiseWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\RestoreWindow`](../../docs/core_catalog/bindings/ui.lm2#L15510)

  Запросить восстановление размера и положения свернутого или развернутого окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RestoreWindow`](../../docs/core_catalog/bindings/ui.lm2#L15510):**

  ```lm2
  ui\window\sdl\RestoreWindow(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если окно находится в полноэкранном состоянии, этот запрос не имеет прямого эффекта.
  Это может изменить состояние, в которое возвращается окно при выходе из полноэкранного режима.

  В некоторых оконных системах этот запрос является асинхронным, и новое состояние окна может не быть применено сразу после возврата этой function. Если требуется немедленное изменение, вызовите SDL_SyncWindow(), чтобы заблокировать его до тех пор, пока изменения не вступят в силу.

  При изменении состояния окна будет генерироваться событие SDL_EVENT_WINDOW_RESTORED. Обратите внимание: поскольку это всего лишь запрос, оконная система может запретить изменение состояния.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_MaximizeWindow
  са: SDL_MinimizeWindow
  са: SDL_SyncWindow

  </details>

  **Реализация C:** [SDL_video.c:3541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3541)

  Источник: [SDL_video.h:2300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2300) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2328) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d09e807a252ac5c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RestoreWindow](https://wiki.libsdl.org/SDL3/SDL_RestoreWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\ShowWindow`](../../docs/core_catalog/bindings/ui.lm2#L15517)

  Покажите окно.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowWindow`](../../docs/core_catalog/bindings/ui.lm2#L15517):**

  ```lm2
  ui\window\sdl\ShowWindow(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HideWindow
  са: SDL_RaiseWindow

  </details>

  **Реализация C:** [SDL_video.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3417)

  Источник: [SDL_video.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2185) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2199) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f52ea02984bb1240).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowWindow](https://wiki.libsdl.org/SDL3/SDL_ShowWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\ShowWindowSystemMenu`](../../docs/core_catalog/bindings/ui.lm2#L14804)

  Отображение меню окна системного уровня.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowWindowSystemMenu`](../../docs/core_catalog/bindings/ui.lm2#L14804):**

  ```lm2
  ui\window\sdl\ShowWindowSystemMenu(input_window input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это меню окна по умолчанию предоставляется системой и на некоторых платформах предоставляет функциональные возможности для установки или изменения привилегированного состояния окна, например перемещения его между рабочими пространствами или дисплеями или переключения свойства «всегда наверху».

  На платформах или настольных компьютерах, где это не поддерживается, эта function ничего не делает.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6146)

  Источник: [SDL_video.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2794) · [Адаптер LMX: ui.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14784) · [SDL_video.h:2817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2817) · [Адаптер LMX: ui.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c67db06a54d9ca5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowWindowSystemMenu](https://wiki.libsdl.org/SDL3/SDL_ShowWindowSystemMenu) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Изменяемое окно. |
| `focusable`, `grabbed`, `modal` | Включение возможности фокуса, захвата ввода или модальности окна. |
| `parent` | Новое родительское окно. |

- [`ui\window\SetWindowFocusable`](../../docs/core_catalog/bindings/ui.lm2#L14867)

  Установите, может ли окно иметь фокус ввода.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowFocusable`](../../docs/core_catalog/bindings/ui.lm2#L14867):**

  ```lm2
  ui\window\sdl\SetWindowFocusable(input_window input_focusable)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:3928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3928)

  Источник: [SDL_video.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2779) · [Адаптер LMX: ui.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14858) · [SDL_video.h:2791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2791) · [Адаптер LMX: ui.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14858)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e6043d29c43f9a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowFocusable](https://wiki.libsdl.org/SDL3/SDL_SetWindowFocusable) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L14893)

  Установите режим захвата клавиатуры окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L14893):**

  ```lm2
  ui\window\sdl\SetWindowKeyboardGrab(input_window input_grabbed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Захват клавиатуры позволяет захватывать системные сочетания клавиш, такие как Alt+Tab или клавиша Meta/Super. Обратите внимание, что не все системные сочетания клавиш могут быть перехвачены приложениями (одним примером является Ctrl+Alt+Del в Windows).

  Это в первую очередь предназначено для специализированных приложений, таких как клиенты VNC или интерфейсы VM. В обычных играх захват клавиатуры не должен использоваться.

  Когда захват клавиатуры включен, SDL будет продолжать обрабатывать Alt+Tab, когда окно полноэкранное, чтобы гарантировать, что пользователь не окажется в ловушке вашего приложения. Если у вас есть собственное сочетание клавиш для выхода из полноэкранного режима, вы можете подавить это поведение с помощью `SDL_HINT_ALLOW_ALT_TAB_WHILE_GRABBED`.

  Если вызывающий объект разрешает захват, в то время как в данный момент захватывается другое окно, другое окно теряет возможность захвата в пользу окна вызывающего объекта.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowKeyboardGrab
  са: SDL_SetWindowMouseGrab

  </details>

  **Реализация C:** [SDL_video.c:4020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4020)

  Источник: [SDL_video.h:2549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2549) · [Адаптер LMX: ui.lm2:14884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14884) · [SDL_video.h:2580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2580) · [Адаптер LMX: ui.lm2:14884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7bc6ee5f30ebef7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowKeyboardGrab](https://wiki.libsdl.org/SDL3/SDL_SetWindowKeyboardGrab) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowModal`](../../docs/core_catalog/bindings/ui.lm2#L14914)

  Переключить состояние окна на модальное.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowModal`](../../docs/core_catalog/bindings/ui.lm2#L14914):**

  ```lm2
  ui\window\sdl\SetWindowModal(input_window input_modal)
  ```

  <a id="worked-capi_0d2e4dc0d4be9370"></a>
  **Пример на LMX · `SDL_SetWindowModal`**

  Сохраним ответ `SetWindowModal` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\SetWindowModal(window modal)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтобы включить модальный статус для окна, окно в настоящее время должно быть дочерним окном родительского, иначе включение модального статуса не удастся.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowParent
  са: SDL_WINDOW_MODAL

  </details>

  **Реализация C:** [SDL_video.c:3859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3859)

  Источник: [SDL_video.h:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2759) · [Адаптер LMX: ui.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14905) · [SDL_video.h:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2777) · [Адаптер LMX: ui.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14905)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0d2e4dc0d4be9370).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowModal](https://wiki.libsdl.org/SDL3/SDL_SetWindowModal) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L14901)

  Установите режим захвата окна мышью.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L14901):**

  ```lm2
  ui\window\sdl\SetWindowMouseGrab(input_window input_grabbed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Захват мыши ограничивает курсор мыши окном.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowMouseRect
  са: SDL_SetWindowMouseRect
  са: SDL_SetWindowKeyboardGrab

  </details>

  **Реализация C:** [SDL_video.c:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4050)

  Источник: [SDL_video.h:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2582) · [Адаптер LMX: ui.lm2:14884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14884) · [SDL_video.h:2600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2600) · [Адаптер LMX: ui.lm2:14884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69342061965229f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowMouseGrab](https://wiki.libsdl.org/SDL3/SDL_SetWindowMouseGrab) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15306)

  Установите окно как дочернее по отношению к родительскому окну.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15306):**

  ```lm2
  ui\window\sdl\SetWindowParent(input_window input_parent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если окно уже является дочерним по отношению к существующему окну, оно будет передано новому владельцу. Установка родительского окна на NULL отменяет родительское окно и удаляет статус дочернего окна.

  Если родительское окно скрыто или уничтожено, операция будет рекурсивно применена к дочерним окнам. Дочерние окна, скрытые родительским окном, для которых не был явно установлен статус скрытого, будут восстановлены при отображении родительского окна.

  Попытка установить родителя окна, которое в данный момент находится в модальном состоянии, завершится неудачей. Используйте SDL_SetWindowModal(), чтобы отменить модальный статус, прежде чем пытаться изменить родительский элемент.

  Всплывающие окна не могут изменить родителей, и попытки сделать это потерпят неудачу.

  Установка родительского окна, которое в данный момент является родственным или потомком дочернего окна, приводит к неопределенному поведению.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowModal

  </details>

  **Реализация C:** [SDL_video.c:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3827)

  Источник: [SDL_video.h:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2725) · [Адаптер LMX: ui.lm2:15297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15297) · [SDL_video.h:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2757) · [Адаптер LMX: ui.lm2:15297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15297)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a6a7646195ac319).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowParent](https://wiki.libsdl.org/SDL3/SDL_SetWindowParent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`ui\window\EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15185)

  Получите текущий активный дисплей EGL.

  **Результат:** текущий активный дисплей EGL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15185):**

  ```lm2
  ui\window\sdl\EGL_GetCurrentDisplay()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:5532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5532)

  Источник: [SDL_video.h:3340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3340) · [Адаптер LMX: ui.lm2:15178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15178) · [SDL_video.h:3350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3350) · [Адаптер LMX: ui.lm2:15178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_72faf260f4486b90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EGL_GetCurrentDisplay](https://wiki.libsdl.org/SDL3/SDL_EGL_GetCurrentDisplay) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetCurrentDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14149)

  Получить информацию о текущем режиме отображения.

  **Результат:** pointer на режим отображения рабочего стола или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetCurrentDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14149):**

  ```lm2
  ui\window\sdl\GetCurrentDisplayMode(input_displayID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Есть разница между этой function и SDL_GetDesktopDisplayMode(), когда SDL работает в полноэкранном режиме и меняет разрешение. В этом случае эта function вернет текущий режим отображения, а не предыдущий собственный режим отображения.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDesktopDisplayMode
  са: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1506)

  Источник: [SDL_video.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-887) · [Адаптер LMX: ui.lm2:14142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14142) · [SDL_video.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-906) · [Адаптер LMX: ui.lm2:14142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14142)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8b9fbc9d4969798).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCurrentDisplayMode](https://wiki.libsdl.org/SDL3/SDL_GetCurrentDisplayMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14097)

  Получите ориентацию дисплея.

  **Результат:** значение перечисления SDL_DisplayOrientation для отображения или `SDL_ORIENTATION_UNKNOWN`, если оно недоступно.

  **Форма вызова [`SDL_GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14097):**

  ```lm2
  ui\window\sdl\GetCurrentDisplayOrientation(input_displayID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1137)

  Источник: [SDL_video.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-765) · [Адаптер LMX: ui.lm2:14089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14089) · [SDL_video.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-778) · [Адаптер LMX: ui.lm2:14089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14089)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06e9a7ceab845cc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCurrentDisplayOrientation](https://wiki.libsdl.org/SDL3/SDL_GetCurrentDisplayOrientation) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDesktopDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14156)

  Получите информацию о режиме отображения рабочего стола.

  **Результат:** pointer на режим отображения рабочего стола или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDesktopDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14156):**

  ```lm2
  ui\window\sdl\GetDesktopDisplayMode(input_displayID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Есть разница между этой function и SDL_GetCurrentDisplayMode(), когда SDL работает в полноэкранном режиме и меняет разрешение. В этом случае эта function вернет предыдущий собственный режим отображения, а не текущий режим отображения.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetCurrentDisplayMode
  са: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1480)

  Источник: [SDL_video.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-866) · [Адаптер LMX: ui.lm2:14142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14142) · [SDL_video.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-885) · [Адаптер LMX: ui.lm2:14142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14142)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c700ef21b03addd8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDesktopDisplayMode](https://wiki.libsdl.org/SDL3/SDL_GetDesktopDisplayMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayBounds`](../../docs/core_catalog/bindings/ui.lm2#L14516)

  Получите область рабочего стола, представленную дисплеем.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetDisplayBounds`](../../docs/core_catalog/bindings/ui.lm2#L14516):**

  ```lm2
  ui\window\sdl\GetDisplayBounds(input_displayID input_rect)
  ```

  <a id="worked-capi_1b8672daaaf9e86b"></a>
  **Пример на LMX · `SDL_GetDisplayBounds`**

  Сохраним ответ `GetDisplayBounds` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GetDisplayBounds(displayID rect)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Основной дисплей часто располагается по адресу (0,0), ), но может быть размещен в другом месте в зависимости от layout монитора.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDisplayUsableBounds
  са: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1062)

  Источник: [SDL_video.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-704) · [Адаптер LMX: ui.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14507) · [SDL_video.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-722) · [Адаптер LMX: ui.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b8672daaaf9e86b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDisplayBounds](https://wiki.libsdl.org/SDL3/SDL_GetDisplayBounds) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayContentScale`](../../docs/core_catalog/bindings/ui.lm2#L14138)

  Получите масштаб содержимого дисплея.

  **Результат:** масштаб содержимого дисплея или 0.0f в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayContentScale`](../../docs/core_catalog/bindings/ui.lm2#L14138):**

  ```lm2
  ui\window\sdl\GetDisplayContentScale(input_displayID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Масштаб контента — это ожидаемый масштаб контента, основанный на настройках дисплея DPI. Например, дисплей 4K может иметь масштаб отображения 2.0 (200%). Это означает, что пользователь ожидает, что элементы UI на этом дисплее будут в два раза больше, чтобы улучшить читаемость.

  После создания окна SDL_GetWindowDisplayScale() следует использовать для запроса коэффициента масштабирования содержимого для отдельных окон вместо запроса отображения окна и вызова этой function, поскольку коэффициент масштабирования содержимого для каждого окна может отличаться от базового значения дисплея, на котором оно находится, особенно в конфигурациях рабочего стола с высоким DPI и/или с несколькими мониторами.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowDisplayScale
  са: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1168)

  Источник: [SDL_video.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-780) · [Адаптер LMX: ui.lm2:14131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14131) · [SDL_video.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-805) · [Адаптер LMX: ui.lm2:14131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14131)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30355be41360f7d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDisplayContentScale](https://wiki.libsdl.org/SDL3/SDL_GetDisplayContentScale) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayForPoint`](../../docs/core_catalog/bindings/ui.lm2#L15593)

  Получите отображение, содержащее точку.

  **Результат:** instance ID отображения, содержащего точку, или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayForPoint`](../../docs/core_catalog/bindings/ui.lm2#L15593):**

  ```lm2
  ui\window\sdl\GetDisplayForPoint(input_point)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDisplayBounds
  са: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1667)

  Источник: [SDL_video.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-908) · [Адаптер LMX: ui.lm2:15585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15585) · [SDL_video.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-922) · [Адаптер LMX: ui.lm2:15585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8cdd8d01abcbd90c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDisplayForPoint](https://wiki.libsdl.org/SDL3/SDL_GetDisplayForPoint) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayForRect`](../../docs/core_catalog/bindings/ui.lm2#L15606)

  Получите дисплей, в основном содержащий прямоугольник.

  **Результат:** instance ID отображения, полностью содержащий прямоугольник или ближайший к центру прямоугольника в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayForRect`](../../docs/core_catalog/bindings/ui.lm2#L15606):**

  ```lm2
  ui\window\sdl\GetDisplayForRect(input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDisplayBounds
  са: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1677)

  Источник: [SDL_video.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-924) · [Адаптер LMX: ui.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15598) · [SDL_video.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-939) · [Адаптер LMX: ui.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b97440953db9e8dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDisplayForRect](https://wiki.libsdl.org/SDL3/SDL_GetDisplayForRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayForWindow`](../../docs/core_catalog/bindings/ui.lm2#L15318)

  Получите отображение, связанное с окном.

  **Результат:** instance ID дисплея, содержащий центр окна в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayForWindow`](../../docs/core_catalog/bindings/ui.lm2#L15318):**

  ```lm2
  ui\window\sdl\GetDisplayForWindow(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDisplayBounds
  са: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1779)

  Источник: [SDL_video.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-941) · [Адаптер LMX: ui.lm2:15310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15310) · [SDL_video.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-956) · [Адаптер LMX: ui.lm2:15310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d616e9acb36dbb47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDisplayForWindow](https://wiki.libsdl.org/SDL3/SDL_GetDisplayForWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayName`](../../docs/core_catalog/bindings/ui.lm2#L14127)

  Получите имя дисплея в UTF-8 encoding.

  **Результат:** имя дисплея или NULL в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayName`](../../docs/core_catalog/bindings/ui.lm2#L14127):**

  ```lm2
  ui\window\sdl\GetDisplayName(input_displayID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1053)

  Источник: [SDL_video.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-689) · [Адаптер LMX: ui.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14120) · [SDL_video.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-702) · [Адаптер LMX: ui.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a51d626bfb83376).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDisplayName](https://wiki.libsdl.org/SDL3/SDL_GetDisplayName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayProperties`](../../docs/core_catalog/bindings/ui.lm2#L14116)

  Получите свойства, связанные с отображением.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetDisplayProperties`](../../docs/core_catalog/bindings/ui.lm2#L14116):**

  ```lm2
  ui\window\sdl\GetDisplayProperties(input_displayID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие свойства, доступные read-only, предоставляются SDL:

  - `SDL_PROP_DISPLAY_HDR_ENABLED_BOOLEAN`: true, если дисплей имеет запас HDR выше точки белого SDR. Это предназначено только для информационных и диагностических целей, поскольку не все платформы предоставляют эту информацию на уровне отображения.

  На KMS/DRM:

  - `SDL_PROP_DISPLAY_KMSDRM_PANEL_ORIENTATION_NUMBER`:  свойство «ориентация панели» для отображения в градусах вращения по часовой стрелке.
  Обратите внимание, что это предоставляется только в качестве подсказки, и приложение несет ответственность за любые преобразования координат, необходимые для соответствия запрошенной ориентации дисплея.

  На Вейланде:

  - `SDL_PROP_DISPLAY_WAYLAND_WL_OUTPUT_POINTER`: wl_output, связанный с дисплеем.

  В Windows:

  - `SDL_PROP_DISPLAY_WINDOWS_HMONITOR_POINTER`: handle монитора (HMONITOR), связанный с дисплеем.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1041)

  Источник: [SDL_video.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-646) · [Адаптер LMX: ui.lm2:14109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14109) · [SDL_video.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-682) · [Адаптер LMX: ui.lm2:14109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f6bd8ae3306c463).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDisplayProperties](https://wiki.libsdl.org/SDL3/SDL_GetDisplayProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayUsableBounds`](../../docs/core_catalog/bindings/ui.lm2#L14524)

  Получите полезную область рабочего стола, представленную дисплеем, в координатах экрана.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetDisplayUsableBounds`](../../docs/core_catalog/bindings/ui.lm2#L14524):**

  ```lm2
  ui\window\sdl\GetDisplayUsableBounds(input_displayID input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это та же область, что и в отчетах SDL_GetDisplayBounds(), но из нее удалены части, зарезервированные системой. Например, на Apple macOS при этом вычитается площадь, занимаемая строкой меню и док-станцией.

  Настройка полноэкранного режима окна обычно обходит эти неиспользуемые области, поэтому это хорошие рекомендации по максимальному пространству, доступному для неполноэкранного окна.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDisplayBounds
  са: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1098)

  Источник: [SDL_video.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-724) · [Адаптер LMX: ui.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14507) · [SDL_video.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-748) · [Адаптер LMX: ui.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f84fa401fe090958).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDisplayUsableBounds](https://wiki.libsdl.org/SDL3/SDL_GetDisplayUsableBounds) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplays`](../../docs/core_catalog/bindings/ui.lm2#L15619)

  Получите список подключенных в данный момент дисплеев.

  **Результат:** array display instance IDs, завершающийся 0, либо NULL при ошибке; подробности даёт SDL_GetError(). Когда array больше не нужен, его следует освободить вызовом SDL_free().

  **Форма вызова [`SDL_GetDisplays`](../../docs/core_catalog/bindings/ui.lm2#L15619):**

  ```lm2
  ui\window\sdl\GetDisplays(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-952)

  Источник: [SDL_video.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-617) · [Адаптер LMX: ui.lm2:15611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15611) · [SDL_video.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-630) · [Адаптер LMX: ui.lm2:15611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15611)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2a5ec93014679e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDisplays](https://wiki.libsdl.org/SDL3/SDL_GetDisplays) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/ui.lm2#L14539)

  Получите список полноэкранных режимов отображения, доступных на дисплее.

  **Результат:** завершенный array pointer режима отображения NULL или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/ui.lm2#L14539):**

  ```lm2
  ui\window\sdl\GetFullscreenDisplayModes(input_displayID input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Режимы отображения отсортированы по следующему приоритету:

  - w -> от большего к меньшему
  - h -> от большего к меньшему
  - bit на пиксель -> больше цветов к меньшему количеству цветов
  - расположение упакованных пикселей -> от большего к меньшему
  - частота обновления -> от самой высокой к самой низкой
  - Плотность пикселей -> от минимальной к максимальной

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1337)

  Источник: [SDL_video.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-807) · [Адаптер LMX: ui.lm2:14529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14529) · [SDL_video.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-833) · [Адаптер LMX: ui.lm2:14529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14529)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_491e4f3223c407fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetFullscreenDisplayModes](https://wiki.libsdl.org/SDL3/SDL_GetFullscreenDisplayModes) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14105)

  Получите ориентацию дисплея, когда он не повернут.

  **Результат:** значение перечисления SDL_DisplayOrientation для отображения или `SDL_ORIENTATION_UNKNOWN`, если оно недоступно.

  **Форма вызова [`SDL_GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14105):**

  ```lm2
  ui\window\sdl\GetNaturalDisplayOrientation(input_displayID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1123)

  Источник: [SDL_video.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-750) · [Адаптер LMX: ui.lm2:14089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14089) · [SDL_video.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-763) · [Адаптер LMX: ui.lm2:14089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14089)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a592e68b39b081f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNaturalDisplayOrientation](https://wiki.libsdl.org/SDL3/SDL_GetNaturalDisplayOrientation) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetPrimaryDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15165)

  Верните основной дисплей.

  **Результат:** instance ID основного дисплея в случае успеха или 0 в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetPrimaryDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15165):**

  ```lm2
  ui\window\sdl\GetPrimaryDisplay()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetDisplays

  </details>

  **Реализация C:** [SDL_video.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1000)

  Источник: [SDL_video.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-632) · [Адаптер LMX: ui.lm2:15157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15157) · [SDL_video.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-644) · [Адаптер LMX: ui.lm2:15157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15157)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a746365da23e44b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPrimaryDisplay](https://wiki.libsdl.org/SDL3/SDL_GetPrimaryDisplay) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L15045)

  Получите соотношение сторон клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L15045):**

  ```lm2
  ui\window\sdl\GetWindowAspectRatio(input_window input_min_aspect input_max_aspect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowAspectRatio

  </details>

  **Реализация C:** [SDL_video.c:3261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3261)

  Источник: [SDL_video.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1939) · [Адаптер LMX: ui.lm2:15034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15034) · [SDL_video.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1956) · [Адаптер LMX: ui.lm2:15034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15034)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7db6c8d5bdb4fee9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowAspectRatio](https://wiki.libsdl.org/SDL3/SDL_GetWindowAspectRatio) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowBordersSize`](../../docs/core_catalog/bindings/ui.lm2#L15138)

  Получить размер границ окна (декораций) вокруг клиентской области.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowBordersSize`](../../docs/core_catalog/bindings/ui.lm2#L15138):**

  ```lm2
  ui\window\sdl\GetWindowBordersSize(input_window input_top input_left input_bottom input_right)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если эта function завершается неудачей (возвращает false), значения размера будут инициализированы как 0, 0, 0, 0 (, если указан pointer, отличный от NULL), как если бы рассматриваемое окно было без полей.

  Примечание. Эта function может дать сбой в системах, где окно еще не было оформлено сервером отображения (например, сразу после вызова SDL_CreateWindow). Рекомендуется подождать, по крайней мере, до тех пор, пока окно не будет представлено и скомпоновано, чтобы оконная система могла украсить окно и предоставить размеры границ для SDL.

  Эта function также возвращает false, если получение информации не поддерживается.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowSize

  </details>

  **Реализация C:** [SDL_video.c:3274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3274)

  Источник: [SDL_video.h:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1958) · [Адаптер LMX: ui.lm2:15123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15123) · [SDL_video.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1993) · [Адаптер LMX: ui.lm2:15123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77717943efe3a5b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowBordersSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowBordersSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowDisplayScale`](../../docs/core_catalog/bindings/ui.lm2#L15420)

  Получите масштаб отображения контента относительно размера пикселя окна.

  **Результат:** масштаб дисплея или 0.0f в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowDisplayScale`](../../docs/core_catalog/bindings/ui.lm2#L15420):**

  ```lm2
  ui\window\sdl\GetWindowDisplayScale(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это комбинация плотности пикселей окна и масштаба отображаемого содержимого, и это ожидаемый масштаб для отображения содержимого в этом окне. Например, если окно 3840x2160 имеет масштаб отображения 2.0, пользователь ожидает, что контент будет занимать вдвое больше пикселей и иметь тот же физический размер, как если бы он отображался в окне 1920x1080 с масштабом отображения 1.0.

  Концептуально это значение соответствует настройке отображения масштаба и обновляется при изменении этой настройки или при переходе окна к дисплею с другой настройкой масштаба.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1888)

  Источник: [SDL_video.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-977) · [Адаптер LMX: ui.lm2:15413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15413) · [SDL_video.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-999) · [Адаптер LMX: ui.lm2:15413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15413)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ff2bc7f845bb541).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowDisplayScale](https://wiki.libsdl.org/SDL3/SDL_GetWindowDisplayScale) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L15560)

  Запросите режим отображения, который будет использоваться, когда окно отображается в полноэкранном режиме.

  **Результат:** pointer на эксклюзивный полноэкранный режим для использования или NULL для полноэкранного режима рабочего стола без полей.

  **Форма вызова [`SDL_GetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L15560):**

  ```lm2
  ui\window\sdl\GetWindowFullscreenMode(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowFullscreenMode
  са: SDL_SetWindowFullscreen

  </details>

  **Реализация C:** [SDL_video.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2175)

  Источник: [SDL_video.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1036) · [Адаптер LMX: ui.lm2:15553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15553) · [SDL_video.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1050) · [Адаптер LMX: ui.lm2:15553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15553)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b12e3e45816fdc97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowFullscreenMode](https://wiki.libsdl.org/SDL3/SDL_GetWindowFullscreenMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L15076)

  Получите максимальный размер клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L15076):**

  ```lm2
  ui\window\sdl\GetWindowMaximumSize(input_window input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowMinimumSize
  са: SDL_SetWindowMaximumSize

  </details>

  **Реализация C:** [SDL_video.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3405)

  Источник: [SDL_video.h:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2071) · [Адаптер LMX: ui.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15065) · [SDL_video.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2089) · [Адаптер LMX: ui.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce42093aaeb7f826).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowMaximumSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowMaximumSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L15085)

  Получите минимальный размер клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L15085):**

  ```lm2
  ui\window\sdl\GetWindowMinimumSize(input_window input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowMaximumSize
  са: SDL_SetWindowMinimumSize

  </details>

  **Реализация C:** [SDL_video.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3365)

  Источник: [SDL_video.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2033) · [Адаптер LMX: ui.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15065) · [SDL_video.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2051) · [Адаптер LMX: ui.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6904f77eef42e31e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowMinimumSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowMinimumSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowPixelDensity`](../../docs/core_catalog/bindings/ui.lm2#L15435)

  Получите плотность пикселей окна.

  **Результат:** плотность пикселей или 0.0f в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowPixelDensity`](../../docs/core_catalog/bindings/ui.lm2#L15435):**

  ```lm2
  ui\window\sdl\GetWindowPixelDensity(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это отношение размера пикселя к размеру окна. Например, если окно имеет размер 1920x1080 и имеет back buffer высокой плотности размером 3840x2160 пикселей, плотность пикселей будет равна 2.0.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowDisplayScale

  </details>

  **Реализация C:** [SDL_video.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-1874)

  Источник: [SDL_video.h:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-958) · [Адаптер LMX: ui.lm2:15413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15413) · [SDL_video.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-975) · [Адаптер LMX: ui.lm2:15413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15413)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65e799da9737669e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowPixelDensity](https://wiki.libsdl.org/SDL3/SDL_GetWindowPixelDensity) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowPixelFormat`](../../docs/core_catalog/bindings/ui.lm2#L15353)

  Получите format пикселей, связанный с окном.

  **Результат:** format пикселей окна в случае успеха или SDL_PIXELFORMAT_UNKNOWN в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowPixelFormat`](../../docs/core_catalog/bindings/ui.lm2#L15353):**

  ```lm2
  ui\window\sdl\GetWindowPixelFormat(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2196)

  Источник: [SDL_video.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1067) · [Адаптер LMX: ui.lm2:15345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15345) · [SDL_video.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1079) · [Адаптер LMX: ui.lm2:15345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15345)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aba345eda646e2f8).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowPixelFormat](https://wiki.libsdl.org/SDL3/SDL_GetWindowPixelFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L15118)

  Получите положение окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L15118):**

  ```lm2
  ui\window\sdl\GetWindowPosition(input_window input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это текущая позиция окна, сообщенная оконной системой в последний раз.

  Если вам не нужно значение для одной из позиций, NULL можно передать в parameter `x` или `y`.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowPosition

  </details>

  **Реализация C:** [SDL_video.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3065)

  Источник: [SDL_video.h:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1790) · [Адаптер LMX: ui.lm2:15107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15107) · [SDL_video.h:1813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1813) · [Адаптер LMX: ui.lm2:15107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15107)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d821793db4a89fb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowPosition](https://wiki.libsdl.org/SDL3/SDL_GetWindowPosition) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L15094)

  Получите размер клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L15094):**

  ```lm2
  ui\window\sdl\GetWindowSize(input_window input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Размер пикселя окна может отличаться от размера его координат, если окно отображается на дисплее с высокой плотностью пикселей. Используйте SDL_GetWindowSizeInPixels() или SDL_GetRenderOutputSize(), чтобы получить реальный размер клиентской области в пикселях.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderOutputSize
  са: SDL_GetWindowSizeInPixels
  са: SDL_SetWindowSize
  са: SDL_EVENT_WINDOW_RESIZED

  </details>

  **Реализация C:** [SDL_video.c:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3232)

  Источник: [SDL_video.h:1852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1852) · [Адаптер LMX: ui.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15065) · [SDL_video.h:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1874) · [Адаптер LMX: ui.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5fe9df4ba01957f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSizeInPixels`](../../docs/core_catalog/bindings/ui.lm2#L15103)

  Получите размер клиентской области окна в пикселях.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowSizeInPixels`](../../docs/core_catalog/bindings/ui.lm2#L15103):**

  ```lm2
  ui\window\sdl\GetWindowSizeInPixels(input_window input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateWindow
  са: SDL_GetWindowSize

  </details>

  **Реализация C:** [SDL_video.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3303)

  Источник: [SDL_video.h:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1995) · [Адаптер LMX: ui.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15065) · [SDL_video.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2013) · [Адаптер LMX: ui.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f70f579b027cddee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowSizeInPixels](https://wiki.libsdl.org/SDL3/SDL_GetWindowSizeInPixels) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно, для которого задаются положение и размеры. |
| `max_w`, `max_h`, `min_w`, `min_h`, `x`, `y`, `w`, `h` | Входные положение, размер и пределы размера в координатах окна. X/y также принимают SDL_WINDOWPOS_CENTERED и SDL_WINDOWPOS_UNDEFINED. |
| `min_aspect`, `max_aspect` | Границы отношения ширины к высоте; 0 снимает соответствующее ограничение. |
| `bordered`, `fullscreen`, `mode`, `resizable` | Флаги рамки, изменения размеров и fullscreen. Mode выбирает fullscreen-режим монитора, NULL — режим рабочего стола. |

- [`ui\window\SetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L14720)

  Запросите установку соотношения сторон клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L14720):**

  ```lm2
  ui\window\sdl\SetWindowAspectRatio(input_window input_min_aspect input_max_aspect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Соотношение сторон — это отношение ширины к высоте, например: 2560x1600 будет 1.6. Большие соотношения сторон шире, а меньшие соотношения сторон уже.

  Если во время этого запроса окно находится в состоянии фиксированного размера, например развернуто или полноэкранно, запрос будет отложен до тех пор, пока окно не выйдет из этого состояния и снова не станет изменяемым размером.

  В некоторых оконных системах этот запрос является асинхронным, и новое соотношение сторон окна может не быть применено сразу после возврата этой function. Если требуется немедленное изменение, вызовите SDL_SyncWindow(), чтобы заблокировать его до тех пор, пока изменения не вступят в силу.

  При изменении размера окна будет генерироваться событие SDL_EVENT_WINDOW_RESIZED с новыми размерами окна. Обратите внимание, что новые размеры могут не соответствовать точному запрошенному соотношению сторон, поскольку некоторые оконные системы могут ограничивать размер окна в определенных сценариях (например, ограничивая размер области содержимого, чтобы он оставался в пределах пригодных для использования границ рабочего стола).
  Кроме того, поскольку это всего лишь запрос, он может быть отклонен оконной системой.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowAspectRatio
  са: SDL_SyncWindow

  </details>

  **Реализация C:** [SDL_video.c:3244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3244)

  Источник: [SDL_video.h:1898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1898) · [Адаптер LMX: ui.lm2:14709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14709) · [SDL_video.h:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1937) · [Адаптер LMX: ui.lm2:14709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14709)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b05f5e9aa2251169).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowAspectRatio](https://wiki.libsdl.org/SDL3/SDL_SetWindowAspectRatio) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowBordered`](../../docs/core_catalog/bindings/ui.lm2#L14841)

  Установите состояние границы окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowBordered`](../../docs/core_catalog/bindings/ui.lm2#L14841):**

  ```lm2
  ui\window\sdl\SetWindowBordered(input_window input_bordered)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это добавит или удалит flag окна `SDL_WINDOW_BORDERLESS`, а также добавит или удалит границу реального окна. Это недопустимо, если граница окна уже соответствует запрошенному состоянию.

  Вы не можете изменить состояние границы полноэкранного окна.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowFlags

  </details>

  **Реализация C:** [SDL_video.c:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3114)

  Источник: [SDL_video.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2091) · [Адаптер LMX: ui.lm2:14832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14832) · [SDL_video.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2111) · [Адаптер LMX: ui.lm2:14832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14832)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ee2552cbd3a9129).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowBordered](https://wiki.libsdl.org/SDL3/SDL_SetWindowBordered) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowFullscreen`](../../docs/core_catalog/bindings/ui.lm2#L14880)

  Запросите изменение полноэкранного состояния окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowFullscreen`](../../docs/core_catalog/bindings/ui.lm2#L14880):**

  ```lm2
  ui\window\sdl\SetWindowFullscreen(input_window input_fullscreen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию окно в полноэкранном состоянии использует полноэкранный режим рабочего стола без полей, но конкретный эксклюзивный режим отображения можно установить с помощью SDL_SetWindowFullscreenMode().

  В некоторых оконных системах этот запрос является асинхронным, и новое полноэкранное состояние может не быть применено сразу после возврата этой function. Если требуется немедленное изменение, вызовите SDL_SyncWindow(), чтобы заблокировать его до тех пор, пока изменения не вступят в силу.

  При изменении состояния окна будет генерироваться событие SDL_EVENT_WINDOW_ENTER_FULLSCREEN или SDL_EVENT_WINDOW_LEAVE_FULLSCREEN. Обратите внимание: поскольку это всего лишь запрос, он может быть отклонен оконной системой.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowFullscreenMode
  са: SDL_SetWindowFullscreenMode
  са: SDL_SyncWindow
  са: SDL_WINDOW_FULLSCREEN

  </details>

  **Реализация C:** [SDL_video.c:3560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3560)

  Источник: [SDL_video.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2330) · [Адаптер LMX: ui.lm2:14871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14871) · [SDL_video.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2360) · [Адаптер LMX: ui.lm2:14871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14871)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9eb72915c3d087f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowFullscreen](https://wiki.libsdl.org/SDL3/SDL_SetWindowFullscreen) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L14997)

  Установите режим отображения, который будет использоваться, когда окно видимо и в полноэкранном режиме.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L14997):**

  ```lm2
  ui\window\sdl\SetWindowFullscreenMode(input_window input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это влияет только на режим отображения, используемый в полноэкранном режиме. Чтобы изменить размер окна, когда оно не полноэкранное, используйте SDL_SetWindowSize().

  Если окно в настоящее время находится в полноэкранном состоянии, этот запрос является асинхронным в некоторых оконных системах, и новые размеры режима могут не применяться сразу после возврата этой function. Если требуется немедленное изменение, вызовите SDL_SyncWindow(), чтобы заблокировать его до тех пор, пока изменения не вступят в силу.

  Когда новый режим вступит в силу, будет отправлено событие SDL_EVENT_WINDOW_RESIZED и/или SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED с размерами нового режима.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowFullscreenMode
  са: SDL_SetWindowFullscreen
  са: SDL_SyncWindow

  </details>

  **Реализация C:** [SDL_video.c:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2137)

  Источник: [SDL_video.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1001) · [Адаптер LMX: ui.lm2:14986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14986) · [SDL_video.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1034) · [Адаптер LMX: ui.lm2:14986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14986)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_266fbb9e25c78513).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowFullscreenMode](https://wiki.libsdl.org/SDL3/SDL_SetWindowFullscreenMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L14750)

  Установите максимальный размер клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L14750):**

  ```lm2
  ui\window\sdl\SetWindowMaximumSize(input_window input_max_w input_max_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowMaximumSize
  са: SDL_SetWindowMinimumSize

  </details>

  **Реализация C:** [SDL_video.c:3377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3377)

  Источник: [SDL_video.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2053) · [Адаптер LMX: ui.lm2:14739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14739) · [SDL_video.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2069) · [Адаптер LMX: ui.lm2:14739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14739)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8df228192c58f725).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowMaximumSize](https://wiki.libsdl.org/SDL3/SDL_SetWindowMaximumSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L14765)

  Установите минимальный размер клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L14765):**

  ```lm2
  ui\window\sdl\SetWindowMinimumSize(input_window input_min_w input_min_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowMinimumSize
  са: SDL_SetWindowMaximumSize

  </details>

  **Реализация C:** [SDL_video.c:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3338)

  Источник: [SDL_video.h:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2015) · [Адаптер LMX: ui.lm2:14754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14754) · [SDL_video.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2031) · [Адаптер LMX: ui.lm2:14754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14754)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fdd4c63733202b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowMinimumSize](https://wiki.libsdl.org/SDL3/SDL_SetWindowMinimumSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L14795)

  Запросите установку положения окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L14795):**

  ```lm2
  ui\window\sdl\SetWindowPosition(input_window input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если окно находится в исключительно полноэкранном или развернутом состоянии, этот запрос не имеет никакого эффекта.

  Это можно использовать для перемещения окон полноэкранного рабочего стола на другой дисплей, однако, поскольку эксклюзивные полноэкранные окна привязаны к определенному дисплею, их можно переместить только программно с помощью SDL_SetWindowFullscreenMode().

  В некоторых оконных системах этот запрос является асинхронным, и новые координаты могут не быть применены сразу после возврата этой function. Если требуется немедленное изменение, вызовите SDL_SyncWindow(), чтобы заблокировать его до тех пор, пока изменения не вступят в силу.

  При изменении положения окна будет генерироваться событие SDL_EVENT_WINDOW_MOVED с новыми координатами окна. Обратите внимание, что новые координаты могут не совпадать с точными запрошенными координатами, поскольку некоторые оконные системы могут ограничивать положение окна в определенных сценариях (например,
  ограничение положения, чтобы окно всегда находилось в пределах рабочего стола).
  Кроме того, поскольку это всего лишь запрос, он может быть отклонен оконной системой.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowPosition
  са: SDL_SyncWindow

  </details>

  **Реализация C:** [SDL_video.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2987)

  Источник: [SDL_video.h:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1749) · [Адаптер LMX: ui.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14784) · [SDL_video.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1788) · [Адаптер LMX: ui.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c898a040f733c627).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowPosition](https://wiki.libsdl.org/SDL3/SDL_SetWindowPosition) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowResizable`](../../docs/core_catalog/bindings/ui.lm2#L14940)

  Установите состояние окна, размер которого может изменяться пользователем.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowResizable`](../../docs/core_catalog/bindings/ui.lm2#L14940):**

  ```lm2
  ui\window\sdl\SetWindowResizable(input_window input_resizable)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это добавит или удалит flag окна `SDL_WINDOW_RESIZABLE` и разрешит/запретит пользователю изменять размер окна. Это недопустимо, если состояние изменяемого размера окна уже соответствует запрошенному состоянию.

  Вы не можете изменить состояние изменяемого размера полноэкранного окна.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowFlags

  </details>

  **Реализация C:** [SDL_video.c:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3137)

  Источник: [SDL_video.h:2113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2113) · [Адаптер LMX: ui.lm2:14931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14931) · [SDL_video.h:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2133) · [Адаптер LMX: ui.lm2:14931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14931)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21ed464e78fa040d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowResizable](https://wiki.libsdl.org/SDL3/SDL_SetWindowResizable) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L14780)

  Запросите установку размера клиентской области окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L14780):**

  ```lm2
  ui\window\sdl\SetWindowSize(input_window input_w input_h)
  ```

  <a id="worked-capi_c9520de41834a2f3"></a>
  **Пример на LMX · `SDL_SetWindowSize`**

  Сохраним ответ `SetWindowSize` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\SetWindowSize(window w h)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если окно находится в полноэкранном или развернутом состоянии, этот запрос не имеет никакого эффекта.

  Чтобы изменить эксклюзивный полноэкранный режим окна, используйте SDL_SetWindowFullscreenMode().

  В некоторых оконных системах этот запрос является асинхронным, и новый размер окна может не быть применен сразу после возврата этой function. Если требуется немедленное изменение, вызовите SDL_SyncWindow(), чтобы заблокировать его до тех пор, пока изменения не вступят в силу.

  При изменении размера окна будет генерироваться событие SDL_EVENT_WINDOW_RESIZED с новыми размерами окна. Обратите внимание, что новые размеры могут не соответствовать точному запрошенному размеру, поскольку некоторые оконные системы могут ограничивать размер окна в определенных сценариях (например, ограничивая размер области содержимого, чтобы он оставался в пределах пригодных для использования границ рабочего стола). Кроме того, поскольку это всего лишь запрос, он может быть отклонен оконной системой.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowSize
  са: SDL_SetWindowFullscreenMode
  са: SDL_SyncWindow

  </details>

  **Реализация C:** [SDL_video.c:3184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3184)

  Источник: [SDL_video.h:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1815) · [Адаптер LMX: ui.lm2:14769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14769) · [SDL_video.h:1850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1850) · [Адаптер LMX: ui.lm2:14769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14769)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9520de41834a2f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowSize](https://wiki.libsdl.org/SDL3/SDL_SetWindowSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-properties"></a>
## Параметры, заголовок и оформление

Свойства меняют подпись, ограничения и оформление существующего окна.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно для запроса флагов, заголовка, прозрачности, progress или surface. GetSystemTheme вызывается без аргументов. |
| `vsync` | Выходной интервал вертикальной синхронизации surface. |

- [`ui\window\EGL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15329)

  Получите поверхность EGL, связанную с окном.

  **Результат:** pointer EGLSurface, связанный с окном, или NULL в случае сбоя.

  **Форма вызова [`SDL_EGL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15329):**

  ```lm2
  ui\window\sdl\EGL_GetWindowSurface(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:5568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5568)

  Источник: [SDL_video.h:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3364) · [Адаптер LMX: ui.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15322) · [SDL_video.h:3375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3375) · [Адаптер LMX: ui.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15322)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a1b1b4ad2988a0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EGL_GetWindowSurface](https://wiki.libsdl.org/SDL3/SDL_EGL_GetWindowSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetSystemTheme`](../../docs/core_catalog/bindings/ui.lm2#L15205)

  Получить текущую системную тему.

  **Результат:** текущая системная тема: светлая, темная или неизвестная.

  **Форма вызова [`SDL_GetSystemTheme`](../../docs/core_catalog/bindings/ui.lm2#L15205):**

  ```lm2
  ui\window\sdl\GetSystemTheme()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-787)

  Источник: [SDL_video.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-606) · [Адаптер LMX: ui.lm2:15198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15198) · [SDL_video.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-615) · [Адаптер LMX: ui.lm2:15198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15198)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90e5604348a9e346).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSystemTheme](https://wiki.libsdl.org/SDL3/SDL_GetSystemTheme) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowFlags`](../../docs/core_catalog/bindings/ui.lm2#L15387)

  Получите flag окон.

  **Результат:** mask SDL_WindowFlags, связанная с `window`.

  **Форма вызова [`SDL_GetWindowFlags`](../../docs/core_catalog/bindings/ui.lm2#L15387):**

  ```lm2
  ui\window\sdl\GetWindowFlags(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateWindow
  са: SDL_HideWindow
  са: SDL_MaximizeWindow
  са: SDL_MinimizeWindow
  са: SDL_SetWindowFullscreen
  са: SDL_SetWindowMouseGrab
  са: SDL_SetWindowFillDocument
  са: SDL_ShowWindow

  </details>

  **Реализация C:** [SDL_video.c:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2925)

  Источник: [SDL_video.h:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1668) · [Адаптер LMX: ui.lm2:15380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15380) · [SDL_video.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1687) · [Адаптер LMX: ui.lm2:15380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15380)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8584ef9c2878d3fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowFlags](https://wiki.libsdl.org/SDL3/SDL_GetWindowFlags) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L15428)

  Получите непрозрачность окна.

  **Результат:** непрозрачность (0.0f — прозрачный, 1.0f — непрозрачный) или -1.0f в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L15428):**

  ```lm2
  ui\window\sdl\GetWindowOpacity(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если прозрачность не поддерживается на этой платформе, непрозрачность будет возвращена как 1.0f без ошибок.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowOpacity

  </details>

  **Реализация C:** [SDL_video.c:3820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3820)

  Источник: [SDL_video.h:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2707) · [Адаптер LMX: ui.lm2:15413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15413) · [SDL_video.h:2723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2723) · [Адаптер LMX: ui.lm2:15413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15413)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f8234fb42b6b755).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowOpacity](https://wiki.libsdl.org/SDL3/SDL_GetWindowOpacity) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L15365)

  Получите состояние индикатора выполнения для значка панели задач данного окна.

  **Результат:** состояние прогресса или `SDL_PROGRESS_STATE_INVALID` в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L15365):**

  ```lm2
  ui\window\sdl\GetWindowProgressState(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_video.c:4208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4208)

  Источник: [SDL_video.h:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2957) · [Адаптер LMX: ui.lm2:15357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15357) · [SDL_video.h:2968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2968) · [Адаптер LMX: ui.lm2:15357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15357)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_826320b2e9fe1c91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowProgressState](https://wiki.libsdl.org/SDL3/SDL_GetWindowProgressState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L15443)

  Получите значение индикатора выполнения для значка панели задач данного окна.

  **Результат:** значение прогресса в диапазоне [0.0f - 1.0f], или -1.0f в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L15443):**

  ```lm2
  ui\window\sdl\GetWindowProgressValue(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_video.c:4234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4234)

  Источник: [SDL_video.h:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2985) · [Адаптер LMX: ui.lm2:15413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15413) · [SDL_video.h:2996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2996) · [Адаптер LMX: ui.lm2:15413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15413)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcb5a97fd6a402fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowProgressValue](https://wiki.libsdl.org/SDL3/SDL_GetWindowProgressValue) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowProperties`](../../docs/core_catalog/bindings/ui.lm2#L15376)

  Получите свойства, связанные с окном.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowProperties`](../../docs/core_catalog/bindings/ui.lm2#L15376):**

  ```lm2
  ui\window\sdl\GetWindowProperties(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие свойства, доступные read-only, предоставляются SDL:

  - `SDL_PROP_WINDOW_SHAPE_POINTER`:  — поверхность, связанная с фигурным окном.
  - `SDL_PROP_WINDOW_HDR_ENABLED_BOOLEAN`: true, если окно имеет высоту HDR выше точки белого SDR. Это свойство может изменяться динамически при отправке SDL_EVENT_WINDOW_HDR_STATE_CHANGED.
  - `SDL_PROP_WINDOW_SDR_WHITE_LEVEL_FLOAT`: значение белого цвета SDR в цветовом пространстве SDL_COLORSPACE_SRGB_LINEAR. В Windows это соответствует уровню белого SDR в цветовом пространстве scRGB, а на платформах Apple это всегда 1.0 для контента EDR. Это свойство может изменяться динамически при отправке SDL_EVENT_WINDOW_HDR_STATE_CHANGED.
  - `SDL_PROP_WINDOW_HDR_HEADROOM_FLOAT`: дополнительный расширенный динамический диапазон, который может отображаться с помощью точки белого SDR. Если HDR не включен, это будет 1.0. Это свойство может изменяться динамически при отправке SDL_EVENT_WINDOW_HDR_STATE_CHANGED.

  На Android:

  - `SDL_PROP_WINDOW_ANDROID_WINDOW_POINTER`: ANativeWindow, связанный с окном.
  - `SDL_PROP_WINDOW_ANDROID_SURFACE_POINTER`: EGLSurface, связанный с окном.

  В iOS:

  - `SDL_PROP_WINDOW_UIKIT_WINDOW_POINTER`:  — `(__unsafe_unretained)` UIWindow, связанный с окном.
  - `SDL_PROP_WINDOW_UIKIT_METAL_VIEW_TAG_NUMBER`: тег NSInteger, связанный с металлическими видами в окне.
  - `SDL_PROP_WINDOW_UIKIT_OPENGL_FRAMEBUFFER_NUMBER`: object framebuffer представления OpenGL. Он должен быть привязан при рендеринге на экран с помощью OpenGL.
  - `SDL_PROP_WINDOW_UIKIT_OPENGL_RENDERBUFFER_NUMBER`: object буфера рендеринга представления OpenGL. Он должен быть связан при вызове SDL_GL_SwapWindow.
  - `SDL_PROP_WINDOW_UIKIT_OPENGL_RESOLVE_FRAMEBUFFER_NUMBER`: разрешающий framebuffer представления OpenGL, когда используется MSAA.

  В KMS/DRM:

  - `SDL_PROP_WINDOW_KMSDRM_DEVICE_INDEX_NUMBER`:  index устройства, связанный с окном (например, X в /dev/dri/cardX)
  - `SDL_PROP_WINDOW_KMSDRM_DRM_FD_NUMBER`: , DRM FD , связанный с окном).
  - `SDL_PROP_WINDOW_KMSDRM_GBM_DEVICE_POINTER`: устройство GBM, связанное с окном.

  В macOS:

  - `SDL_PROP_WINDOW_COCOA_WINDOW_POINTER`: `(__unsafe_unretained)` NSWindow, связанный с окном.
  - `SDL_PROP_WINDOW_COCOA_METAL_VIEW_TAG_NUMBER`: тег NSInteger, связанный с металлическими видами в окне.

  В OpenVR:

  - `SDL_PROP_WINDOW_OPENVR_OVERLAY_ID_NUMBER`: handle наложения OpenVR ID для связанного окна наложения.

  В Виванте:

  - `SDL_PROP_WINDOW_VIVANTE_DISPLAY_POINTER`: EGLNativeDisplayType, связанный с окном.
  - `SDL_PROP_WINDOW_VIVANTE_WINDOW_POINTER`: EGLNativeWindowType, связанный с окном.
  - `SDL_PROP_WINDOW_VIVANTE_SURFACE_POINTER`: EGLSurface, связанный с окном.

  В Windows:

  - `SDL_PROP_WINDOW_WIN32_HWND_POINTER`: HWND, связанный с окном.
  - `SDL_PROP_WINDOW_WIN32_HDC_POINTER`: HDC, связанный с окном.
  - `SDL_PROP_WINDOW_WIN32_INSTANCE_POINTER`: HINSTANCE, связанный с окном.

  На Вейланде:

  Примечание. object окна `xdg_*` не сохраняются внутри при вызовах отображения/скрытия окна. Они будут иметь значение NULL, если окно скрыто, и их необходимо запрашивать каждый раз, когда оно отображается.

  - `SDL_PROP_WINDOW_WAYLAND_DISPLAY_POINTER`: wl_display, связанный с окном.
  - `SDL_PROP_WINDOW_WAYLAND_SURFACE_POINTER`: wl_surface, связанный с окном.
  - `SDL_PROP_WINDOW_WAYLAND_VIEWPORT_POINTER`: wp_viewport, связанный с окном.
  - `SDL_PROP_WINDOW_WAYLAND_EGL_WINDOW_POINTER`: wl_egl_window, связанный с окном.
  - `SDL_PROP_WINDOW_WAYLAND_XDG_SURFACE_POINTER`: xdg_surface, связанный с окном.
  - `SDL_PROP_WINDOW_WAYLAND_XDG_TOPLEVEL_POINTER`: роль xdg_toplevel, связанная с окном.
  - 'SDL_PROP_WINDOW_WAYLAND_XDG_TOPLEVEL_EXPORT_HANDLE_STRING': handle экспорта, связанный с окном.
  - `SDL_PROP_WINDOW_WAYLAND_XDG_POPUP_POINTER`: роль xdg_popup, связанная с окном.
  - `SDL_PROP_WINDOW_WAYLAND_XDG_POSITIONER_POINTER`: xdg_positioner, связанный с окном, во всплывающем режиме.

  На X11:

  - `SDL_PROP_WINDOW_X11_DISPLAY_POINTER`:  дисплей X11, связанный с окном
  - `SDL_PROP_WINDOW_X11_SCREEN_NUMBER`: номер экрана, связанный с окном.
  - `SDL_PROP_WINDOW_X11_WINDOW_NUMBER`: окно X11, связанное с окном.

  Об Эмскриптене:

  - `SDL_PROP_WINDOW_EMSCRIPTEN_CANVAS_ID_STRING`: идентификатор, который будет иметь элемент холста.
  - `SDL_PROP_WINDOW_EMSCRIPTEN_KEYBOARD_ELEMENT_STRING`: элемент клавиатуры, который связывает события клавиатуры с этим окном.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2915)

  Источник: [SDL_video.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1501) · [Адаптер LMX: ui.lm2:15369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15369) · [SDL_video.h:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1628) · [Адаптер LMX: ui.lm2:15369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bef16e475916e914).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowProperties](https://wiki.libsdl.org/SDL3/SDL_GetWindowProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15549)

  Получите поверхность SDL, связанную с окном.

  **Результат:** поверхность, связанная с окном, или NULL в случае неисправности; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15549):**

  ```lm2
  ui\window\sdl\GetWindowSurface(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При необходимости будет создана новая поверхность с оптимальным format для окна. Эта поверхность освободится при разрушении окна. Не освобождайте эту поверхность.

  Эта поверхность станет недействительной, если размер окна будет изменен. После изменения размера окна эту function необходимо вызвать еще раз, чтобы вернуть действительную поверхность.

  Вы не можете комбинировать это с 3D или рендерингом API в этом окне.

  На эту function влияет `SDL_HINT_FRAMEBUFFER_ACCELERATION`.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroyWindowSurface
  са: SDL_WindowHasSurface
  са: SDL_UpdateWindowSurface
  са: SDL_UpdateWindowSurfaceRects

  </details>

  **Реализация C:** [SDL_video.c:3710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3710)

  Источник: [SDL_video.h:2408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2408) · [Адаптер LMX: ui.lm2:15542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15542) · [SDL_video.h:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2435) · [Адаптер LMX: ui.lm2:15542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27279b020fe1b8e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowSurface](https://wiki.libsdl.org/SDL3/SDL_GetWindowSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L15060)

  Получите VSync для поверхности окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L15060):**

  ```lm2
  ui\window\sdl\GetWindowSurfaceVSync(input_window input_vsync)
  ```

  <a id="worked-capi_8ebc3e4c6c462dd1"></a>
  **Пример на LMX · `SDL_GetWindowSurfaceVSync`**

  Сохраним ответ `GetWindowSurfaceVSync` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GetWindowSurfaceVSync(window vsync)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowSurfaceVSync

  </details>

  **Реализация C:** [SDL_video.c:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3740)

  Источник: [SDL_video.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2466) · [Адаптер LMX: ui.lm2:15050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15050) · [SDL_video.h:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2481) · [Адаптер LMX: ui.lm2:15050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15050)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ebc3e4c6c462dd1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowSurfaceVSync](https://wiki.libsdl.org/SDL3/SDL_GetWindowSurfaceVSync) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L15409)

  Получите заголовок окна.

  **Результат:** заголовок окна в format UTF-8  или "", если заголовка нет.

  **Форма вызова [`SDL_GetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L15409):**

  ```lm2
  ui\window\sdl\GetWindowTitle(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowTitle

  </details>

  **Реализация C:** [SDL_video.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2957)

  Источник: [SDL_video.h:1707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1707) · [Адаптер LMX: ui.lm2:15402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15402) · [SDL_video.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1720) · [Адаптер LMX: ui.lm2:15402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15402)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ad7fc5d66b525a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowTitle](https://wiki.libsdl.org/SDL3/SDL_GetWindowTitle) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `icon`, `shape`, `title` | Окно и новые заголовок, изображение значка или форма. Shape = NULL снимает заданную форму окна. |
| `opacity` | Непрозрачность от 0 — полностью прозрачного до 1 — непрозрачного окна. |
| `state`, `value` | SDL_ProgressState выбирает состояние системного индикатора задачи; value задаёт прогресс от 0 до 1. |
| `vsync` | Интервал вертикальной синхронизации surface: 0 отключает ожидание, 1 обновляет каждый цикл. |

- [`ui\window\SetWindowIcon`](../../docs/core_catalog/bindings/ui.lm2#L14968)

  Установите значок для окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowIcon`](../../docs/core_catalog/bindings/ui.lm2#L14968):**

  ```lm2
  ui\window\sdl\SetWindowIcon(input_window input_icon)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если этой function передается поверхность с альтернативными представлениями, добавленными с помощью SDL_AddSurfaceAlternateImage(), поверхность будет интерпретироваться как содержимое, которое будет использоваться для масштаба отображения 100%, а альтернативные представления будут использоваться для ситуаций с высоким значением DPI. Например, если исходная поверхность имеет размер 32x32, то на дисплее macOS 2x или масштабе дисплея 200% в Windows будет использоваться версия изображения 64x64, если она доступна.

  Если соответствующая версия изображения недоступна, ближайшее изображение большего размера будет уменьшено до соответствующего размера и использовано вместо него, если оно доступно. В противном случае ближайшее изображение меньшего размера будет увеличено и вместо него будет использовано.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddSurfaceAlternateImage

  </details>

  **Реализация C:** [SDL_video.c:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2964)

  Источник: [SDL_video.h:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1722) · [Адаптер LMX: ui.lm2:14959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14959) · [SDL_video.h:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1747) · [Адаптер LMX: ui.lm2:14959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14959)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44eebe73bcbbbac0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowIcon](https://wiki.libsdl.org/SDL3/SDL_SetWindowIcon) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L14690)

  Установите непрозрачность окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L14690):**

  ```lm2
  ui\window\sdl\SetWindowOpacity(input_window input_opacity)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `opacity` будет заключен внутри между 0.0f (прозрачный) и 1.0f (непрозрачный).

  Эта function также возвращает false, если установка непрозрачности не поддерживается.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowOpacity

  </details>

  **Реализация C:** [SDL_video.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3796)

  Источник: [SDL_video.h:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2686) · [Адаптер LMX: ui.lm2:14681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14681) · [SDL_video.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2705) · [Адаптер LMX: ui.lm2:14681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_891b9ba628659153).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowOpacity](https://wiki.libsdl.org/SDL3/SDL_SetWindowOpacity) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L14662)

  Устанавливает состояние индикатора выполнения для значка панели задач данного окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L14662):**

  ```lm2
  ui\window\sdl\SetWindowProgressState(input_window input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_video.c:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4188)

  Источник: [SDL_video.h:2942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2942) · [Адаптер LMX: ui.lm2:14653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14653) · [SDL_video.h:2955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2955) · [Адаптер LMX: ui.lm2:14653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14653)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc31e7632f2bc450).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowProgressState](https://wiki.libsdl.org/SDL3/SDL_SetWindowProgressState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L14704)

  Устанавливает значение индикатора выполнения для значка панели задач данного окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L14704):**

  ```lm2
  ui\window\sdl\SetWindowProgressValue(input_window input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_video.c:4216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4216)

  Источник: [SDL_video.h:2970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2970) · [Адаптер LMX: ui.lm2:14694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14694) · [SDL_video.h:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2983) · [Адаптер LMX: ui.lm2:14694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14694)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9350cb957ccaf223).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowProgressValue](https://wiki.libsdl.org/SDL3/SDL_SetWindowProgressValue) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowShape`](../../docs/core_catalog/bindings/ui.lm2#L14981)

  Установите форму прозрачного окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowShape`](../../docs/core_catalog/bindings/ui.lm2#L14981):**

  ```lm2
  ui\window\sdl\SetWindowShape(input_window input_shape)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это устанавливает альфа-канал прозрачного окна, и любые полностью прозрачные области также прозрачны для щелчков мыши. Если вы используете что-то помимо SDL рендеринга API, то вы несете ответственность за отрисовку альфа-канала окна, чтобы он соответствовал альфа-каналу формы, чтобы получить согласованные кросс-платформенные результаты.

  Фигура копируется внутри этой function, поэтому вы можете освободить ее впоследствии. Если ваша поверхность формы изменится, вам следует снова вызвать SDL_SetWindowShape(), чтобы обновить окно. Это дорогостоящая операция, поэтому ее следует проводить с осторожностью.

  Окно должно быть создано с flag SDL_WINDOW_TRANSPARENT.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6173)

  Источник: [SDL_video.h:2900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2900) · [Адаптер LMX: ui.lm2:14972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14972) · [SDL_video.h:2926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2926) · [Адаптер LMX: ui.lm2:14972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14972)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38c675e045efb8d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowShape](https://wiki.libsdl.org/SDL3/SDL_SetWindowShape) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L14734)

  Переключите VSync для поверхности окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L14734):**

  ```lm2
  ui\window\sdl\SetWindowSurfaceVSync(input_window input_vsync)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда создается поверхность окна, vsync по умолчанию имеет значение SDL_WINDOW_SURFACE_VSYNC_DISABLED.

  parameter `vsync` может быть 1 для синхронизации при каждом вертикальном обновлении, 2 для синхронизации при каждом втором вертикальном обновлении и т. д., SDL_WINDOW_SURFACE_VSYNC_ADAPTIVE для позднего разрыва подкачки (адаптивная vsync) или SDL_WINDOW_SURFACE_VSYNC_DISABLED для отключения. Не каждое значение поддерживается каждым драйвером, поэтому вам следует проверить return value, чтобы узнать, поддерживается ли запрошенный parameter.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowSurfaceVSync

  </details>

  **Реализация C:** [SDL_video.c:3730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3730)

  Источник: [SDL_video.h:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2437) · [Адаптер LMX: ui.lm2:14725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14725) · [SDL_video.h:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2461) · [Адаптер LMX: ui.lm2:14725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14725)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b964f5595c0ea8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowSurfaceVSync](https://wiki.libsdl.org/SDL3/SDL_SetWindowSurfaceVSync) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L14676)

  Установите заголовок окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L14676):**

  ```lm2
  ui\window\sdl\SetWindowTitle(input_window input_title)
  ```

  <a id="worked-capi_c88436d0a89c7f8c"></a>
  **Пример на LMX · `SDL_SetWindowTitle`**

  Сохраним ответ `SetWindowTitle` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\SetWindowTitle(window title)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ожидается, что эта string будет в кодировке UTF-8 encoding.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowTitle

  </details>

  **Реализация C:** [SDL_video.c:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2932)

  Источник: [SDL_video.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1689) · [Адаптер LMX: ui.lm2:14667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14667) · [SDL_video.h:1705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1705) · [Адаптер LMX: ui.lm2:14667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14667)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c88436d0a89c7f8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowTitle](https://wiki.libsdl.org/SDL3/SDL_SetWindowTitle) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window` | Окно с программным surface для обновления или проверки его наличия. |
| `rects`, `numrects` | Входной массив из numrects изменённых прямоугольников surface. |

- [`ui\window\UpdateWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15531)

  Скопируйте поверхность окна на экран.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_UpdateWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15531):**

  ```lm2
  ui\window\sdl\UpdateWindowSurface(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это function, которую вы используете для отражения любых изменений поверхности на экране.

  Эта function эквивалентна SDL 1.2 API SDL_Flip()..

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowSurface
  са: SDL_UpdateWindowSurfaceRects

  </details>

  **Реализация C:** [SDL_video.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3750)

  Источник: [SDL_video.h:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2483) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2502) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a3a37802ea5bbb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateWindowSurface](https://wiki.libsdl.org/SDL3/SDL_UpdateWindowSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/ui.lm2#L15029)

  Копирование участков поверхности окна на экран.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/ui.lm2#L15029):**

  ```lm2
  ui\window\sdl\UpdateWindowSurfaceRects(input_window input_rects input_numrects)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это function, которую вы используете для отражения изменений частей поверхности на экране.

  Эта function эквивалентна SDL 1.2 API SDL_UpdateRects().

  . Обратите внимание, что эта function будет обновлять _at least_ указанные прямоугольники, но это предназначено только для оптимизации; на практике это может обновить большую часть экрана (или весь экран!), в зависимости от того, какой method SDL использует для отправки пикселей в систему.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowSurface
  са: SDL_UpdateWindowSurface

  </details>

  **Реализация C:** [SDL_video.c:3763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3763)

  Источник: [SDL_video.h:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2504) · [Адаптер LMX: ui.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15017) · [SDL_video.h:2531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2531) · [Адаптер LMX: ui.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15017)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66b7a3606367d4e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateWindowSurfaceRects](https://wiki.libsdl.org/SDL3/SDL_UpdateWindowSurfaceRects) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\WindowHasSurface`](../../docs/core_catalog/bindings/ui.lm2#L15538)

  Возвращает значение, имеет ли окно связанную с ним поверхность.

  **Результат:** true, если с окном связана поверхность, или false в противном случае.

  **Форма вызова [`SDL_WindowHasSurface`](../../docs/core_catalog/bindings/ui.lm2#L15538):**

  ```lm2
  ui\window\sdl\WindowHasSurface(input_window)
  ```

  <a id="worked-capi_4b42b46f466d7ec0"></a>
  **Пример на LMX · `SDL_WindowHasSurface`**

  Сохраним ответ `WindowHasSurface` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\WindowHasSurface(window)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowSurface

  </details>

  **Реализация C:** [SDL_video.c:3703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3703)

  Источник: [SDL_video.h:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2393) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2406) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b42b46f466d7ec0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WindowHasSurface](https://wiki.libsdl.org/SDL3/SDL_WindowHasSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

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

- [`ui\window\DisableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15235)

  Предотвратите погасание экрана с помощью заставки.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_DisableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15235):**

  ```lm2
  ui\window\sdl\DisableScreenSaver()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы отключите заставку, она автоматически включится снова при выходе из SDL.

  По умолчанию заставка отключена, но это можно изменить с помощью SDL_HINT_VIDEO_ALLOW_SCREENSAVER.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_EnableScreenSaver
  са: SDL_ScreenSaverEnabled

  </details>

  **Реализация C:** [SDL_video.c:4656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4656)

  Источник: [SDL_video.h:3054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3054) · [Адаптер LMX: ui.lm2:15228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15228) · [SDL_video.h:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3073) · [Адаптер LMX: ui.lm2:15228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15228)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f7e30298aff23c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DisableScreenSaver](https://wiki.libsdl.org/SDL3/SDL_DisableScreenSaver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/ui.lm2#L14558)

  Устанавливает callback для определения пользовательских array EGLAttrib для инициализации EGL.

  **Форма вызова [`SDL_EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/ui.lm2#L14558):**

  ```lm2
  ui\window\sdl\EGL_SetAttributeCallbacks(input_platformAttribCallback input_surfaceAttribCallback input_contextAttribCallback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ненужные callback можно установить на NULL.

  Примечание. Эти pointer callback будут сброшены после SDL_GL_ResetAttributes.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:4951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4951)

  Источник: [SDL_video.h:3377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3377) · [Адаптер LMX: ui.lm2:14544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14544) · [SDL_video.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3397) · [Адаптер LMX: ui.lm2:14544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14544)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_609bf7c5e3fe44b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EGL_SetAttributeCallbacks](https://wiki.libsdl.org/SDL3/SDL_EGL_SetAttributeCallbacks) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\EnableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15242)

  Разрешить закрытие экрана с помощью заставки.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_EnableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15242):**

  ```lm2
  ui\window\sdl\EnableScreenSaver()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DisableScreenSaver
  са: SDL_ScreenSaverEnabled

  </details>

  **Реализация C:** [SDL_video.c:4640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4640)

  Источник: [SDL_video.h:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3039) · [Адаптер LMX: ui.lm2:15228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15228) · [SDL_video.h:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3052) · [Адаптер LMX: ui.lm2:15228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15228)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58bc677efcf4c2a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EnableScreenSaver](https://wiki.libsdl.org/SDL3/SDL_EnableScreenSaver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_SetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14572)

  Установите атрибут окна OpenGL перед созданием окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_SetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14572):**

  ```lm2
  ui\window\sdl\GL_SetAttribute(input_attr input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает атрибут OpenGL `attr` в `value`. Запрошенные атрибуты должны быть установлены перед созданием окна OpenGL. Вам следует использовать SDL_GL_GetAttribute() для проверки значений после создания context OpenGL, поскольку полученные значения могут отличаться от запрошенных.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_CreateContext
  са: SDL_GL_GetAttribute
  са: SDL_GL_ResetAttributes

  </details>

  **Реализация C:** [SDL_video.c:5026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5026)

  Источник: [SDL_video.h:3225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3225) · [Адаптер LMX: ui.lm2:14563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14563) · [SDL_video.h:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3246) · [Адаптер LMX: ui.lm2:14563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ded2a9d2bd1e1228).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_SetAttribute](https://wiki.libsdl.org/SDL3/SDL_GL_SetAttribute) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_SetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L14479)

  Установите интервал замены для текущего context OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_SetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L14479):**

  ```lm2
  ui\window\sdl\GL_SetSwapInterval(input_interval)
  ```

  <a id="worked-capi_0b81c4a5c435e9ca"></a>
  **Пример на LMX · `SDL_GL_SetSwapInterval`**

  Запросим смену кадра при каждом вертикальном обновлении экрана.

  ```lm2
  int: interval := 1
  native_bool: accepted := ui\window\sdl\GL_SetSwapInterval(interval)
  ```

  Если драйвер отклонит запрос, `accepted` будет ложным.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Некоторые системы позволяют указать -1 для интервала, чтобы включить адаптивную вертикальную синхронизацию. Адаптивная вертикальная синхронизация работает так же, как и вертикальная синхронизация, но если вы уже пропустили вертикальную обратную трассировку для данного frame, она немедленно меняет местами buffer, что может меньше раздражать пользователя во время случайных падений частоты frame. Если приложение запрашивает адаптивную vsync, а система ее не поддерживает, эта function завершится ошибкой и вернет false. В таком случае вам, вероятно, следует повторить вызов с помощью 1 в течение заданного интервала.

  Адаптивная вертикальная синхронизация реализована для некоторых драйверов glX с GLX_EXT_swap_control_tear и для некоторых драйверов Windows с WGL_EXT_swap_control_tear.

  Подробнее читайте на вики Хроноса:
  https://www.khronos.org/opengl/wiki/Swap_Interval#Adaptive_Vsync

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_GetSwapInterval

  </details>

  **Реализация C:** [SDL_video.c:5589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5589)

  Источник: [SDL_video.h:3401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3401) · [Адаптер LMX: ui.lm2:14471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14471) · [SDL_video.h:3430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3430) · [Адаптер LMX: ui.lm2:14471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b81c4a5c435e9ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_SetSwapInterval](https://wiki.libsdl.org/SDL3/SDL_GL_SetSwapInterval) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\ScreenSaverEnabled`](../../docs/core_catalog/bindings/ui.lm2#L15249)

  Проверьте, включена ли в данный момент заставка.

  **Результат:** true, если заставка включена, false, если она отключена.

  **Форма вызова [`SDL_ScreenSaverEnabled`](../../docs/core_catalog/bindings/ui.lm2#L15249):**

  ```lm2
  ui\window\sdl\ScreenSaverEnabled()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию заставка отключена.

  Значение по умолчанию также можно изменить с помощью `SDL_HINT_VIDEO_ALLOW_SCREENSAVER`.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DisableScreenSaver
  са: SDL_EnableScreenSaver

  </details>

  **Реализация C:** [SDL_video.c:4632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4632)

  Источник: [SDL_video.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3021) · [Адаптер LMX: ui.lm2:15228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15228) · [SDL_video.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3037) · [Адаптер LMX: ui.lm2:15228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15228)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11554770d5bea874).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ScreenSaverEnabled](https://wiki.libsdl.org/SDL3/SDL_ScreenSaverEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/ui.lm2#L14927)

  Установите окно так, чтобы оно всегда было выше других.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/ui.lm2#L14927):**

  ```lm2
  ui\window\sdl\SetWindowAlwaysOnTop(input_window input_on_top)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это добавит или удалит flag окна `SDL_WINDOW_ALWAYS_ON_TOP`. Это выведет окно на передний план и сохранит его над остальными.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowFlags

  </details>

  **Реализация C:** [SDL_video.c:3161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3161)

  Источник: [SDL_video.h:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2135) · [Адаптер LMX: ui.lm2:14918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14918) · [SDL_video.h:2152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2152) · [Адаптер LMX: ui.lm2:14918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14918)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8002cd5e2b4fe0c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowAlwaysOnTop](https://wiki.libsdl.org/SDL3/SDL_SetWindowAlwaysOnTop) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowFillDocument`](../../docs/core_catalog/bindings/ui.lm2#L14854)

  Установите окно для заполнения текущего пространства документа (только Emscripten).

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowFillDocument`](../../docs/core_catalog/bindings/ui.lm2#L14854):**

  ```lm2
  ui\window\sdl\SetWindowFillDocument(input_window input_fill)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это добавит или удалит flag окна `SDL_WINDOW_FILL_DOCUMENT`.

  В настоящее время этот flag применяется только к цели Emscripten.

  Если этот параметр включен, элемент холста заполняет весь документ. События изменения размера будут генерироваться при изменении размера окна браузера, поскольку при этом также будет регулироваться размер холста. Холст будет закрывать все остальное на странице, включая любые элементы управления, предоставленные Emscripten в сгенерированном файле HTML (фактически, любые элементы на странице, не являющиеся холстом, будут перемещены в скрытый элемент `div`).

  Часто это желательно для браузерной игры, но это означает, что некоторые вещи, которые мы ожидаем от окна SDL на других платформах, могут работать не так, как ожидалось, например минимальные размеры окна и соотношения сторон.

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_GetWindowFlags

  </details>

  **Реализация C:** [SDL_video.c:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3948)

  Источник: [SDL_video.h:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2154) · [Адаптер LMX: ui.lm2:14845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14845) · [SDL_video.h:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2183) · [Адаптер LMX: ui.lm2:14845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14845)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_104edc2e65daf1c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowFillDocument](https://wiki.libsdl.org/SDL3/SDL_SetWindowFillDocument) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowHitTest`](../../docs/core_catalog/bindings/ui.lm2#L14648)

  Обеспечьте callback, который определяет, имеет ли область окна специальные свойства.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowHitTest`](../../docs/core_catalog/bindings/ui.lm2#L14648):**

  ```lm2
  ui\window\sdl\SetWindowHitTest(input_window input_callback input_callback_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно окна перетаскиваются и изменяются с помощью украшений, предоставляемых системным оконным менеджером (строка заголовка, границы и т. д.), но для некоторых приложений имеет смысл перетаскивать их откуда-то еще внутри самого окна; например, у кого-то может быть окно без полей, которое можно перетаскивать из любой части или имитировать собственную строку заголовка и т. д.

  Эта function позволяет приложению предоставлять callback, который обозначает части данного окна как особые. Этот callback запускается во время обработки событий, если нам нужно указать OS обработать определенную область окна особым образом; использование этого callback известно как "hit testing.".

  Ввод данных с помощью мыши может не передаваться в ваше приложение, если он находится в специальной области; OS часто применяет эти входные данные для перемещения окна или изменения размера окна, а не доставляет их в приложение.

  Указание NULL для callback отключает проверку попадания. По умолчанию проверка нажатия отключена.

  Платформы, которые не поддерживают эту function, безоговорочно вернут false, даже если вы пытаетесь отключить проверку попадания.

  Ваш callback может сработать в любой момент, и его запуск не указывает на какое-либо конкретное поведение (например, в Windows это, безусловно, может сработать, когда OS решает, перетаскивать ли ваше окно, но он срабатывает и по множеству других причин, некоторые из которых не связаны ни с чем, что вас, вероятно, волнует _и когда мышь на самом деле не в том месте, это testing_). Поскольку это может сработать в любой момент, вам следует постараться, чтобы callback был эффективным, лишенным выделений и т. д.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6159)

  Источник: [SDL_video.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2856) · [Адаптер LMX: ui.lm2:14637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14637) · [SDL_video.h:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2898) · [Адаптер LMX: ui.lm2:14637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14637)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d1177b1ff1001b4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowHitTest](https://wiki.libsdl.org/SDL3/SDL_SetWindowHitTest) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15012)

  Ограничивает курсор указанной областью окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15012):**

  ```lm2
  ui\window\sdl\SetWindowMouseRect(input_window input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта функция НЕ захватывает курсор. Она только задаёт область, которой ограничено перемещение курсора, когда окно имеет фокус мыши.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowMouseRect
  са: SDL_GetWindowMouseGrab
  са: SDL_SetWindowMouseGrab

  </details>

  **Реализация C:** [SDL_video.c:4102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4102)

  Источник: [SDL_video.h:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2647) · [Адаптер LMX: ui.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15002) · [SDL_video.h:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2667) · [Адаптер LMX: ui.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15002)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4bb81d29e0a1ca4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetWindowMouseRect](https://wiki.libsdl.org/SDL3/SDL_SetWindowMouseRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `proc` | Имя функции OpenGL/EGL, адрес которой запрашивается. |
| `attr`, `value`, `interval` | GetAttribute записывает значение выбранного attr через value; GetSwapInterval записывает интервал обмена через interval. |
| `index`, `id`, `window` | Index выбирает видеодрайвер; id — SDL_WindowID для поиска окна. Window выбирает окно для остальных запросов. |
| `size`, `rect`, `count` | ICCProfile записывает длину возвращённого профиля в байтах через size. SafeArea заполняет rect, GetWindows — число окон через count. |

- [`ui\window\EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/ui.lm2#L15175)

  Получите текущую активную конфигурацию EGL.

  **Результат:** текущая активная конфигурация EGL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/ui.lm2#L15175):**

  ```lm2
  ui\window\sdl\EGL_GetCurrentConfig()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:5550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5550)

  Источник: [SDL_video.h:3352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3352) · [Адаптер LMX: ui.lm2:15168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15168) · [SDL_video.h:3362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3362) · [Адаптер LMX: ui.lm2:15168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15168)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c6d1553b07caaba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EGL_GetCurrentConfig](https://wiki.libsdl.org/SDL3/SDL_EGL_GetCurrentConfig) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\EGL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14447)

  Получите библиотечную function EGL по имени.

  **Результат:** pointer на именованную function EGL. Возвращенный pointer должен быть приведен к соответствующей signature function.

  **Форма вызова [`SDL_EGL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14447):**

  ```lm2
  ui\window\sdl\EGL_GetProcAddress(input_proc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если загружена библиотека EGL, эта function позволяет приложениям получать точки входа для function EGL. Это полезно предоставить loader расширений EGL API and.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_EGL_GetCurrentDisplay

  </details>

  **Реализация C:** [SDL_video.c:4780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4780)

  Источник: [SDL_video.h:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3160) · [Адаптер LMX: ui.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14439) · [SDL_video.h:3177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3177) · [Адаптер LMX: ui.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14439)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8628d86f9a1f5105).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EGL_GetProcAddress](https://wiki.libsdl.org/SDL3/SDL_EGL_GetProcAddress) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14586)

  Получите фактическое значение атрибута из текущего context.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_GetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14586):**

  ```lm2
  ui\window\sdl\GL_GetAttribute(input_attr input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_ResetAttributes
  са: SDL_GL_SetAttribute

  </details>

  **Реализация C:** [SDL_video.c:5144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5144)

  Источник: [SDL_video.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3248) · [Адаптер LMX: ui.lm2:14577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14577) · [SDL_video.h:3264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3264) · [Адаптер LMX: ui.lm2:14577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14577)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90a4b122207659ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_GetAttribute](https://wiki.libsdl.org/SDL3/SDL_GL_GetAttribute) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetCurrentContext`](../../docs/core_catalog/bindings/ui.lm2#L15195)

  Получите текущий активный context OpenGL.

  **Результат:** текущий активный context OpenGL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GL_GetCurrentContext`](../../docs/core_catalog/bindings/ui.lm2#L15195):**

  ```lm2
  ui\window\sdl\GL_GetCurrentContext()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_MakeCurrent

  </details>

  **Реализация C:** [SDL_video.c:5523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5523)

  Источник: [SDL_video.h:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3326) · [Адаптер LMX: ui.lm2:15188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15188) · [SDL_video.h:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3338) · [Адаптер LMX: ui.lm2:15188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15188)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0169c8e48f0b40a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_GetCurrentContext](https://wiki.libsdl.org/SDL3/SDL_GL_GetCurrentContext) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetCurrentWindow`](../../docs/core_catalog/bindings/ui.lm2#L15260)

  Получите текущее активное окно OpenGL.

  **Результат:** текущее активное окно OpenGL в случае успеха или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GL_GetCurrentWindow`](../../docs/core_catalog/bindings/ui.lm2#L15260):**

  ```lm2
  ui\window\sdl\GL_GetCurrentWindow()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:5514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5514)

  Источник: [SDL_video.h:3314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3314) · [Адаптер LMX: ui.lm2:15252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15252) · [SDL_video.h:3324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3324) · [Адаптер LMX: ui.lm2:15252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce73d5d4f9e35ceb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_GetCurrentWindow](https://wiki.libsdl.org/SDL3/SDL_GL_GetCurrentWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14455)

  Получите function OpenGL по имени.

  **Результат:** pointer на именованную function OpenGL. Возвращенный pointer должен быть приведен к соответствующей signature function.

  **Форма вызова [`SDL_GL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14455):**

  ```lm2
  ui\window\sdl\GL_GetProcAddress(input_proc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если библиотека GL загружается во время выполнения с помощью SDL_GL_LoadLibrary(), то все function GL должны быть получены таким образом. Обычно это используется для получения pointer function на расширения OpenGL.

  Есть некоторые особенности поиска function OpenGL, которые требуют от приложения особого внимания. Однако если вы кодируете внимательно, вы можете справиться с этими особенностями без какого-либо кода, специфичного для платформы:

  - В Windows pointer function зависят от текущего context GL; это означает, что вам необходимо создать context GL и сделать его текущим перед вызовом SDL_GL_GetProcAddress(). Если вы воссоздаете свой context или создаете второй context, вы должны предположить, что любые существующие pointer function недопустимы для использования с ним. Это (на данный момент) ограничение, специфичное для Windows, и на практике многие драйверы не страдают от этого ограничения, но документально подтверждено, что именно так работает wgl API, и вам следует ожидать сбоев, если вы не соблюдаете его. Храните копии pointer function, которые появляются и исчезают в зависимости от продолжительности жизни context.
  - В X11 pointer function, возвращаемые этой function, действительны для любого context и могут быть просмотрены даже до того, как context вообще будет создан.
  Это означает, что, по крайней мере, для некоторых распространенных реализаций OpenGL, если вы ищете несуществующую function, вы получите результат, отличный от NULL, который можно безопасно вызывать по _NOT_. Вы всегда должны убедиться, что function действительно доступна для данного context GL, прежде чем вызывать ее, проверив наличие соответствующего расширения с помощью SDL_GL_ExtensionSupported() или проверив, что используемая вами версия OpenGL предлагает эту function в качестве основной функциональности.
  - Некоторые драйверы OpenGL на всех платформах *будут* возвращать NULL, если function не поддерживается, но вы не можете рассчитывать на такое поведение. Проверьте, какие расширения вы используете, и если вы все равно получите NULL, действуйте так, как будто это
  расширение было недоступно. Вероятно, это ошибка в драйвере, но вы в любом случае можете создать защитный код для этого сценария.
  - Только потому, что вы используете Linux/Unix, не думайте, что вы будете использовать X11.
  Серверы отображения следующего поколения ждут, чтобы заменить его, и могут или не могут давать такие же обещания в отношении pointer function.
  — pointer function OpenGL должны быть объявлены `APIENTRY`, как в примере кода. Это обеспечит соблюдение надлежащего calling convention на платформах, где это имеет значение (Win32), тем самым избегая повреждения stack.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_ExtensionSupported
  са: SDL_GL_LoadLibrary
  са: SDL_GL_UnloadLibrary

  </details>

  **Реализация C:** [SDL_video.c:4759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4759)

  Источник: [SDL_video.h:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3105) · [Адаптер LMX: ui.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14439) · [SDL_video.h:3158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3158) · [Адаптер LMX: ui.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14439)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3c4f5754bc13823).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_GetProcAddress](https://wiki.libsdl.org/SDL3/SDL_GL_GetProcAddress) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L15644)

  Получите интервал подкачки для текущего context OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_GetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L15644):**

  ```lm2
  ui\window\sdl\GL_GetSwapInterval(input_interval)
  ```

  <a id="worked-capi_5b1d698fc2d70a54"></a>
  **Пример на LMX · `SDL_GL_GetSwapInterval`**

  Сохраним ответ `GL_GetSwapInterval` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GL_GetSwapInterval(interval)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если система не может определить интервал подкачки или нет допустимого текущего context, эта function установит для *interval значение 0 в качестве безопасного значения по умолчанию.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_SetSwapInterval

  </details>

  **Реализация C:** [SDL_video.c:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5602)

  Источник: [SDL_video.h:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3432) · [Адаптер LMX: ui.lm2:15635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15635) · [SDL_video.h:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3451) · [Адаптер LMX: ui.lm2:15635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15635)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b1d698fc2d70a54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_GetSwapInterval](https://wiki.libsdl.org/SDL3/SDL_GL_GetSwapInterval) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetCurrentVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L15215)

  Получите имя инициализированного в данный момент видеодрайвера.

  **Результат:** имя текущего видеодрайвера или NULL, если драйвер не был инициализирован.

  **Форма вызова [`SDL_GetCurrentVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L15215):**

  ```lm2
  ui\window\sdl\GetCurrentVideoDriver()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имена драйверов — это простые идентификаторы с низким ASCII, например "cocoa",
  "x11"  или "windows". Они никогда не содержат символов Юникода и не являются именами собственными.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumVideoDrivers
  са: SDL_GetVideoDriver

  </details>

  **Реализация C:** [SDL_video.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-760)

  Источник: [SDL_video.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-587) · [Адаптер LMX: ui.lm2:15208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15208) · [SDL_video.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-604) · [Адаптер LMX: ui.lm2:15208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15208)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36829273fa2d2295).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCurrentVideoDriver](https://wiki.libsdl.org/SDL3/SDL_GetCurrentVideoDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetNumVideoDrivers`](../../docs/core_catalog/bindings/ui.lm2#L15225)

  Получите количество видеодрайверов, скомпилированных в SDL.

  **Результат:** количество встроенных видеодрайверов.

  **Форма вызова [`SDL_GetNumVideoDrivers`](../../docs/core_catalog/bindings/ui.lm2#L15225):**

  ```lm2
  ui\window\sdl\GetNumVideoDrivers()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetVideoDriver

  </details>

  **Реализация C:** [SDL_video.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-577)

  Источник: [SDL_video.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-552) · [Адаптер LMX: ui.lm2:15218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15218) · [SDL_video.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-563) · [Адаптер LMX: ui.lm2:15218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15218)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5fc7f2d9f847bd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumVideoDrivers](https://wiki.libsdl.org/SDL3/SDL_GetNumVideoDrivers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L14467)

  Получите имя встроенного видеодрайвера.

  **Результат:** имя видеодрайвера с заданным **index** или NULL, если index выходит за пределы.

  **Форма вызова [`SDL_GetVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L14467):**

  ```lm2
  ui\window\sdl\GetVideoDriver(input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Видеодрайверы представлены в том порядке, в котором они обычно проверяются при инициализации.

  Имена драйверов — это простые идентификаторы с низким ASCII, например "cocoa",
  "x11"  или "windows". Они никогда не содержат символов Юникода и не являются именами собственными.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumVideoDrivers

  </details>

  **Реализация C:** [SDL_video.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-605)

  Источник: [SDL_video.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-565) · [Адаптер LMX: ui.lm2:14460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14460) · [SDL_video.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-585) · [Адаптер LMX: ui.lm2:14460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84f28b5566501b4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetVideoDriver](https://wiki.libsdl.org/SDL3/SDL_GetVideoDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowFromID`](../../docs/core_catalog/bindings/ui.lm2#L14412)

  Получите окно из сохраненного ID.

  **Результат:** окно, связанное с `id` или NULL, если оно не существует; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowFromID`](../../docs/core_catalog/bindings/ui.lm2#L14412):**

  ```lm2
  ui\window\sdl\GetWindowFromID(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Числовой ID — это то, на что ссылается SDL_WindowEvent, и он необходим для сопоставления этих событий с конкретными object SDL_Window.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowID

  </details>

  **Реализация C:** [SDL_video.c:2889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2889)

  Источник: [SDL_video.h:1468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1468) · [Адаптер LMX: ui.lm2:14405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14405) · [SDL_video.h:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1484) · [Адаптер LMX: ui.lm2:14405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14405)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d24cf13e5e7c14b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowFromID](https://wiki.libsdl.org/SDL3/SDL_GetWindowFromID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowICCProfile`](../../docs/core_catalog/bindings/ui.lm2#L15153)

  Получите необработанные данные профиля ICC для экрана, на котором в данный момент открыто окно.

  **Результат:** необработанные данные профиля ICC в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetWindowICCProfile`](../../docs/core_catalog/bindings/ui.lm2#L15153):**

  ```lm2
  ui\window\sdl\GetWindowICCProfile(input_window input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2187)

  Источник: [SDL_video.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1052) · [Адаптер LMX: ui.lm2:15143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15143) · [SDL_video.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1065) · [Адаптер LMX: ui.lm2:15143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15143)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_877ea54c41c6826c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowICCProfile](https://wiki.libsdl.org/SDL3/SDL_GetWindowICCProfile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowID`](../../docs/core_catalog/bindings/ui.lm2#L15398)

  Получите числовой ID окна.

  **Результат:** ID окна в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetWindowID`](../../docs/core_catalog/bindings/ui.lm2#L15398):**

  ```lm2
  ui\window\sdl\GetWindowID(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Числовой ID — это то, на что ссылается SDL_WindowEvent, и он необходим для сопоставления этих событий с конкретными object SDL_Window.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetWindowFromID

  </details>

  **Реализация C:** [SDL_video.c:2882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2882)

  Источник: [SDL_video.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1450) · [Адаптер LMX: ui.lm2:15391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15391) · [SDL_video.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1466) · [Адаптер LMX: ui.lm2:15391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b663f1d6ea172c94).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowID](https://wiki.libsdl.org/SDL3/SDL_GetWindowID) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15571)

  Получите прямоугольник ограничения мыши окна.

  **Результат:** pointer на прямоугольник ограничения мыши окна или NULL, если его нет.

  **Форма вызова [`SDL_GetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15571):**

  ```lm2
  ui\window\sdl\GetWindowMouseRect(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowMouseRect
  са: SDL_GetWindowMouseGrab
  са: SDL_SetWindowMouseGrab

  </details>

  **Реализация C:** [SDL_video.c:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4123)

  Источник: [SDL_video.h:2669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2669) · [Адаптер LMX: ui.lm2:15564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15564) · [SDL_video.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2684) · [Адаптер LMX: ui.lm2:15564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15564)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02f0415607aac07e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowMouseRect](https://wiki.libsdl.org/SDL3/SDL_GetWindowMouseRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSafeArea`](../../docs/core_catalog/bindings/ui.lm2#L14954)

  Найдите безопасную зону для этого окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetWindowSafeArea`](../../docs/core_catalog/bindings/ui.lm2#L14954):**

  ```lm2
  ui\window\sdl\GetWindowSafeArea(input_window input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На некоторых устройствах части экрана частично затемнены или неинтерактивны, возможно, из-за экранных элементов управления, изогнутых краев, выемок для камеры, переразвертки TV и т. д. Эта function определяет область окна, в которой безопасно размещать интерактивный контент. Вам следует продолжить рендеринг остальной части окна, но оно не должно содержать визуально важного или интерактивного содержимого.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4364)

  Источник: [SDL_video.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1876) · [Адаптер LMX: ui.lm2:14945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14945) · [SDL_video.h:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1896) · [Адаптер LMX: ui.lm2:14945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14945)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6348dcd7e8ad8df5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindowSafeArea](https://wiki.libsdl.org/SDL3/SDL_GetWindowSafeArea) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindows`](../../docs/core_catalog/bindings/ui.lm2#L15631)

  Получите список допустимых окон.

  **Результат:** завершенный array pointer NULL SDL_Window или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetWindows`](../../docs/core_catalog/bindings/ui.lm2#L15631):**

  ```lm2
  ui\window\sdl\GetWindows(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-2243)

  Источник: [SDL_video.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1081) · [Адаптер LMX: ui.lm2:15623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15623) · [SDL_video.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-1095) · [Адаптер LMX: ui.lm2:15623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15623)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_501185f51fde4e7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetWindows](https://wiki.libsdl.org/SDL3/SDL_GetWindows) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `window`, `context` | Window — окно для обмена buffers, синхронизации или уведомления. MakeCurrent связывает окно с переданным OpenGL context. |
| `operation` | SDL_FlashOperation выбирает, как привлекать внимание к окну. |
| `extension`, `path` | Extension — проверяемое имя расширения OpenGL; path — библиотека для загрузки, NULL выбирает системную. |

- [`ui\window\FlashWindow`](../../docs/core_catalog/bindings/ui.lm2#L14618)

  Запросите окно, чтобы привлечь внимание пользователя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_FlashWindow`](../../docs/core_catalog/bindings/ui.lm2#L14618):**

  ```lm2
  ui\window\sdl\FlashWindow(input_window input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4176)

  Источник: [SDL_video.h:2928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2928) · [Адаптер LMX: ui.lm2:14609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14609) · [SDL_video.h:2940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2940) · [Адаптер LMX: ui.lm2:14609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12e29b306a54150f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FlashWindow](https://wiki.libsdl.org/SDL3/SDL_FlashWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_ExtensionSupported`](../../docs/core_catalog/bindings/ui.lm2#L14424)

  Проверьте, поддерживается ли расширение OpenGL для текущего context.

  **Результат:** true, если расширение поддерживается, в противном случае — false.

  **Форма вызова [`SDL_GL_ExtensionSupported`](../../docs/core_catalog/bindings/ui.lm2#L14424):**

  ```lm2
  ui\window\sdl\GL_ExtensionSupported(input_extension)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function работает с текущим context GL; вы должны были создать context, и он должен быть текущим перед вызовом этой function. Не предполагайте, что все создаваемые вами context будут иметь один и тот же набор доступных расширений или что воссоздание существующего context снова предложит одни и те же расширения.

  Хотя это, вероятно, и не требует больших затрат, эта function не является операцией O(1). Проверьте расширения, которые вас интересуют, после создания context GL и сохраните эту информацию где-нибудь вместо того, чтобы вызывать function каждый раз, когда вам нужно знать.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:4835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4835)

  Источник: [SDL_video.h:3190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3190) · [Адаптер LMX: ui.lm2:14417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14417) · [SDL_video.h:3211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3211) · [Адаптер LMX: ui.lm2:14417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14417)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_becfacc3e4b47719).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_ExtensionSupported](https://wiki.libsdl.org/SDL3/SDL_GL_ExtensionSupported) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_LoadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L14435)

  Динамически загружать библиотеку OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_LoadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L14435):**

  ```lm2
  ui\window\sdl\GL_LoadLibrary(input_path)
  ```

  <a id="worked-capi_bee34dcccf7ecdf6"></a>
  **Пример на LMX · `SDL_GL_LoadLibrary`**

  Сохраним ответ `GL_LoadLibrary` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GL_LoadLibrary(path)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это следует сделать после инициализации видеодрайвера, но до создания окон OpenGL. Если библиотека OpenGL не загружена, библиотека по умолчанию будет загружена при создании первого окна OpenGL.

  Если вы сделаете это, вам нужно будет получить все function GL, используемые в вашей программе, из динамической библиотеки с помощью SDL_GL_GetProcAddress().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_GetProcAddress
  са: SDL_GL_UnloadLibrary

  </details>

  **Реализация C:** [SDL_video.c:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4731)

  Источник: [SDL_video.h:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3081) · [Адаптер LMX: ui.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14428) · [SDL_video.h:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3103) · [Адаптер LMX: ui.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14428)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bee34dcccf7ecdf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_LoadLibrary](https://wiki.libsdl.org/SDL3/SDL_GL_LoadLibrary) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_MakeCurrent`](../../docs/core_catalog/bindings/ui.lm2#L14632)

  Настройте context OpenGL для рендеринга в окно OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_MakeCurrent`](../../docs/core_catalog/bindings/ui.lm2#L14632):**

  ```lm2
  ui\window\sdl\GL_MakeCurrent(input_window input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  context должен быть создан с совместимым окном.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_CreateContext

  </details>

  **Реализация C:** [SDL_video.c:5478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5478)

  Источник: [SDL_video.h:3296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3296) · [Адаптер LMX: ui.lm2:14623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14623) · [SDL_video.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3312) · [Адаптер LMX: ui.lm2:14623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14623)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a0e855ab20ac364).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_MakeCurrent](https://wiki.libsdl.org/SDL3/SDL_GL_MakeCurrent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_SwapWindow`](../../docs/core_catalog/bindings/ui.lm2#L15461)

  Обновите окно с помощью рендеринга OpenGL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GL_SwapWindow`](../../docs/core_catalog/bindings/ui.lm2#L15461):**

  ```lm2
  ui\window\sdl\GL_SwapWindow(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это используется с context OpenGL с буферизацией double, которые используются по умолчанию.

  В macOS убедитесь, что вы привязали 0 к framebuffer отрисовки перед заменой окна, иначе ничего не произойдет. Если вы не используете glBindFramebuffer(), это значение по умолчанию, и вам не придется делать ничего дополнительно.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5621)

  Источник: [SDL_video.h:3453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3453) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:3471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3471) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a39e7e961937190).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_SwapWindow](https://wiki.libsdl.org/SDL3/SDL_GL_SwapWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SyncWindow`](../../docs/core_catalog/bindings/ui.lm2#L15524)

  Блокировать до тех пор, пока не будет завершено любое ожидающее состояние окна.

  **Результат:** true в случае успеха или false, если время ожидания операции истекло до того, как окно перешло в запрошенное состояние.

  **Форма вызова [`SDL_SyncWindow`](../../docs/core_catalog/bindings/ui.lm2#L15524):**

  ```lm2
  ui\window\sdl\SyncWindow(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В асинхронных оконных системах это действует как барьер синхронизации для ожидающего состояния окна. Он попытается дождаться, пока не будет применено любое ожидающее состояние окна, и гарантированно вернется в течение конечного времени. Обратите внимание, что продолжительность потенциальной блокировки зависит от базовой оконной системы, поскольку изменения состояния окна могут включать в себя довольно длительную анимацию, которая должна завершиться до того, как окно перейдет в окончательное запрошенное состояние.

  В оконных системах, где изменения происходят немедленно, это ничего не дает.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetWindowSize
  са: SDL_SetWindowPosition
  са: SDL_SetWindowFullscreen
  са: SDL_MinimizeWindow
  са: SDL_MaximizeWindow
  са: SDL_RestoreWindow
  са: SDL_HINT_VIDEO_SYNC_WINDOW_OPERATIONS

  </details>

  **Реализация C:** [SDL_video.c:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-3595)

  Источник: [SDL_video.h:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2362) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447) · [SDL_video.h:2391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-2391) · [Адаптер LMX: ui.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea0c17ac0015abe6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Окно (интерфейс пользователя)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D0%BD%D0%BE_%28%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F%29) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SyncWindow](https://wiki.libsdl.org/SDL3/SDL_SyncWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Без аргументов. Возвращает атрибуты создаваемого OpenGL context к значениям по умолчанию.

- [`ui\window\GL_ResetAttributes`](../../docs/core_catalog/bindings/ui.lm2#L15275)

  Сбросьте все ранее установленные атрибуты context OpenGL к значениям по умолчанию.

  **Форма вызова [`SDL_GL_ResetAttributes`](../../docs/core_catalog/bindings/ui.lm2#L15275):**

  ```lm2
  ui\window\sdl\GL_ResetAttributes()
  ```

  <a id="worked-capi_c571ba5a39a02311"></a>
  **Пример на LMX · `SDL_GL_ResetAttributes`**

  Вызовем `GL_ResetAttributes` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui\window\sdl\GL_ResetAttributes()
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_GetAttribute
  са: SDL_GL_SetAttribute

  </details>

  **Реализация C:** [SDL_video.c:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4965)

  Источник: [SDL_video.h:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3213) · [Адаптер LMX: ui.lm2:15270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15270) · [SDL_video.h:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3223) · [Адаптер LMX: ui.lm2:15270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15270)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c571ba5a39a02311).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_ResetAttributes](https://wiki.libsdl.org/SDL3/SDL_GL_ResetAttributes) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Без аргументов. Освобождает библиотеку OpenGL, загруженную SDL_GL_LoadLibrary.

- [`ui\window\GL_UnloadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L15281)

  Выгрузите библиотеку OpenGL, ранее загруженную функцией SDL_GL_LoadLibrary().

  **Форма вызова [`SDL_GL_UnloadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L15281):**

  ```lm2
  ui\window\sdl\GL_UnloadLibrary()
  ```

  <a id="worked-capi_55c7e2612ae9e3ce"></a>
  **Пример на LMX · `SDL_GL_UnloadLibrary`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      ui\window\sdl\GL_UnloadLibrary()
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `GL_UnloadLibrary`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GL_LoadLibrary

  </details>

  **Реализация C:** [SDL_video.c:4804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-4804)

  Источник: [SDL_video.h:3179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3179) · [Адаптер LMX: ui.lm2:15270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15270) · [SDL_video.h:3188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=ru#line-3188) · [Адаптер LMX: ui.lm2:15270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-15270)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55c7e2612ae9e3ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GL_UnloadLibrary](https://wiki.libsdl.org/SDL3/SDL_GL_UnloadLibrary) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md)
