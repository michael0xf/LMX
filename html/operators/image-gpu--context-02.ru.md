# Устройства, контексты и поверхности — 2

Устройства, контексты и поверхности — библиотека Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L62738) | Окно приложения, ввод, графика и загрузка ресурсов. |

<a id="purpose-context"></a>
## Устройства, контексты и поверхности

Эти методы обращаются к уже созданному окну приложения: меняют заголовок, значок и режим показа, управляют курсором и экранной клавиатурой, сообщают размеры и нативные дескрипторы.

Например, измените заголовок через sapp_set_window_title, затем переключите полноэкранный режим через sapp_toggle_fullscreen. Фактические размеры после переключения доступны через sapp_width и sapp_height.

<a id="family-context-present"></a>
### Поверхности и показ кадра

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `str` | Текст, передаваемый в буфер обмена приложения. |

- [`image\gpu\sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L65742)
- [`image\gpu\sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L64227)
- [`image\gpu\sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L64257)
- [`image\gpu\sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L64657)

<a id="family-context-binding"></a>
### Текущий контекст и нативные дескрипторы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cursor` | Курсор, имя нативной функции/объекта или путь; в запросах свойств передаются селектор и место результата, а списки сопровождаются ёмкостью/количеством. |

- [`image\gpu\sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L64880)
- [`image\gpu\sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L64247)
- [`image\gpu\sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L64252)
- [`image\gpu\sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L64397)
- [`image\gpu\sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L64402)
- [`image\gpu\sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L64507)

<a id="family-context-input"></a>
### Курсор и ввод

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `show`, `cursor` | Блокировка курсора, его видимость и выбранная форма. |

- [`image\gpu\sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L64875)
- [`image\gpu\sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L62764)
- [`image\gpu\sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L62769)

<a id="family-context-properties"></a>
### Параметры окна и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `icon_desc` | Настройки приложения/окна, объект свойств и описание значков окна. |

- [`image\gpu\sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L65548)
- [`image\gpu\sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L64232)
- [`image\gpu\sapp_width`](../../docs/core_catalog/bindings/image.lm2#L64237)
- [`image\gpu\sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L64242)

<a id="family-context-environment"></a>
### Backend и окружение приложения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `argc`, `argv` | Число аргументов командной строки и массив строк для подготовки параметров приложения. |

- [`image\gpu\sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L64437)
- [`image\gpu\sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L64652)
- [`image\gpu\sokol_main`](../../docs/core_catalog/bindings/image.lm2#L63587)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
