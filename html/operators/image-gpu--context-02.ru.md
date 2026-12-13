# Устройства, контексты и поверхности — 2

Устройства, контексты и поверхности — библиотека Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L56224) | Окно приложения, ввод, графика и загрузка ресурсов. |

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

- [`image\gpu\sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L56316)

  установить заголовок окна (только на настольных платформах)

  **Форма вызова [`sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L56316):**

  ```lm2
  image\gpu\sokol\sapp_set_window_title(input_str)
  ```

  **Реализация в заголовке:** [sokol_app.h:14932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14932) · [Адаптер LMX: image.lm2:56305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305)

  Источник: [sokol_app.h:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2269) · [Адаптер LMX: image.lm2:56305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305) · [sokol_app.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2270) · [Адаптер LMX: image.lm2:56305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a16182cb1264fa3c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2270 (sokol: sapp_set_window_title)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2270) · [Адаптер LMX: image.lm2:56305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305)

- [`image\gpu\sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L58586)

  переключить полноэкранный режим

  **Форма вызова [`sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L58586):**

  ```lm2
  image\gpu\sokol\sapp_toggle_fullscreen()
  ```

  **Реализация в заголовке:** [sokol_app.h:14757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14757) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  Источник: [sokol_app.h:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2229) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_app.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2230) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5cad4510bc023e6b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2230 (sokol: sapp_toggle_fullscreen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2230) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

- [`image\gpu\sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L58028)

  X11: получить окно

  **Форма вызова [`sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L58028):**

  ```lm2
  image\gpu\sokol\sapp_x11_get_window()
  ```

  <a id="worked-capi_e2b0c3a3732168e4"></a>
  **Пример на LMX · `sapp_x11_get_window`**

  Сохраним адрес, возвращённый `sapp_x11_get_window`, и проверим его перед обращением к данным.

  ```lm2
  const: @: address := image\gpu\sokol\sapp_x11_get_window()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [sokol_app.h:15205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15205) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  Источник: [sokol_app.h:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2311) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2312) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e2b0c3a3732168e4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2312 (sokol: sapp_x11_get_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2312) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

- [`image\gpu\sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L58503)

  **Форма вызова [`sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L58503):**

  ```lm2
  image\gpu\sokol\sglue_swapchain()
  ```

  **Реализация в заголовке:** [sokol_glue.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:58498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58498)

  Источник: [sokol_glue.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-107) · [Адаптер LMX: image.lm2:58498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58498)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fb0c132190f9fbc9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="family-context-binding"></a>
### Текущий контекст и нативные дескрипторы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cursor` | Курсор, имя нативной функции/объекта или путь; в запросах свойств передаются селектор и место результата, а списки сопровождаются ёмкостью/количеством. |

- [`image\gpu\sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L59332)

  восстановить запись перечисления sapp_mouse_cursor до системного вида по умолчанию

  **Форма вызова [`sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L59332):**

  ```lm2
  image\gpu\sokol\sapp_unbind_mouse_cursor_image(input_cursor)
  ```

  **Реализация в заголовке:** [sokol_app.h:14856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14856) · [Адаптер LMX: image.lm2:59321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)

  Источник: [sokol_app.h:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2245) · [Адаптер LMX: image.lm2:59321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321) · [sokol_app.h:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2246) · [Адаптер LMX: image.lm2:59321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f22c39375ce23287).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2246 (sokol: sapp_unbind_mouse_cursor_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2246) · [Адаптер LMX: image.lm2:59321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)

- [`image\gpu\sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L58016)

  Win32: получите window handle HWND

  **Форма вызова [`sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L58016):**

  ```lm2
  image\gpu\sokol\sapp_win32_get_hwnd()
  ```

  <a id="worked-capi_25d842952495a37f"></a>
  **Пример на LMX · `sapp_win32_get_hwnd`**

  Сохраним адрес, возвращённый `sapp_win32_get_hwnd`, и проверим его перед обращением к данным.

  ```lm2
  const: @: address := image\gpu\sokol\sapp_win32_get_hwnd()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [sokol_app.h:15170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15170) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  Источник: [sokol_app.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2301) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2302) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_25d842952495a37f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2302 (sokol: sapp_win32_get_hwnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2302) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

- [`image\gpu\sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L58022)

  X11: получить дисплей

  **Форма вызова [`sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L58022):**

  ```lm2
  image\gpu\sokol\sapp_x11_get_display()
  ```

  **Реализация в заголовке:** [sokol_app.h:15213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15213) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  Источник: [sokol_app.h:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2313) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2314) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d19225752bc91e1d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2314 (sokol: sapp_x11_get_display)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2314) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

- [`image\gpu\sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L58034)

  D3D11: вернуть ID3D11Device

  **Форма вызова [`sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L58034):**

  ```lm2
  image\gpu\sokol\sg_d3d11_device()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30548) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  Источник: [sokol_gfx.h:6546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6546) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6547) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6327a15c0ca548e6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6547 (sokol: sg_d3d11_device)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6547) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

- [`image\gpu\sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L58040)

  D3D11: вернуть ID3D11DeviceContext

  **Форма вызова [`sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L58040):**

  ```lm2
  image\gpu\sokol\sg_d3d11_device_context()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30556) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  Источник: [sokol_gfx.h:6548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6548) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6549) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ff2fbfe62da9a483).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6549 (sokol: sg_d3d11_device_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6549) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

- [`image\gpu\sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L58082)

  WebGPU: вернуть object WGPUDevice

  **Форма вызова [`sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L58082):**

  ```lm2
  image\gpu\sokol\sg_wgpu_device()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30810) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  Источник: [sokol_gfx.h:6582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6582) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6583) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_02db78be69e2179a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6583 (sokol: sg_wgpu_device)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6583) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

<a id="family-context-input"></a>
### Курсор и ввод

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `show`, `cursor` | Блокировка курсора, его видимость и выбранная форма. |

- [`image\gpu\sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L59326)

  установить type курсора мыши

  **Форма вызова [`sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L59326):**

  ```lm2
  image\gpu\sokol\sapp_set_mouse_cursor(input_cursor)
  ```

  **Реализация в заголовке:** [sokol_app.h:14812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14812) · [Адаптер LMX: image.lm2:59321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)

  Источник: [sokol_app.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2239) · [Адаптер LMX: image.lm2:59321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321) · [sokol_app.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2240) · [Адаптер LMX: image.lm2:59321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4f9a788a55e2a66d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2240 (sokol: sapp_set_mouse_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2240) · [Адаптер LMX: image.lm2:59321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)

- [`image\gpu\sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L57949)

  показать или скрыть экранную клавиатуру мобильного устройства

  **Форма вызова [`sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L57949):**

  ```lm2
  image\gpu\sokol\sapp_show_keyboard(input_show)
  ```

  **Реализация в заголовке:** [sokol_app.h:14739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14739) · [Адаптер LMX: image.lm2:57944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)

  Источник: [sokol_app.h:2223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2223) · [Адаптер LMX: image.lm2:57944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944) · [sokol_app.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2224) · [Адаптер LMX: image.lm2:57944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_466f09151d4ab72e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2224 (sokol: sapp_show_keyboard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2224) · [Адаптер LMX: image.lm2:57944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)

- [`image\gpu\sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L57955)

  показать или скрыть курсор мыши

  **Форма вызова [`sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L57955):**

  ```lm2
  image\gpu\sokol\sapp_show_mouse(input_show)
  ```

  <a id="worked-capi_84398679bc19841f"></a>
  **Пример на LMX · `sapp_show_mouse`**

  Посчитаем вызовы `sapp_show_mouse` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sokol\sapp_show_mouse(show)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_app.h:14784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14784) · [Адаптер LMX: image.lm2:57944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)

  Источник: [sokol_app.h:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2231) · [Адаптер LMX: image.lm2:57944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944) · [sokol_app.h:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2232) · [Адаптер LMX: image.lm2:57944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_84398679bc19841f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2232 (sokol: sapp_show_mouse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2232) · [Адаптер LMX: image.lm2:57944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)

<a id="family-context-properties"></a>
### Параметры окна и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `icon_desc` | Настройки приложения/окна, объект свойств и описание значков окна. |

- [`image\gpu\sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L58831)

  установить значок окна (только в Windows и Linux)

  **Форма вызова [`sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L58831):**

  ```lm2
  image\gpu\sokol\sapp_set_icon(input_icon_desc)
  ```

  **Реализация в заголовке:** [sokol_app.h:14944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14944) · [Адаптер LMX: image.lm2:58826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58826)

  Источник: [sokol_app.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2271) · [Адаптер LMX: image.lm2:58826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58826) · [sokol_app.h:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2272) · [Адаптер LMX: image.lm2:58826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58826)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_64fc134a29f79b1f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2272 (sokol: sapp_set_icon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2272) · [Адаптер LMX: image.lm2:58826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58826)

- [`image\gpu\sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L58274)

  вернуть pointer пользовательских данных, опционально предоставленный в sapp_desc

  **Форма вызова [`sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L58274):**

  ```lm2
  image\gpu\sokol\sapp_userdata()
  ```

  **Реализация в заголовке:** [sokol_app.h:14583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14583) · [Адаптер LMX: image.lm2:58268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58268)

  Источник: [sokol_app.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2247) · [Адаптер LMX: image.lm2:58268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58268) · [sokol_app.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2248) · [Адаптер LMX: image.lm2:58268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58268)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_57f4d59185203e75).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2248 (sokol: sapp_userdata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2248) · [Адаптер LMX: image.lm2:58268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58268)

- [`image\gpu\sapp_width`](../../docs/core_catalog/bindings/image.lm2#L58169)

  возвращает текущую ширину фреймбуфера в пикселях

  **Форма вызова [`sapp_width`](../../docs/core_catalog/bindings/image.lm2#L58169):**

  ```lm2
  image\gpu\sokol\sapp_width()
  ```

  **Реализация в заголовке:** [sokol_app.h:14616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14616) · [Адаптер LMX: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

  Источник: [sokol_app.h:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2205) · [Адаптер LMX: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133) · [sokol_app.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2206) · [Адаптер LMX: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_02bac28d5695febe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2206 (sokol: sapp_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2206) · [Адаптер LMX: image.lm2:58133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

- [`image\gpu\sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L58130)

  то же, что sapp_width(), но возвращает float

  **Форма вызова [`sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L58130):**

  ```lm2
  image\gpu\sokol\sapp_widthf()
  ```

  <a id="worked-capi_f96bdd372983d3d9"></a>
  **Пример на LMX · `sapp_widthf`**

  Измерим отклонение результата `sapp_widthf` от опорного значения `reference`.

  ```lm2
  float: observed := image\gpu\sokol\sapp_widthf()
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [sokol_app.h:14620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14620) · [Адаптер LMX: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)

  Источник: [sokol_app.h:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2207) · [Адаптер LMX: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112) · [sokol_app.h:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2208) · [Адаптер LMX: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f96bdd372983d3d9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2208 (sokol: sapp_widthf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2208) · [Адаптер LMX: image.lm2:58112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)

<a id="family-context-environment"></a>
### Backend и окружение приложения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `argc`, `argv` | Число аргументов командной строки и массив строк для подготовки параметров приложения. |

- [`image\gpu\sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L58058)

  Металл: возврат __bridge, отлитый MTLDevice

  **Форма вызова [`sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L58058):**

  ```lm2
  image\gpu\sokol\sg_mtl_device()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30660) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  Источник: [sokol_gfx.h:6563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6563) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6564) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e6ce67faa7eef5dc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6564 (sokol: sg_mtl_device)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6564) · [Адаптер LMX: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

- [`image\gpu\sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L58431)

  **Форма вызова [`sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L58431):**

  ```lm2
  image\gpu\sokol\sglue_environment()
  ```

  **Реализация в заголовке:** [sokol_glue.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-159) · [Адаптер LMX: image.lm2:58426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58426)

  Источник: [sokol_glue.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-106) · [Адаптер LMX: image.lm2:58426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58426)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9220661c6864dfa0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sokol_main`](../../docs/core_catalog/bindings/image.lm2#L57289)

  это всего лишь заглушка, поэтому linker не жалуется

  **Форма вызова [`sokol_main`](../../docs/core_catalog/bindings/image.lm2#L57289):**

  ```lm2
  image\gpu\sokol\sokol_main(input_argc input_argv)
  ```

  <a id="worked-capi_88f4db49a709e7eb"></a>
  **Пример на LMX · `sokol_main`**

  Соберём входные данные для `sokol_main` в одном описании метода.

  ```lm2
  ReadSokolMain:
      int: argc
      @[]@char: argv
      return: image\gpu\sokol\sapp_desc
      run:
          return: image\gpu\sokol\sokol_main(argc argv)
  ```

  При вызове `run` получим значение типа `sapp_desc`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_app.h:14566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14566) · [Адаптер LMX: image.lm2:57281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57281)

  Источник: [sokol_app.h:14565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14565) · [Адаптер LMX: image.lm2:57281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57281) · [sokol_app.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2196) · [Адаптер LMX: image.lm2:57281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57281)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_88f4db49a709e7eb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2196 (sokol: sokol_main)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2196) · [Адаптер LMX: image.lm2:57281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57281)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
