# Устройства, контексты и поверхности — 2

Устройства, контексты и поверхности — библиотека Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |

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

- [`image\gpu\sapp_set_window_title`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4547)
- [`image\gpu\sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4583)
- [`image\gpu\sapp_x11_get_window`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4661)
- [`image\gpu\sglue_swapchain`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9023)

<a id="family-context-binding"></a>
### Текущий контекст и нативные дескрипторы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cursor` | Курсор, имя нативной функции/объекта или путь; в запросах свойств передаются селектор и место результата, а списки сопровождаются ёмкостью/количеством. |

- [`image\gpu\sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4594)
- [`image\gpu\sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4639)
- [`image\gpu\sapp_x11_get_display`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4650)
- [`image\gpu\sg_d3d11_device`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6110)
- [`image\gpu\sg_d3d11_device_context`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6121)
- [`image\gpu\sg_wgpu_device`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7651)

<a id="family-context-input"></a>
### Курсор и ввод

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `show`, `cursor` | Блокировка курсора, его видимость и выбранная форма. |

- [`image\gpu\sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4535)
- [`image\gpu\sapp_show_keyboard`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4559)
- [`image\gpu\sapp_show_mouse`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4571)

<a id="family-context-properties"></a>
### Параметры окна и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `icon_desc` | Настройки приложения/окна, объект свойств и описание значков окна. |

- [`image\gpu\sapp_set_icon`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4523)
- [`image\gpu\sapp_userdata`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4606)
- [`image\gpu\sapp_width`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4617)
- [`image\gpu\sapp_widthf`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4628)

<a id="family-context-environment"></a>
### Backend и окружение приложения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `argc`, `argv` | Число аргументов командной строки и массив строк для подготовки параметров приложения. |

- [`image\gpu\sg_mtl_device`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6820)
- [`image\gpu\sglue_environment`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9012)
- [`image\gpu\sokol_main`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9103)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
