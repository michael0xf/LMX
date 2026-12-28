# Устройства, контексты и поверхности — 2

Устройства, контексты и поверхности — библиотека Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Окно приложения, ввод, графика и загрузка ресурсов. |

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

- [`image.gpu\sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L54126)

  установить заголовок окна (только на настольных платформах)

  **Форма вызова [`sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L54126):**

  ```lm2
  image.gpu\sokol\sapp_set_window_title(input_str)
  ```

  **Реализация в заголовке:** [sokol_app.h:14932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14932) · [LMX adapter: image.lm2:54115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54115)

  Источник: [sokol_app.h:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2269) · [LMX adapter: image.lm2:54115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54115) · [sokol_app.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2270) · [LMX adapter: image.lm2:54115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54115)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a16182cb1264fa3c).

  <a id="reading-method-capi_a16182cb1264fa3c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L56214)

  переключить полноэкранный режим

  **Форма вызова [`sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L56214):**

  ```lm2
  image.gpu\sokol\sapp_toggle_fullscreen()
  ```

  **Реализация в заголовке:** [sokol_app.h:14757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14757) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_app.h:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2229) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185) · [sokol_app.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2230) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5cad4510bc023e6b).

  <a id="reading-method-capi_5cad4510bc023e6b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L55656)

  X11: получить окно

  **Форма вызова [`sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L55656):**

  ```lm2
  image.gpu\sokol\sapp_x11_get_window()
  ```

  <a id="worked-capi_e2b0c3a3732168e4"></a>
  **Пример на LMX · `sapp_x11_get_window`**

  Сохраним адрес, возвращённый `sapp_x11_get_window`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@ image.gpu\sokol\sapp_x11_get_window()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [sokol_app.h:15205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15205) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_app.h:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2311) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_app.h:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2312) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e2b0c3a3732168e4).

  <a id="reading-method-capi_e2b0c3a3732168e4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L56131)

  **Форма вызова [`sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L56131):**

  ```lm2
  image.gpu\sokol\sglue_swapchain()
  ```

  **Реализация в заголовке:** [sokol_glue.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-178) · [LMX adapter: image.lm2:56126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56126)

  Источник: [sokol_glue.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-107) · [LMX adapter: image.lm2:56126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56126)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fb0c132190f9fbc9).

  <a id="reading-method-capi_fb0c132190f9fbc9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-context-binding"></a>
### Текущий контекст и нативные дескрипторы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cursor` | Курсор, имя нативной функции/объекта или путь; в запросах свойств передаются селектор и место результата, а списки сопровождаются ёмкостью/количеством. |

- [`image.gpu\sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L56899)

  восстановить запись перечисления sapp_mouse_cursor до системного вида по умолчанию

  **Форма вызова [`sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L56899):**

  ```lm2
  image.gpu\sokol\sapp_unbind_mouse_cursor_image(input_cursor)
  ```

  **Реализация в заголовке:** [sokol_app.h:14856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14856) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56888)

  Источник: [sokol_app.h:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2245) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56888) · [sokol_app.h:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2246) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56888)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f22c39375ce23287).

  <a id="reading-method-capi_f22c39375ce23287"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L55644)

  Win32: получите window handle HWND

  **Форма вызова [`sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L55644):**

  ```lm2
  image.gpu\sokol\sapp_win32_get_hwnd()
  ```

  <a id="worked-capi_25d842952495a37f"></a>
  **Пример на LMX · `sapp_win32_get_hwnd`**

  Сохраним адрес, возвращённый `sapp_win32_get_hwnd`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@ image.gpu\sokol\sapp_win32_get_hwnd()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [sokol_app.h:15170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15170) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_app.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2301) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_app.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2302) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_25d842952495a37f).

  <a id="reading-method-capi_25d842952495a37f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L55650)

  X11: получить дисплей

  **Форма вызова [`sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L55650):**

  ```lm2
  image.gpu\sokol\sapp_x11_get_display()
  ```

  **Реализация в заголовке:** [sokol_app.h:15213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15213) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_app.h:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2313) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_app.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2314) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d19225752bc91e1d).

  <a id="reading-method-capi_d19225752bc91e1d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L55662)

  D3D11: вернуть ID3D11Device

  **Форма вызова [`sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L55662):**

  ```lm2
  image.gpu\sokol\sg_d3d11_device()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30548) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_gfx.h:6546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6546) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_gfx.h:6547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6547) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6327a15c0ca548e6).

  <a id="reading-method-capi_6327a15c0ca548e6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L55668)

  D3D11: вернуть ID3D11DeviceContext

  **Форма вызова [`sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L55668):**

  ```lm2
  image.gpu\sokol\sg_d3d11_device_context()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30556) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_gfx.h:6548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6548) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_gfx.h:6549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6549) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ff2fbfe62da9a483).

  <a id="reading-method-capi_ff2fbfe62da9a483"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L55710)

  WebGPU: вернуть object WGPUDevice

  **Форма вызова [`sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L55710):**

  ```lm2
  image.gpu\sokol\sg_wgpu_device()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30810) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_gfx.h:6582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6582) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_gfx.h:6583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6583) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_02db78be69e2179a).

  <a id="reading-method-capi_02db78be69e2179a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-context-input"></a>
### Курсор и ввод

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `show`, `cursor` | Блокировка курсора, его видимость и выбранная форма. |

- [`image.gpu\sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L56893)

  установить type курсора мыши

  **Форма вызова [`sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L56893):**

  ```lm2
  image.gpu\sokol\sapp_set_mouse_cursor(input_cursor)
  ```

  **Реализация в заголовке:** [sokol_app.h:14812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14812) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56888)

  Источник: [sokol_app.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2239) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56888) · [sokol_app.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2240) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56888)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4f9a788a55e2a66d).

  <a id="reading-method-capi_4f9a788a55e2a66d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L55577)

  показать или скрыть экранную клавиатуру мобильного устройства

  **Форма вызова [`sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L55577):**

  ```lm2
  image.gpu\sokol\sapp_show_keyboard(input_show)
  ```

  **Реализация в заголовке:** [sokol_app.h:14739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14739) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55572)

  Источник: [sokol_app.h:2223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2223) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55572) · [sokol_app.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2224) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55572)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_466f09151d4ab72e).

  <a id="reading-method-capi_466f09151d4ab72e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L55583)

  показать или скрыть курсор мыши

  **Форма вызова [`sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L55583):**

  ```lm2
  image.gpu\sokol\sapp_show_mouse(input_show)
  ```

  <a id="worked-capi_84398679bc19841f"></a>
  **Пример на LMX · `sapp_show_mouse`**

  Посчитаем вызовы `sapp_show_mouse` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sokol\sapp_show_mouse(show)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_app.h:14784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14784) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55572)

  Источник: [sokol_app.h:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2231) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55572) · [sokol_app.h:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2232) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55572)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_84398679bc19841f).

  <a id="reading-method-capi_84398679bc19841f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-context-properties"></a>
### Параметры окна и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `icon_desc` | Настройки приложения/окна, объект свойств и описание значков окна. |

- [`image.gpu\sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L56458)

  установить значок окна (только в Windows и Linux)

  **Форма вызова [`sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L56458):**

  ```lm2
  image.gpu\sokol\sapp_set_icon(input_icon_desc)
  ```

  **Реализация в заголовке:** [sokol_app.h:14944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14944) · [LMX adapter: image.lm2:56453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56453)

  Источник: [sokol_app.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2271) · [LMX adapter: image.lm2:56453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56453) · [sokol_app.h:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2272) · [LMX adapter: image.lm2:56453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56453)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_64fc134a29f79b1f).

  <a id="reading-method-capi_64fc134a29f79b1f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L55902)

  вернуть pointer пользовательских данных, опционально предоставленный в sapp_desc

  **Форма вызова [`sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L55902):**

  ```lm2
  image.gpu\sokol\sapp_userdata()
  ```

  **Реализация в заголовке:** [sokol_app.h:14583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14583) · [LMX adapter: image.lm2:55896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55896)

  Источник: [sokol_app.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2247) · [LMX adapter: image.lm2:55896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55896) · [sokol_app.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2248) · [LMX adapter: image.lm2:55896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55896)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_57f4d59185203e75).

  <a id="reading-method-capi_57f4d59185203e75"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_width`](../../docs/core_catalog/bindings/image.lm2#L55797)

  возвращает текущую ширину фреймбуфера в пикселях

  **Форма вызова [`sapp_width`](../../docs/core_catalog/bindings/image.lm2#L55797):**

  ```lm2
  image.gpu\sokol\sapp_width()
  ```

  **Реализация в заголовке:** [sokol_app.h:14616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14616) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  Источник: [sokol_app.h:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2205) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761) · [sokol_app.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2206) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_02bac28d5695febe).

  <a id="reading-method-capi_02bac28d5695febe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L55758)

  то же, что sapp_width(), но возвращает float

  **Форма вызова [`sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L55758):**

  ```lm2
  image.gpu\sokol\sapp_widthf()
  ```

  <a id="worked-capi_f96bdd372983d3d9"></a>
  **Пример на LMX · `sapp_widthf`**

  Измерим отклонение результата `sapp_widthf` от опорного значения `reference`.

  ```lm2
  float:
      observed := image.gpu\sokol\sapp_widthf(), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [sokol_app.h:14620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14620) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55740)

  Источник: [sokol_app.h:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2207) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55740) · [sokol_app.h:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2208) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55740)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f96bdd372983d3d9).

  <a id="reading-method-capi_f96bdd372983d3d9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-context-environment"></a>
### Backend и окружение приложения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `argc`, `argv` | Число аргументов командной строки и массив строк для подготовки параметров приложения. |

- [`image.gpu\sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L55686)

  Металл: возврат __bridge, отлитый MTLDevice

  **Форма вызова [`sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L55686):**

  ```lm2
  image.gpu\sokol\sg_mtl_device()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30660) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_gfx.h:6563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6563) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_gfx.h:6564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6564) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e6ce67faa7eef5dc).

  <a id="reading-method-capi_e6ce67faa7eef5dc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L56059)

  **Форма вызова [`sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L56059):**

  ```lm2
  image.gpu\sokol\sglue_environment()
  ```

  **Реализация в заголовке:** [sokol_glue.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-159) · [LMX adapter: image.lm2:56054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56054)

  Источник: [sokol_glue.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-106) · [LMX adapter: image.lm2:56054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56054)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9220661c6864dfa0).

  <a id="reading-method-capi_9220661c6864dfa0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sokol_main`](../../docs/core_catalog/bindings/image.lm2#L54944)

  это всего лишь заглушка, поэтому linker не жалуется

  **Форма вызова [`sokol_main`](../../docs/core_catalog/bindings/image.lm2#L54944):**

  ```lm2
  image.gpu\sokol\sokol_main(input_argc input_argv)
  ```

  <a id="worked-capi_88f4db49a709e7eb"></a>
  **Пример на LMX · `sokol_main`**

  Соберём входные данные для `sokol_main` в одном описании метода.

  ```lm2
  ReadSokolMain:
      argc :int
      argv :@[]@char
      return: image.gpu\sokol\sapp_desc
      run:
          return: image.gpu\sokol\sokol_main(argc argv)
  ```

  При вызове `run` получим значение типа `sapp_desc`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_app.h:14566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14566) · [LMX adapter: image.lm2:54936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54936)

  Источник: [sokol_app.h:14565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14565) · [LMX adapter: image.lm2:54936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54936) · [sokol_app.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2196) · [LMX adapter: image.lm2:54936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54936)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_88f4db49a709e7eb).

  <a id="reading-method-capi_88f4db49a709e7eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
