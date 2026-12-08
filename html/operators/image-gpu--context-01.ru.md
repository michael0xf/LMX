# Устройства, контексты и поверхности — 1

Устройства, контексты и поверхности — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L56595) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2707) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-context"></a>
## Устройства, контексты и поверхности

Устройство определяет графический backend, а контекст и поверхность связывают команды с окном или изображением. Сначала создайте эти объекты, настройте показ кадров и только затем выделяйте зависимые графические ресурсы.

Например, для вывода в окно создают графическое устройство, связывают с ним окно и получают изображение swapchain для текущего кадра. После записи команд этот кадр передаётся на показ.

<a id="family-context-lifetime"></a>
### Создание и освобождение устройства и контекста

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `window`, `dpy`, `instance` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `ctx`, `share_context`, `config`, `attrib_list`, `props` | Контекст, контекст для совместных ресурсов, конфигурация и список/объект свойств создания. |
| `surface`, `pixmap`, `native_pixmap`, `native_window`, `win`, `image`, `view`, `stream`, `sync`, `target` | Создаваемый или освобождаемый объект вывода/изображения/синхронизации. native_* связывает его с объектом оконной системы. |
| `width`, `height`, `title`, `name`, `window_flags`, `format_flags`, `debug_mode`, `major`, `minor` | Размер окна, заголовок/имя, флаги возможностей и запрашиваемая версия API. |
| `allocator`, `buffer`, `buftype`, `file_descriptor`, `condition`, `type` | Выделитель памяти, нативный буфер и его тип/дескриптор либо условие создаваемого sync. |

- [`image\gpu\CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L45632)

  Создает context GPU.

  **Результат:** context GPU в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L45632):**

  ```lm2
  image\gpu\sdl\CreateGPUDevice(input_format_flags input_debug_mode input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-695)

  Источник: [SDL_gpu.h:2230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2230) · [SDL_gpu.h:2256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2256)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26204e4daf4a2afc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CreateGPUDevice](https://wiki.libsdl.org/SDL3/SDL_CreateGPUDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10250)

  Создает context GPU.

  **Результат:** context GPU в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10250):**

  ```lm2
  image\gpu\sdl\CreateGPUDeviceWithProperties(input_props)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-713)

  Источник: [SDL_gpu.h:2261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2261) · [SDL_gpu.h:2373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2373)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5faf67029ae8d9a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CreateGPUDeviceWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateGPUDeviceWithProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L48233)

  Создайте context 2D-рендеринга для окна.

  **Результат:** действительный context рендеринга или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L48233):**

  ```lm2
  image\gpu\sdl\CreateRenderer(input_window input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1281)

  Источник: [SDL_render.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L240) · [SDL_render.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f59d28df6c71de3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateRenderer](https://wiki.libsdl.org/SDL3/SDL_CreateRenderer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10261)

  Создайте context 2D-рендеринга для окна с указанными свойствами.

  **Результат:** действительный context рендеринга или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10261):**

  ```lm2
  image\gpu\sdl\CreateRendererWithProperties(input_props)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1047)

  Источник: [SDL_render.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L275) · [SDL_render.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a20834f9274d360e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateRendererWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateRendererWithProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L45703)

  Создайте окно и средство рендеринга по умолчанию.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L45703):**

  ```lm2
  image\gpu\sdl\CreateWindowAndRenderer(input_title input_width input_height input_window_flags input_window input_renderer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-955)

  Источник: [SDL_render.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L218) · [SDL_render.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a18861130f24a825).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateWindowAndRenderer](https://wiki.libsdl.org/SDL3/SDL_CreateWindowAndRenderer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L49086)

  Уничтожает context GPU, ранее возвращенный SDL_CreateGPUDevice.

  **Форма вызова [`SDL_DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L49086):**

  ```lm2
  image\gpu\sdl\DestroyGPUDevice(input_device)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-753)

  Источник: [SDL_gpu.h:2426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2426) · [SDL_gpu.h:2435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2435)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e655f4dfc3367e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_DestroyGPUDevice](https://wiki.libsdl.org/SDL3/SDL_DestroyGPUDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L49243)

  Уничтожьте context рендеринга окна и освободите все связанные texture.

  **Форма вызова [`SDL_DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L49243):**

  ```lm2
  image\gpu\sdl\DestroyRenderer(input_renderer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:5704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5704)

  Источник: [SDL_render.h:2640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2640) · [SDL_render.h:2654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2654)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c282c5e4470067c5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyRenderer](https://wiki.libsdl.org/SDL3/SDL_DestroyRenderer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L49317)

  Создайте NSView/UIView на базе CAMetalLayer и прикрепите его к указанному окну.

  **Результат:** обрабатывать NSView или UIView.

  **Форма вызова [`SDL_Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L49317):**

  ```lm2
  image\gpu\sdl\Metal_CreateView(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_video.c:6411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6411)

  Источник: [SDL_metal.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_metal.h#L55) · [SDL_metal.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_metal.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1989e42c9a3e9c9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Metal_CreateView](https://wiki.libsdl.org/SDL3/SDL_Metal_CreateView) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L10174)

  Уничтожьте существующий object SDL_MetalView.

  **Форма вызова [`SDL_Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L10174):**

  ```lm2
  image\gpu\sdl\Metal_DestroyView(input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_video.c:6436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6436)

  Источник: [SDL_metal.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_metal.h#L77) · [SDL_metal.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_metal.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dff96527f562768d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Metal_DestroyView](https://wiki.libsdl.org/SDL3/SDL_Metal_DestroyView) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46565)

  Отменяет права окна, разрушая его structure цепочки обмена.

  **Форма вызова [`SDL_ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46565):**

  ```lm2
  image\gpu\sdl\ReleaseWindowFromGPUDevice(input_device input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:3254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3254)

  Источник: [SDL_gpu.h:4155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4155) · [SDL_gpu.h:4165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4165)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf6f75dfeeb34f46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_ReleaseWindowFromGPUDevice](https://wiki.libsdl.org/SDL3/SDL_ReleaseWindowFromGPUDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L48219)

  Создайте поверхность рендеринга Vulkan для окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L48219):**

  ```lm2
  image\gpu\sdl\Vulkan_CreateSurface(input_window input_instance input_allocator input_surface)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_video.c:6332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6332)

  Источник: [SDL_vulkan.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L202) · [SDL_vulkan.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b96da2ef43159a23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_CreateSurface](https://wiki.libsdl.org/SDL3/SDL_Vulkan_CreateSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L45681)

  Уничтожить поверхность рендеринга Vulkan окна.

  **Форма вызова [`SDL_Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L45681):**

  ```lm2
  image\gpu\sdl\Vulkan_DestroySurface(input_instance input_surface input_allocator)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_video.c:6372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6372)

  Источник: [SDL_vulkan.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L231) · [SDL_vulkan.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16b282c6567d0369).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_DestroySurface](https://wiki.libsdl.org/SDL3/SDL_Vulkan_DestroySurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L11202)

  **Форма вызова [`eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L11202):**

  ```lm2
  image\gpu\sdl\eglCreateContext(input_dpy input_config input_share_context input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L659) · [eglCreateContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreateContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38f1afe03ba3ee35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L12792)

  **Форма вызова [`eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L12792):**

  ```lm2
  image\gpu\sdl\eglCreateDRMImageMESA(input_dpy input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1945)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edd6adb4012d2b5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12582)

  **Форма вызова [`eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12582):**

  ```lm2
  image\gpu\sdl\eglCreateFenceSyncNV(input_dpy input_condition input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2277) · [egl.xml:1206](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bb02722c026a8d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L11410)

  **Форма вызова [`eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L11410):**

  ```lm2
  image\gpu\sdl\eglCreateImage(input_dpy input_ctx input_target input_buffer input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L855) · [egl.xml:1212](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c22d1c1827bd2c98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L11428)

  **Форма вызова [`eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L11428):**

  ```lm2
  image\gpu\sdl\eglCreateImageKHR(input_dpy input_ctx input_target input_buffer input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1062) · [egl.xml:1220](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8bdced82d567450).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L49351)

  **Форма вызова [`eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L49351):**

  ```lm2
  image\gpu\sdl\eglCreateNativeClientBufferANDROID(input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1339)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55db9b9fe25014fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L12524)

  **Форма вызова [`eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L12524):**

  ```lm2
  image\gpu\sdl\eglCreatePbufferFromClientBuffer(input_dpy input_buftype input_buffer input_config input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L753) · [eglCreatePbufferFromClientBuffer.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePbufferFromClientBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9171566abef70749).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L11366)

  **Форма вызова [`eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L11366):**

  ```lm2
  image\gpu\sdl\eglCreatePbufferSurface(input_dpy input_config input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L660) · [eglCreatePbufferSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePbufferSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_982c62c8700db0d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L11218)

  **Форма вызова [`eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L11218):**

  ```lm2
  image\gpu\sdl\eglCreatePixmapSurface(input_dpy input_config input_pixmap input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L661) · [egl.xml:1246](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5e8d23736f7b828).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L11380)

  **Форма вызова [`eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L11380):**

  ```lm2
  image\gpu\sdl\eglCreatePixmapSurfaceHI(input_dpy input_config input_pixmap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1906) · [egl.xml:1253](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1253)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_565790107e0894d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L11282)

  **Форма вызова [`eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L11282):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformPixmapSurface(input_dpy input_config input_native_pixmap input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L859) · [egl.xml:1259](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2bfd70533e5b6f87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L11315)

  **Форма вызова [`eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L11315):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformPixmapSurfaceEXT(input_dpy input_config input_native_pixmap input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1756) · [egl.xml:1266](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d8843da2e358674).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L11299)

  **Форма вызова [`eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L11299):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformWindowSurface(input_dpy input_config input_native_window input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L858) · [eglCreatePlatformWindowSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePlatformWindowSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_371fb568ecc4b1a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L11330)

  **Форма вызова [`eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L11330):**

  ```lm2
  image\gpu\sdl\eglCreatePlatformWindowSurfaceEXT(input_dpy input_config input_native_window input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1755) · [egl.xml:1280](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1280)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1936c364cfdda89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12744)

  **Форма вызова [`eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12744):**

  ```lm2
  image\gpu\sdl\eglCreateStreamAttribKHR(input_dpy input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09ae6b1d0cd8b210).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11545)

  **Форма вызова [`eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11545):**

  ```lm2
  image\gpu\sdl\eglCreateStreamFromFileDescriptorKHR(input_dpy input_file_descriptor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1255) · [egl.xml:1287](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1287)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c511b3722d6a48f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L12803)

  **Форма вызова [`eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L12803):**

  ```lm2
  image\gpu\sdl\eglCreateStreamKHR(input_dpy input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1204)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa4d0fab086dd3fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11250)

  **Форма вызова [`eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11250):**

  ```lm2
  image\gpu\sdl\eglCreateStreamProducerSurfaceKHR(input_dpy input_config input_stream input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54b527e282a85df0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11886)

  **Форма вызова [`eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11886):**

  ```lm2
  image\gpu\sdl\eglCreateStreamSyncNV(input_dpy input_stream input_type input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2248) · [egl.xml:1309](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a24634ec9f080f46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L12554)

  **Форма вызова [`eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L12554):**

  ```lm2
  image\gpu\sdl\eglCreateSync(input_dpy input_type input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L851) · [egl.xml:1316](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1316)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5175e6615f3c64d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L12568)

  **Форма вызова [`eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L12568):**

  ```lm2
  image\gpu\sdl\eglCreateSync64KHR(input_dpy input_type input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L916) · [egl.xml:1328](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1328)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f8f2ce21d31bf72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12595)

  **Форма вызова [`eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12595):**

  ```lm2
  image\gpu\sdl\eglCreateSyncKHR(input_dpy input_type input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1008) · [egl.xml:1322](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1322)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad9b89ee930bd333).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L11479)

  **Форма вызова [`eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L11479):**

  ```lm2
  image\gpu\sdl\eglCreateWaylandBufferFromImageWL(input_dpy input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2345)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c62e5603addd6902).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L11234)

  **Форма вызова [`eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L11234):**

  ```lm2
  image\gpu\sdl\eglCreateWindowSurface(input_dpy input_config input_win input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L662) · [egl.xml:1335](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e79ffc8635e69698).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L11392)

  **Форма вызова [`eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L11392):**

  ```lm2
  image\gpu\sdl\eglDestroyContext(input_dpy input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L663) · [eglDestroyContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglDestroyContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30e318bf6ae61d77).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L11456)

  **Форма вызова [`eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L11456):**

  ```lm2
  image\gpu\sdl\eglDestroyImage(input_dpy input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L856)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d759ff97f806896).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L11468)

  **Форма вызова [`eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L11468):**

  ```lm2
  image\gpu\sdl\eglDestroyImageKHR(input_dpy input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1063)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0fdb3d25d35cd8d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11663)

  **Форма вызова [`eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11663):**

  ```lm2
  image\gpu\sdl\eglDestroyStreamKHR(input_dpy input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1205)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_936de90d0a0a858f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L11980)

  **Форма вызова [`eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L11980):**

  ```lm2
  image\gpu\sdl\eglDestroySurface(input_dpy input_surface)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L664) · [eglDestroySurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglDestroySurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ef122713e1d8dd7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L12353)

  **Форма вызова [`eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L12353):**

  ```lm2
  image\gpu\sdl\eglDestroySync(input_dpy input_sync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L852)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d3e04820bde60d5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12365)

  **Форма вызова [`eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12365):**

  ```lm2
  image\gpu\sdl\eglDestroySyncKHR(input_dpy input_sync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1009)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1001a3a41255367).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L3213)

  **Форма вызова [`eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L3213):**

  ```lm2
  image\gpu\sdl\eglDestroySyncNV(input_sync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2278)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b56682725dfa050).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L12732)

  **Форма вызова [`eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L12732):**

  ```lm2
  image\gpu\sdl\eglInitialize(input_dpy input_major input_minor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L672) · [eglInitialize.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglInitialize.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7181ea6ed18121a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L12043)

  **Форма вызова [`eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L12043):**

  ```lm2
  image\gpu\sdl\eglReleaseTexImage(input_dpy input_surface input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L706) · [eglReleaseTexImage.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglReleaseTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8f35d4abaf1e1b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L48471)

  **Форма вызова [`eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L48471):**

  ```lm2
  image\gpu\sdl\eglReleaseThread()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_egl.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L754)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f120cba710f7b22).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11968)

  **Форма вызова [`eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11968):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerReleaseAttribKHR(input_dpy input_stream input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c019dadbd54661eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L11687)

  **Форма вызова [`eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L11687):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerReleaseKHR(input_dpy input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5cffa9378635bbc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L11720)

  **Форма вызова [`eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L11720):**

  ```lm2
  image\gpu\sdl\eglStreamReleaseImageNV(input_dpy input_stream input_image input_sync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2092)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53230f7e38c893b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-context-present"></a>
### Поверхности и показ кадра

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `window`, `dpy`, `instance`, `physicalDevice` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `surface`, `surf`, `external_win_id`, `external_win_ids`, `external_ref_id` | Поверхность/окно показа и внешние идентификаторы, связывающие их с оконной системой. |
| `command_buffer`, `queueFamilyIndex`, `present_mode`, `swapchain_composition`, `swapchain_texture` | Командный буфер, очередь показа, режим swapchain и текстура получаемого кадра. |
| `swapchain_texture_width`, `swapchain_texture_height` | Выходные размеры полученной текстуры swapchain. |
| `interval`, `policy`, `mode`, `time` | Интервал синхронизации показа, политика/режим обновления или запрашиваемое время показа. |
| `rects`, `n_rects`, `numRects`, `box`, `x`, `y`, `z`, `w`, `v`, `window_x`, `window_y` | Области обновления и их число либо координаты размещения поверхности в оконной системе. |
| `attrib_list`, `window_attributes`, `attribute`, `value`, `readdraw`, `count`, `num_entries` | Свойства поверхности и значения; readdraw выбирает чтение/рисование, count/num_entries задают размер списка. |

- [`image\gpu\AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L46022)

  Приобретите texture для использования в презентации.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L46022):**

  ```lm2
  image\gpu\sdl\AcquireGPUSwapchainTexture(input_command_buffer input_window input_swapchain_texture input_swapchain_texture_width input_swapchain_texture_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3331)

  Источник: [SDL_gpu.h:4242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4242) · [SDL_gpu.h:4290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_167c46efdcead039).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_AcquireGPUSwapchainTexture](https://wiki.libsdl.org/SDL3/SDL_AcquireGPUSwapchainTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46533)

  Запрашивает окно, создавая для него structure цепочки обмена.

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46533):**

  ```lm2
  image\gpu\sdl\ClaimWindowForGPUDevice(input_device input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3235)

  Источник: [SDL_gpu.h:4124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4124) · [SDL_gpu.h:4151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1aaca0286ed11e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_ClaimWindowForGPUDevice](https://wiki.libsdl.org/SDL3/SDL_ClaimWindowForGPUDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L46520)

  Получает texture format цепочки обмена для данного окна.

  **Результат:** texture format цепочки обмена.

  **Форма вызова [`SDL_GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L46520):**

  ```lm2
  image\gpu\sdl\GetGPUSwapchainTextureFormat(input_device input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3315)

  Источник: [SDL_gpu.h:4227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4227) · [SDL_gpu.h:4238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9de218b180dcd6f5).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetGPUSwapchainTextureFormat](https://wiki.libsdl.org/SDL3/SDL_GetGPUSwapchainTextureFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L49234)

  Получите окно, связанное с средством рендеринга.

  **Результат:** окно об успехе или NULL при неудаче; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L49234):**

  ```lm2
  image\gpu\sdl\GetRenderWindow(input_renderer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1344)

  Источник: [SDL_render.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L436) · [SDL_render.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52c331739395bf1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderWindow](https://wiki.libsdl.org/SDL3/SDL_GetRenderWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L47206)

  Получите точку в координатах рендеринга, если задана точка в координатах окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L47206):**

  ```lm2
  image\gpu\sdl\RenderCoordinatesFromWindow(input_renderer input_window_x input_window_y input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3043)

  Источник: [SDL_render.h:1628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1628) · [SDL_render.h:1653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1653)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f64398f70dac1b18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderCoordinatesFromWindow](https://wiki.libsdl.org/SDL3/SDL_RenderCoordinatesFromWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L47225)

  Получите точку в координатах окна, если задана точка в координатах рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L47225):**

  ```lm2
  image\gpu\sdl\RenderCoordinatesToWindow(input_renderer input_x input_y input_window_x input_window_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:3074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3074)

  Источник: [SDL_render.h:1655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1655) · [SDL_render.h:1683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1683)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1772e3b4e4657f6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderCoordinatesToWindow](https://wiki.libsdl.org/SDL3/SDL_RenderCoordinatesToWindow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L46615)

  Изменяет parameter цепочки обмена для данного заявленного окна.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L46615):**

  ```lm2
  image\gpu\sdl\SetGPUSwapchainParameters(input_device input_window input_swapchain_composition input_present_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:3270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3270)

  Источник: [SDL_gpu.h:4169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4169) · [SDL_gpu.h:4192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16a4262fd84e55ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SetGPUSwapchainParameters](https://wiki.libsdl.org/SDL3/SDL_SetGPUSwapchainParameters) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L45666)

  Поддержка запросов для представления через данное физическое устройство и семейство queue.

  **Результат:** true, если поддерживается, false, если не поддерживается или произошла ошибка.

  **Форма вызова [`SDL_Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L45666):**

  ```lm2
  image\gpu\sdl\Vulkan_GetPresentationSupport(input_instance input_physicalDevice input_queueFamilyIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_video.c:6381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6381)

  Источник: [SDL_vulkan.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L258) · [SDL_vulkan.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c63d4c01fba76858).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_GetPresentationSupport](https://wiki.libsdl.org/SDL3/SDL_Vulkan_GetPresentationSupport) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L46033)

  Блокирует thread до тех пор, пока не станет доступна texture цепочки обмена, а затем получает ее.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L46033):**

  ```lm2
  image\gpu\sdl\WaitAndAcquireGPUSwapchainTexture(input_command_buffer input_window input_swapchain_texture input_swapchain_texture_width input_swapchain_texture_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3384)

  Источник: [SDL_gpu.h:4318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4318) · [SDL_gpu.h:4360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4360)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_119c32a498577973).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_WaitAndAcquireGPUSwapchainTexture](https://wiki.libsdl.org/SDL3/SDL_WaitAndAcquireGPUSwapchainTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L46541)

  Блокирует thread до тех пор, пока не станет доступна texture цепочки обмена.

  **Результат:** true в случае успеха, false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L46541):**

  ```lm2
  image\gpu\sdl\WaitForGPUSwapchain(input_device input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:3369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3369)

  Источник: [SDL_gpu.h:4297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4297) · [SDL_gpu.h:4314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9338b756b647821b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_WaitForGPUSwapchain](https://wiki.libsdl.org/SDL3/SDL_WaitForGPUSwapchain) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L46581)

  Определяет, поддерживается ли окном режим представления.

  **Результат:** true, если поддерживается, false, если не поддерживается.

  **Форма вызова [`SDL_WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L46581):**

  ```lm2
  image\gpu\sdl\WindowSupportsGPUPresentMode(input_device input_window input_present_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3213)

  Источник: [SDL_gpu.h:4105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4105) · [SDL_gpu.h:4119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4119)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f632a4203167f714).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_WindowSupportsGPUPresentMode](https://wiki.libsdl.org/SDL3/SDL_WindowSupportsGPUPresentMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L46597)

  Определяет, поддерживается ли окном композиция цепочки обмена.

  **Результат:** true, если поддерживается, false, если не поддерживается.

  **Форма вызова [`SDL_WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L46597):**

  ```lm2
  image\gpu\sdl\WindowSupportsGPUSwapchainComposition(input_device input_window input_swapchain_composition)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3191)

  Источник: [SDL_gpu.c:3189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/gpu/SDL_gpu.c#L3189) · [SDL_gpu.h:4086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4086)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a57a05983b2c1cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_WindowSupportsGPUSwapchainComposition](https://wiki.libsdl.org/SDL3/SDL_WindowSupportsGPUSwapchainComposition) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L3308)

  **Форма вызова [`eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L3308):**

  ```lm2
  image\gpu\sdl\eglCompositorBindTexWindowEXT(input_external_win_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1518) · [egl.xml:2018](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2018)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d666df53f68b1961).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12993)

  **Форма вызова [`eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12993):**

  ```lm2
  image\gpu\sdl\eglCompositorSetWindowAttributesEXT(input_external_win_id input_window_attributes input_num_entries)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1517) · [egl.xml:2012](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2012)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ad8503a390908cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L12980)

  **Форма вызова [`eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L12980):**

  ```lm2
  image\gpu\sdl\eglCompositorSetWindowListEXT(input_external_ref_id input_external_win_ids input_num_entries)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1516) · [egl.xml:2006](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2006)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb4de40e338b1a7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L3299)

  **Форма вызова [`eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L3299):**

  ```lm2
  image\gpu\sdl\eglCompositorSwapPolicyEXT(input_external_win_id input_policy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1520) · [egl.xml:2028](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2028)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92ee11db2f261533).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L3330)

  **Форма вызова [`eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L3330):**

  ```lm2
  image\gpu\sdl\eglGetCurrentSurface(input_readdraw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L668) · [eglGetCurrentSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetCurrentSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c893627e12d17f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L12317)

  **Форма вызова [`eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L12317):**

  ```lm2
  image\gpu\sdl\eglLockSurfaceKHR(input_dpy input_surface input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdd85a00799aad41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L12209)

  **Форма вызова [`eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L12209):**

  ```lm2
  image\gpu\sdl\eglPresentationTimeANDROID(input_dpy input_surface input_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1415) · [egl.xml:1583](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1583)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ffb58995c2a714f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L12257)

  **Форма вызова [`eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L12257):**

  ```lm2
  image\gpu\sdl\eglQueryNativeWindowNV(input_dpy input_surf input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2050) · [egl.xml:1703](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1703)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3462df56baf1c063).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L12137)

  **Форма вызова [`eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L12137):**

  ```lm2
  image\gpu\sdl\eglQuerySurface(input_dpy input_surface input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L676) · [eglQuerySurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQuerySurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba4094ab34627753).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L12121)

  **Форма вызова [`eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L12121):**

  ```lm2
  image\gpu\sdl\eglQuerySurface64KHR(input_dpy input_surface input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1116) · [egl.xml:1794](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1794)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b78cd51c515e0b62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L12195)

  **Форма вызова [`eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L12195):**

  ```lm2
  image\gpu\sdl\eglQuerySurfacePointerANGLE(input_dpy input_surface input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1439) · [egl.xml:1801](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1801)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70d63d0b9b7ae362).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L12085)

  **Форма вызова [`eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L12085):**

  ```lm2
  image\gpu\sdl\eglSurfaceAttrib(input_dpy input_surface input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L707) · [eglSurfaceAttrib.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSurfaceAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_160c83c84fac4f5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L11986)

  **Форма вызова [`eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L11986):**

  ```lm2
  image\gpu\sdl\eglSwapBuffers(input_dpy input_surface)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L677) · [eglSwapBuffers.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSwapBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8747871c1e17ce7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L12153)

  **Форма вызова [`eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L12153):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersRegion2NOK(input_dpy input_surface input_numRects input_rects)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1992) · [egl.xml:1946](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1946)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0e84e9cad279f4d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L12161)

  **Форма вызова [`eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L12161):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersRegionNOK(input_dpy input_surface input_numRects input_rects)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1984) · [egl.xml:1939](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1939)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24692a229e4d3560).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L12333)

  **Форма вызова [`eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L12333):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersWithDamageEXT(input_dpy input_surface input_rects input_n_rects)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1854) · [egl.xml:1925](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1925)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36eec64f2f201c19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L12341)

  **Форма вызова [`eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L12341):**

  ```lm2
  image\gpu\sdl\eglSwapBuffersWithDamageKHR(input_dpy input_surface input_rects input_n_rects)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1299) · [egl.xml:1932](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1932)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f03df279bd2324a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L12608)

  **Форма вызова [`eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L12608):**

  ```lm2
  image\gpu\sdl\eglSwapInterval(input_dpy input_interval)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L708) · [eglSwapInterval.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSwapInterval.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc74160211de13c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11992)

  **Форма вызова [`eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11992):**

  ```lm2
  image\gpu\sdl\eglUnlockSurfaceKHR(input_dpy input_surface)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b78e2afabd8ad065).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L4493)

  **Форма вызова [`glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L4493):**

  ```lm2
  image\gpu\sdl\glWindowPos2d(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L742) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af9d1d86483c02dd).

  **По теме:** [DevDocs: glWindowPos2d](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L4499)

  **Форма вызова [`glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L4499):**

  ```lm2
  image\gpu\sdl\glWindowPos2dARB(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5218) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b6bd85ad9357dbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L4505)

  **Форма вызова [`glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L4505):**

  ```lm2
  image\gpu\sdl\glWindowPos2dMESA(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9746) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db0bca9f7238e68b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L49581)

  **Форма вызова [`glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L49581):**

  ```lm2
  image\gpu\sdl\glWindowPos2dv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L743) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ace40d6f646bb5bc).

  **По теме:** [DevDocs: glWindowPos2dv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L49587)

  **Форма вызова [`glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L49587):**

  ```lm2
  image\gpu\sdl\glWindowPos2dvARB(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5219) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0b0378399ed71b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49593)

  **Форма вызова [`glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49593):**

  ```lm2
  image\gpu\sdl\glWindowPos2dvMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9747) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5460cb40d831be5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L6769)

  **Форма вызова [`glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L6769):**

  ```lm2
  image\gpu\sdl\glWindowPos2f(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L744) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02952d612169e92e).

  **По теме:** [DevDocs: glWindowPos2f](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L6775)

  **Форма вызова [`glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L6775):**

  ```lm2
  image\gpu\sdl\glWindowPos2fARB(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5220) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_846f27cfb95cc6fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L6781)

  **Форма вызова [`glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L6781):**

  ```lm2
  image\gpu\sdl\glWindowPos2fMESA(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9748) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1b2f2faf058d058).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L50041)

  **Форма вызова [`glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L50041):**

  ```lm2
  image\gpu\sdl\glWindowPos2fv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L745) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_450e592010a2e50b).

  **По теме:** [DevDocs: glWindowPos2fv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L50047)

  **Форма вызова [`glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L50047):**

  ```lm2
  image\gpu\sdl\glWindowPos2fvARB(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5221) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_039af14ffa71c585).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L50053)

  **Форма вызова [`glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L50053):**

  ```lm2
  image\gpu\sdl\glWindowPos2fvMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9749) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53165858bc9d64f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L7541)

  **Форма вызова [`glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L7541):**

  ```lm2
  image\gpu\sdl\glWindowPos2i(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L746) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_902ee04c0b1dda2b).

  **По теме:** [DevDocs: glWindowPos2i](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L7547)

  **Форма вызова [`glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L7547):**

  ```lm2
  image\gpu\sdl\glWindowPos2iARB(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5222) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3e5b0c5852feeee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L7553)

  **Форма вызова [`glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L7553):**

  ```lm2
  image\gpu\sdl\glWindowPos2iMESA(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9750) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_345a92efb0811fd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L50297)

  **Форма вызова [`glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L50297):**

  ```lm2
  image\gpu\sdl\glWindowPos2iv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L747) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_558d646701edb072).

  **По теме:** [DevDocs: glWindowPos2iv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L50303)

  **Форма вызова [`glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L50303):**

  ```lm2
  image\gpu\sdl\glWindowPos2ivARB(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5223) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa4a6b779ba58077).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L50309)

  **Форма вызова [`glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L50309):**

  ```lm2
  image\gpu\sdl\glWindowPos2ivMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9751) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4e0e46fe7f09e7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L7905)

  **Форма вызова [`glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L7905):**

  ```lm2
  image\gpu\sdl\glWindowPos2s(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L748) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ba0e9f83c3ac70b).

  **По теме:** [DevDocs: glWindowPos2s](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L7911)

  **Форма вызова [`glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L7911):**

  ```lm2
  image\gpu\sdl\glWindowPos2sARB(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5224) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf6b11f49c18389e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L7917)

  **Форма вызова [`glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L7917):**

  ```lm2
  image\gpu\sdl\glWindowPos2sMESA(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9752) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c77f9bebff0c405d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L50466)

  **Форма вызова [`glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L50466):**

  ```lm2
  image\gpu\sdl\glWindowPos2sv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L749) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f120445fe018e017).

  **По теме:** [DevDocs: glWindowPos2sv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos2sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L50472)

  **Форма вызова [`glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L50472):**

  ```lm2
  image\gpu\sdl\glWindowPos2svARB(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5225) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c366c909f7046907).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L50478)

  **Форма вызова [`glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L50478):**

  ```lm2
  image\gpu\sdl\glWindowPos2svMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9753) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70a1ead431ea2bf4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L4537)

  **Форма вызова [`glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L4537):**

  ```lm2
  image\gpu\sdl\glWindowPos3d(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L750) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96e8c778a512b3f5).

  **По теме:** [DevDocs: glWindowPos3d](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L4544)

  **Форма вызова [`glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L4544):**

  ```lm2
  image\gpu\sdl\glWindowPos3dARB(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5226) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97d5e34e34a344f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L4551)

  **Форма вызова [`glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L4551):**

  ```lm2
  image\gpu\sdl\glWindowPos3dMESA(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9754) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1195c5702351856).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L49599)

  **Форма вызова [`glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L49599):**

  ```lm2
  image\gpu\sdl\glWindowPos3dv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L751) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90160f55433b0666).

  **По теме:** [DevDocs: glWindowPos3dv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L49605)

  **Форма вызова [`glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L49605):**

  ```lm2
  image\gpu\sdl\glWindowPos3dvARB(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5227) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c3c9c32eab0dd7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49611)

  **Форма вызова [`glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49611):**

  ```lm2
  image\gpu\sdl\glWindowPos3dvMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9755) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70fe03361e5462cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L6813)

  **Форма вызова [`glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L6813):**

  ```lm2
  image\gpu\sdl\glWindowPos3f(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L752) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37a324de5c924af8).

  **По теме:** [DevDocs: glWindowPos3f](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L6820)

  **Форма вызова [`glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L6820):**

  ```lm2
  image\gpu\sdl\glWindowPos3fARB(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5228) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8b9120b36b66873).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L6827)

  **Форма вызова [`glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L6827):**

  ```lm2
  image\gpu\sdl\glWindowPos3fMESA(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9756) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23d5c56b1aad73df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L50059)

  **Форма вызова [`glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L50059):**

  ```lm2
  image\gpu\sdl\glWindowPos3fv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L753) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44dab9b7eecac233).

  **По теме:** [DevDocs: glWindowPos3fv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L50065)

  **Форма вызова [`glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L50065):**

  ```lm2
  image\gpu\sdl\glWindowPos3fvARB(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5229) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf8b3cabfa664709).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L50071)

  **Форма вызова [`glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L50071):**

  ```lm2
  image\gpu\sdl\glWindowPos3fvMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9757) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f292029fbfdcbd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L7585)

  **Форма вызова [`glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L7585):**

  ```lm2
  image\gpu\sdl\glWindowPos3i(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L754) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e30bdab71f4ab56).

  **По теме:** [DevDocs: glWindowPos3i](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L7592)

  **Форма вызова [`glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L7592):**

  ```lm2
  image\gpu\sdl\glWindowPos3iARB(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5230) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c18f88d098da870).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L7599)

  **Форма вызова [`glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L7599):**

  ```lm2
  image\gpu\sdl\glWindowPos3iMESA(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9758) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b5a4e69552e366f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L50315)

  **Форма вызова [`glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L50315):**

  ```lm2
  image\gpu\sdl\glWindowPos3iv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L755) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8654ba83bae63f08).

  **По теме:** [DevDocs: glWindowPos3iv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L50321)

  **Форма вызова [`glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L50321):**

  ```lm2
  image\gpu\sdl\glWindowPos3ivARB(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5231) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efd0bdf137f84726).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L50327)

  **Форма вызова [`glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L50327):**

  ```lm2
  image\gpu\sdl\glWindowPos3ivMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9759) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a01c5b81a7f8929a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L7949)

  **Форма вызова [`glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L7949):**

  ```lm2
  image\gpu\sdl\glWindowPos3s(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L756) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c72e4ca3a47bd11).

  **По теме:** [DevDocs: glWindowPos3s](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L7956)

  **Форма вызова [`glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L7956):**

  ```lm2
  image\gpu\sdl\glWindowPos3sARB(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5232) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bf3ad50b0bb4920).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L7963)

  **Форма вызова [`glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L7963):**

  ```lm2
  image\gpu\sdl\glWindowPos3sMESA(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9760) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe64270083d72eac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L50484)

  **Форма вызова [`glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L50484):**

  ```lm2
  image\gpu\sdl\glWindowPos3sv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L757) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d153fb7dbacfa8bd).

  **По теме:** [DevDocs: glWindowPos3sv](https://devdocs.io/opengl~2.1/glwindowpos.xml#glWindowPos3sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L50490)

  **Форма вызова [`glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L50490):**

  ```lm2
  image\gpu\sdl\glWindowPos3svARB(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5233) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64eea527d6605257).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L50496)

  **Форма вызова [`glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L50496):**

  ```lm2
  image\gpu\sdl\glWindowPos3svMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9761) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d74f39cca44b5ff6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L4603)

  **Форма вызова [`glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L4603):**

  ```lm2
  image\gpu\sdl\glWindowPos4dMESA(input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9762) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9c0b7a10c4c8f89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49616)

  **Форма вызова [`glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L49616):**

  ```lm2
  image\gpu\sdl\glWindowPos4dvMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9763) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eeaef94130e75ac6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L6879)

  **Форма вызова [`glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L6879):**

  ```lm2
  image\gpu\sdl\glWindowPos4fMESA(input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9764) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38273e95e9c9e1c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L50076)

  **Форма вызова [`glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L50076):**

  ```lm2
  image\gpu\sdl\glWindowPos4fvMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9765) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17b0ca8b39600851).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L7637)

  **Форма вызова [`glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L7637):**

  ```lm2
  image\gpu\sdl\glWindowPos4iMESA(input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9766) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e3f3e435c0e1d3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L50332)

  **Форма вызова [`glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L50332):**

  ```lm2
  image\gpu\sdl\glWindowPos4ivMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9767) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d482c19d1246cde4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L8001)

  **Форма вызова [`glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L8001):**

  ```lm2
  image\gpu\sdl\glWindowPos4sMESA(input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9768) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ee7731d9b195fc8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L50501)

  **Форма вызова [`glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L50501):**

  ```lm2
  image\gpu\sdl\glWindowPos4svMESA(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9769) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fce9def3eb6e48e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L23606)

  **Форма вызова [`glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L23606):**

  ```lm2
  image\gpu\sdl\glWindowRectanglesEXT(input_mode input_count input_box)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9375) · [gl.xml:29681](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_374453245da453b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L59119)

  получить информацию о цепочке обмена для следующего прохода рендеринга цепочки обмена, вызывать ровно один раз за frame

  **Форма вызова [`sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L59119):**

  ```lm2
  image\gpu\sokol\sapp_acquire_swapchain()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:15066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15066)

  Источник: [sokol_app.h:2200](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2200) · [sokol_app.h:2201](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2201)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ea5fcb05c0ab645d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_acquire_swapchain](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2201)

- [`image\gpu\sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L58774)

  Android: получить собственный window handle

  **Форма вызова [`sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L58774):**

  ```lm2
  image\gpu\sokol\sapp_android_get_native_window()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:15231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15231)

  Источник: [sokol_app.h:2318](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2318) · [sokol_app.h:2319](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2319)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1caa34253c77e7de).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_android_get_native_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2319)

- [`image\gpu\sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L58780)

  D3D11: получить pointer на object IDXGISwapChain.

  **Форма вызова [`sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L58780):**

  ```lm2
  image\gpu\sokol\sapp_d3d11_get_swap_chain()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:15161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15161)

  Источник: [sokol_app.h:2298](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2298) · [sokol_app.h:2299](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2299)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_56db0f47188acfa0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_d3d11_get_swap_chain](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2299)

- [`image\gpu\sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L58798)

  iOS: получить мостовой pointer на iOS UIWindow.

  **Форма вызова [`sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L58798):**

  ```lm2
  image\gpu\sokol\sapp_ios_get_window()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:15151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15151)

  Источник: [sokol_app.h:2295](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2295) · [sokol_app.h:2296](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2296)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c6812a963cca1085).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_ios_get_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2296)

- [`image\gpu\sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L59013)

  запросить полноэкранный режим

  **Форма вызова [`sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L59013):**

  ```lm2
  image\gpu\sokol\sapp_is_fullscreen()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14753)

  Источник: [sokol_app.h:2227](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2227) · [sokol_app.h:2228](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2228)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a8952dcd462fe061).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_is_fullscreen](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2228)

- [`image\gpu\sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L58804)

  macOS: получить мостовой pointer на macOS NSWindow.

  **Форма вызова [`sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L58804):**

  ```lm2
  image\gpu\sokol\sapp_macos_get_window()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:15141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15141)

  Источник: [sokol_app.h:2293](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2293) · [sokol_app.h:2294](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2294)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cb8db6d5b7fc4ce9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_macos_get_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2294)

<a id="family-context-binding"></a>
### Текущий контекст и нативные дескрипторы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `dpy`, `display` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `ctx`, `draw`, `read`, `surface`, `surf`, `pixmap`, `native_display`, `config`, `configs`, `config_size`, `num_config` | Контекст и поверхности чтения/рисования; config/configs — конфигурация или массив найденных конфигураций с ёмкостью и выходным количеством. |
| `api`, `platform`, `attrib_list`, `context_attributes`, `attribute`, `desc` | Выбираемый API/платформа и параметры контекста или нативного запроса. |
| `image`, `pImage`, `view`, `buffer`, `handle`, `object`, `objectType`, `name`, `names`, `target` | Нативный ресурс, его тип и имя; pImage — выходное место для изображения. |
| `devices`, `max_devices`, `num_devices`, `layers`, `max_layers`, `num_layers`, `ports`, `max_ports`, `num_ports` | Выходные массивы устройств, слоёв или портов, их ёмкости и фактические количества. |
| `formats`, `max_formats`, `num_formats`, `modifiers`, `max_modifiers`, `num_modifiers`, `fourcc`, `external_only` | Поддерживаемые форматы и модификаторы хранения. Массивы сопровождаются ёмкостью и количеством; external_only сообщает ограничение внешними изображениями. |
| `fds`, `num_planes`, `strides`, `offsets`, `stride`, `offset`, `width`, `height` | Дескрипторы плоскостей изображения, их количество, шаги строк и смещения в байтах, размеры изображения. |
| `rates`, `rate_size`, `num_rates`, `numerator`, `denominator` | Частоты обновления: массив и его ёмкость/количество либо дробь numerator/denominator. |
| `frameId`, `timestamp`, `timestamps`, `numTimestamps`, `timeout` | Идентификатор кадра, запрашиваемые временные метки и предел ожидания. Единицы timeout определяются выбранным EGL-методом. |
| `sync`, `stream`, `wait_semaphore`, `signal_semaphore`, `wait_stage_mask` | Объект синхронизации/поток и семафоры ожидания/сигнала; маска задаёт этапы GPU, ожидающие семафор. |
| `external_ref_id`, `external_ref_ids`, `external_win_id`, `display_id` | Идентификаторы ресурсов внешней оконной системы. |
| `get`, `set`, `callback`, `data`, `event`, `flags`, `mode`, `engine`, `aux` | Обработчики интеграции, данные/событие приложения и выбранные флаги/режим обмена. |
| `cursor`, `procname`, `path`, `label`, `layer`, `port`, `format`, `value`, `values`, `size`, `max_size`, `count`, `n`, `num_entries`, `n_rects`, `rects`, `x`, `y` | Курсор, имя нативной функции/объекта или путь; в запросах свойств передаются селектор и место результата, а списки сопровождаются ёмкостью/количеством. |

- [`image\gpu\AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L47062)

  Добавьте набор semaphore синхронизации для текущего frame.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L47062):**

  ```lm2
  image\gpu\sdl\AddVulkanRenderSemaphores(input_renderer input_wait_stage_mask input_wait_semaphore input_signal_semaphore)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:5757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5757)

  Источник: [SDL_render.h:2731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2731) · [SDL_render.h:2759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2759)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff85759048bc7c25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddVulkanRenderSemaphores](https://wiki.libsdl.org/SDL3/SDL_AddVulkanRenderSemaphores) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L49193)

  Получите кодировщик команды Metal для текущего frame.

  **Результат:** `id<MTLRenderCommandEncoder>` в случае успеха или NULL, если средство рендеринга не является средством рендеринга металла или произошла ошибка.

  **Форма вызова [`SDL_GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L49193):**

  ```lm2
  image\gpu\sdl\GetRenderMetalCommandEncoder(input_renderer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:5746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5746)

  Источник: [SDL_render.h:2707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2707) · [SDL_render.h:2728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2728)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e31d5e05cd17a2fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderMetalCommandEncoder](https://wiki.libsdl.org/SDL3/SDL_GetRenderMetalCommandEncoder) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L49200)

  Получите CAMetalLayer, связанный с данным средством визуализации металла.

  **Результат:** `CAMetalLayer *` в случае успеха или NULL, если средство рендеринга не является средством рендеринга металла.

  **Форма вызова [`SDL_GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L49200):**

  ```lm2
  image\gpu\sdl\GetRenderMetalLayer(input_renderer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:5735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5735)

  Источник: [SDL_render.h:2689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2689) · [SDL_render.h:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2705)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69a13b30f640408d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderMetalLayer](https://wiki.libsdl.org/SDL3/SDL_GetRenderMetalLayer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L10165)

  Получите pointer на резервный CAMetalLayer для данного представления.

  **Результат:** pointer.

  **Форма вызова [`SDL_Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L10165):**

  ```lm2
  image\gpu\sdl\Metal_GetLayer(input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_video.c:6443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6443)

  Источник: [SDL_metal.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_metal.h#L93) · [SDL_metal.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_metal.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ff9d1a675b80aa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Metal_GetLayer](https://wiki.libsdl.org/SDL3/SDL_Metal_GetLayer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L49341)

  Получите расширения instance Vulkan, необходимые для vkCreateInstance.

  **Результат:** array string имен расширений в случае успеха, NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L49341):**

  ```lm2
  image\gpu\sdl\Vulkan_GetInstanceExtensions(input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_video.c:6327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6327)

  Источник: [SDL_vulkan.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L178) · [SDL_vulkan.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da331fce399f40c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_GetInstanceExtensions](https://wiki.libsdl.org/SDL3/SDL_Vulkan_GetInstanceExtensions) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L48870)

  Получите адрес function `vkGetInstanceProcAddr`.

  **Результат:** pointer function для `vkGetInstanceProcAddr` или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L48870):**

  ```lm2
  image\gpu\sdl\Vulkan_GetVkGetInstanceProcAddr()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_video.c:6298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6298)

  Источник: [SDL_vulkan.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L135) · [SDL_vulkan.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5feaaa2a1cf5798).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_GetVkGetInstanceProcAddr](https://wiki.libsdl.org/SDL3/SDL_Vulkan_GetVkGetInstanceProcAddr) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L11067)

  Динамически загружайте библиотеку loader Vulkan.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L11067):**

  ```lm2
  image\gpu\sdl\Vulkan_LoadLibrary(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_video.c:6274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6274)

  Источник: [SDL_vulkan.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L83) · [SDL_vulkan.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13a030c667f565b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_LoadLibrary](https://wiki.libsdl.org/SDL3/SDL_Vulkan_LoadLibrary) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L48895)

  Выгрузите библиотеку Vulkan, ранее загруженную SDL_Vulkan_LoadLibrary().

  **Форма вызова [`SDL_Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L48895):**

  ```lm2
  image\gpu\sdl\Vulkan_UnloadLibrary()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_video.c:6311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6311)

  Источник: [SDL_vulkan.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L156) · [SDL_vulkan.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_vulkan.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c06199c5d4f35b81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vulkan](https://ru.wikipedia.org/wiki/Vulkan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Vulkan_UnloadLibrary](https://wiki.libsdl.org/SDL3/SDL_Vulkan_UnloadLibrary) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L3268)

  **Форма вызова [`eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L3268):**

  ```lm2
  image\gpu\sdl\eglBindAPI(input_api)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L751) · [eglBindAPI.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglBindAPI.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02ff8a4d25b10983).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L12036)

  **Форма вызова [`eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L12036):**

  ```lm2
  image\gpu\sdl\eglBindTexImage(input_dpy input_surface input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L705) · [eglBindTexImage.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglBindTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acdd6a7035213800).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12837)

  **Форма вызова [`eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12837):**

  ```lm2
  image\gpu\sdl\eglBindWaylandDisplayWL(input_dpy input_display)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2333) · [egl.xml:2033](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2033)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28e82c32f1599d79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L12825)

  **Форма вызова [`eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L12825):**

  ```lm2
  image\gpu\sdl\eglChooseConfig(input_dpy input_attrib_list input_configs input_config_size input_num_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L657) · [eglChooseConfig.xml:55](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglChooseConfig.xml#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b67e40ca8786a7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12496)

  **Форма вызова [`eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12496):**

  ```lm2
  image\gpu\sdl\eglClientSignalSyncEXT(input_dpy input_sync input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1496)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cf1637caff23144).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L12466)

  **Форма вызова [`eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L12466):**

  ```lm2
  image\gpu\sdl\eglClientWaitSync(input_dpy input_sync input_flags input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L853) · [egl.xml:1167](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_99d9b2d8d7cf793d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12420)

  **Форма вызова [`eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12420):**

  ```lm2
  image\gpu\sdl\eglClientWaitSyncKHR(input_dpy input_sync input_flags input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1010) · [egl.xml:1174](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73e4648a7988e49d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12885)

  **Форма вызова [`eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12885):**

  ```lm2
  image\gpu\sdl\eglClientWaitSyncNV(input_sync input_flags input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2280) · [egl.xml:1182](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3640ea2667cd59d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12967)

  **Форма вызова [`eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12967):**

  ```lm2
  image\gpu\sdl\eglCompositorSetContextAttributesEXT(input_external_ref_id input_context_attributes input_num_entries)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1515) · [egl.xml:2000](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e66565d37613f046).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L48245)

  **Форма вызова [`eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L48245):**

  ```lm2
  image\gpu\sdl\eglCompositorSetContextListEXT(input_external_ref_ids input_num_entries)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1514) · [egl.xml:1995](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2cfdd9b639b12574).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L3321)

  **Форма вызова [`eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L3321):**

  ```lm2
  image\gpu\sdl\eglCompositorSetSizeEXT(input_external_win_id input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1519) · [egl.xml:2022](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2022)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24b4406c7edf4399).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L12006)

  **Форма вызова [`eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L12006):**

  ```lm2
  image\gpu\sdl\eglCopyBuffers(input_dpy input_surface input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L658)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c37e95e2b34b0d90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L11139)

  **Форма вызова [`eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L11139):**

  ```lm2
  image\gpu\sdl\eglDebugMessageControlKHR(input_callback input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L981) · [egl.xml:1342](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98571b849c3c91b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L12376)

  **Форма вызова [`eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L12376):**

  ```lm2
  image\gpu\sdl\eglDupNativeFenceFDANDROID(input_dpy input_sync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1407)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f7cd0661362d713).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11515)

  **Форма вызова [`eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11515):**

  ```lm2
  image\gpu\sdl\eglExportDMABUFImageMESA(input_dpy input_image input_fds input_strides input_offsets)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1956) · [egl.xml:1393](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1393)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_352ca68283566aa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L11533)

  **Форма вызова [`eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L11533):**

  ```lm2
  image\gpu\sdl\eglExportDMABUFImageQueryMESA(input_dpy input_image input_fourcc input_num_planes input_modifiers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1955) · [egl.xml:1401](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3de6e5d21d1d9b4b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11497)

  **Форма вызова [`eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11497):**

  ```lm2
  image\gpu\sdl\eglExportDRMImageMESA(input_dpy input_image input_name input_handle input_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1946) · [egl.xml:1409](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc99abc5b933bb6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L3218)

  **Форма вызова [`eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L3218):**

  ```lm2
  image\gpu\sdl\eglFenceNV(input_sync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2279)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e8d2965dcf8c0be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L12179)

  **Форма вызова [`eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L12179):**

  ```lm2
  image\gpu\sdl\eglGetCompositorTimingANDROID(input_dpy input_surface input_numTimestamps input_names input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1378) · [egl.xml:1595](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_094b715e8147cc7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L12056)

  **Форма вызова [`eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L12056):**

  ```lm2
  image\gpu\sdl\eglGetCompositorTimingSupportedANDROID(input_dpy input_surface input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1377) · [egl.xml:1589](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_463b11863bb588ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L11266)

  **Форма вызова [`eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L11266):**

  ```lm2
  image\gpu\sdl\eglGetConfigAttrib(input_dpy input_config input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L665) · [eglGetConfigAttrib.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetConfigAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c8d39630269c996).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L12706)

  **Форма вызова [`eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L12706):**

  ```lm2
  image\gpu\sdl\eglGetConfigs(input_dpy input_configs input_config_size input_num_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L666) · [eglGetConfigs.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetConfigs.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7adc493f897365f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L48489)

  **Форма вызова [`eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L48489):**

  ```lm2
  image\gpu\sdl\eglGetCurrentContext()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_egl.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L787)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab5a3a363a74aa45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L48497)

  **Форма вызова [`eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L48497):**

  ```lm2
  image\gpu\sdl\eglGetCurrentDisplay()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_egl.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L667)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54ee7147a83a1121).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L3083)

  **Форма вызова [`eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L3083):**

  ```lm2
  image\gpu\sdl\eglGetDisplay(input_display_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L669) · [egl.xml:1445](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1445)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e3275b578cadc97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L3014)

  **Форма вызова [`eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L3014):**

  ```lm2
  image\gpu\sdl\eglGetDisplayDriverConfig(input_dpy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1975)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42c148a00f9aca83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L3023)

  **Форма вызова [`eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L3023):**

  ```lm2
  image\gpu\sdl\eglGetDisplayDriverName(input_dpy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1976)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91854af948eca44e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetError`](../../docs/core_catalog/bindings/image.lm2#L48513)

  **Форма вызова [`eglGetError`](../../docs/core_catalog/bindings/image.lm2#L48513):**

  ```lm2
  image\gpu\sdl\eglGetError()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_egl.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L670)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e85821253b9e5969).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L12069)

  **Форма вызова [`eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L12069):**

  ```lm2
  image\gpu\sdl\eglGetFrameTimestampSupportedANDROID(input_dpy input_surface input_timestamp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1380) · [egl.xml:1609](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5197d802c32c6150).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L12229)

  **Форма вызова [`eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L12229):**

  ```lm2
  image\gpu\sdl\eglGetFrameTimestampsANDROID(input_dpy input_surface input_frameId input_numTimestamps input_timestamps input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1381) · [egl.xml:1615](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5aa11ab7f5dd62c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L12289)

  **Форма вызова [`eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L12289):**

  ```lm2
  image\gpu\sdl\eglGetMscRateANGLE(input_dpy input_surface input_numerator input_denominator)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1451) · [egl.xml:1460](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a59b65810a58003f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L50734)

  **Форма вызова [`eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L50734):**

  ```lm2
  image\gpu\sdl\eglGetNativeClientBufferANDROID(input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1390) · [egl.xml:1467](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c5d4deb6204f75b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L12303)

  **Форма вызова [`eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L12303):**

  ```lm2
  image\gpu\sdl\eglGetNextFrameIdANDROID(input_dpy input_surface input_frameId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1379) · [egl.xml:1603](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b4f8eb1a017d47a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L12762)

  **Форма вызова [`eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L12762):**

  ```lm2
  image\gpu\sdl\eglGetOutputLayersEXT(input_dpy input_attrib_list input_layers input_max_layers input_num_layers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1717) · [egl.xml:1471](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfa941e5d1410ce4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L12780)

  **Форма вызова [`eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L12780):**

  ```lm2
  image\gpu\sdl\eglGetOutputPortsEXT(input_dpy input_attrib_list input_ports input_max_ports input_num_ports)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1718) · [egl.xml:1479](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64c68904a6b7749e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L12913)

  **Форма вызова [`eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L12913):**

  ```lm2
  image\gpu\sdl\eglGetPlatformDisplay(input_platform input_native_display input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L857) · [eglGetPlatformDisplay.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetPlatformDisplay.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9432aca6bfeb9bbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L12927)

  **Форма вызова [`eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L12927):**

  ```lm2
  image\gpu\sdl\eglGetPlatformDisplayEXT(input_platform input_native_display input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1754) · [egl.xml:1493](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1493)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21909c6637748dac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L11076)

  **Форма вызова [`eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L11076):**

  ```lm2
  image\gpu\sdl\eglGetProcAddress(input_procname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L671) · [egl.xml:1499](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1499)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52d0bdfee9a587d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11704)

  **Форма вызова [`eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L11704):**

  ```lm2
  image\gpu\sdl\eglGetStreamFileDescriptorKHR(input_dpy input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1254)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d67df6de337c54e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L12482)

  **Форма вызова [`eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L12482):**

  ```lm2
  image\gpu\sdl\eglGetSyncAttrib(input_dpy input_sync input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L854) · [egl.xml:1508](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6410fe2e956a774a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12436)

  **Форма вызова [`eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12436):**

  ```lm2
  image\gpu\sdl\eglGetSyncAttribKHR(input_dpy input_sync input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1011) · [egl.xml:1515](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1515)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_724b889b7a70ce6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12899)

  **Форма вызова [`eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12899):**

  ```lm2
  image\gpu\sdl\eglGetSyncAttribNV(input_sync input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2282) · [egl.xml:1522](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc6045eb88ee89cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L48521)

  **Форма вызова [`eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L48521):**

  ```lm2
  image\gpu\sdl\eglGetSystemTimeFrequencyNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_egl.h:2294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2294)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5844014b1a6080c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L48526)

  **Форма вызова [`eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L48526):**

  ```lm2
  image\gpu\sdl\eglGetSystemTimeNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_egl.h:2295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2295)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31568d14dd3f5e8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L12540)

  **Форма вызова [`eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L12540):**

  ```lm2
  image\gpu\sdl\eglLabelObjectKHR(input_display input_objectType input_object input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L983) · [egl.xml:1540](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b1c41703cb9110d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L12022)

  **Форма вызова [`eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L12022):**

  ```lm2
  image\gpu\sdl\eglMakeCurrent(input_dpy input_draw input_read input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L673) · [eglMakeCurrent.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglMakeCurrent.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_774ae5dfcc26c862).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11575)

  **Форма вызова [`eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11575):**

  ```lm2
  image\gpu\sdl\eglOutputLayerAttribEXT(input_dpy input_layer input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1719) · [egl.xml:1560](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1560)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca433c8c33a43473).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11621)

  **Форма вызова [`eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11621):**

  ```lm2
  image\gpu\sdl\eglOutputPortAttribEXT(input_dpy input_port input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1722) · [egl.xml:1567](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4430342bed1c90ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L12105)

  **Форма вызова [`eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L12105):**

  ```lm2
  image\gpu\sdl\eglPostSubBufferNV(input_dpy input_surface input_x input_y input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2064) · [egl.xml:1574](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37d04b1e6e173cc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L48505)

  **Форма вызова [`eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L48505):**

  ```lm2
  image\gpu\sdl\eglQueryAPI()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_egl.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L752)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ed0edb11bff6bbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L11444)

  **Форма вызова [`eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L11444):**

  ```lm2
  image\gpu\sdl\eglQueryContext(input_dpy input_ctx input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L674) · [eglQueryContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQueryContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98f121e519c96138).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L12939)

  **Форма вызова [`eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L12939):**

  ```lm2
  image\gpu\sdl\eglQueryDebugKHR(input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L982) · [egl.xml:1634](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1634)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06f5f8f3304237e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11183)

  **Форма вызова [`eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11183):**

  ```lm2
  image\gpu\sdl\eglQueryDeviceAttribEXT(input_device input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1548) · [egl.xml:1639](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1639)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f4e8a32203bb723).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L11169)

  **Форма вызова [`eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L11169):**

  ```lm2
  image\gpu\sdl\eglQueryDeviceBinaryEXT(input_device input_name input_max_size input_value input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1583) · [egl.xml:2085](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2085)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc87f8bc8e3115f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11151)

  **Форма вызова [`eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11151):**

  ```lm2
  image\gpu\sdl\eglQueryDeviceStringEXT(input_device input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1549) · [egl.xml:1645](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1645)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28d6363a7fee9a95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L12953)

  **Форма вызова [`eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L12953):**

  ```lm2
  image\gpu\sdl\eglQueryDevicesEXT(input_max_devices input_devices input_num_devices)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1550) · [egl.xml:1650](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_584dc2cdc15921d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L12654)

  **Форма вызова [`eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L12654):**

  ```lm2
  image\gpu\sdl\eglQueryDisplayAttribEXT(input_dpy input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1551) · [egl.xml:1656](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1656)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a9bcc98d12ec94e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12674)

  **Форма вызова [`eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L12674):**

  ```lm2
  image\gpu\sdl\eglQueryDisplayAttribKHR(input_dpy input_name input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L992) · [egl.xml:1663](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1663)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5752b2c7fe9ebaa0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12661)

  **Форма вызова [`eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L12661):**

  ```lm2
  image\gpu\sdl\eglQueryDisplayAttribNV(input_dpy input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2183) · [egl.xml:1669](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1669)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd4ebbb615eafef9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L12690)

  **Форма вызова [`eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L12690):**

  ```lm2
  image\gpu\sdl\eglQueryDmaBufFormatsEXT(input_dpy input_max_formats input_formats input_num_formats)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1677) · [egl.xml:1676](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d79880b85aa41c4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L12640)

  **Форма вызова [`eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L12640):**

  ```lm2
  image\gpu\sdl\eglQueryDmaBufModifiersEXT(input_dpy input_format input_max_modifiers input_modifiers input_external_only input_num_modifiers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1678) · [egl.xml:1683](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1683)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8705e521907f6d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L12718)

  **Форма вызова [`eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L12718):**

  ```lm2
  image\gpu\sdl\eglQueryNativeDisplayNV(input_dpy input_display_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2049) · [egl.xml:1692](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6215f27a607ce014).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L12243)

  **Форма вызова [`eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L12243):**

  ```lm2
  image\gpu\sdl\eglQueryNativePixmapNV(input_dpy input_surf input_pixmap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2051) · [egl.xml:1697](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1697)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71c8724274c6dd3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11591)

  **Форма вызова [`eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11591):**

  ```lm2
  image\gpu\sdl\eglQueryOutputLayerAttribEXT(input_dpy input_layer input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1720) · [egl.xml:1709](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1709)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13614f7fff67564b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11559)

  **Форма вызова [`eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11559):**

  ```lm2
  image\gpu\sdl\eglQueryOutputLayerStringEXT(input_dpy input_layer input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1721) · [egl.xml:1716](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1716)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_225c3c5823455319).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11637)

  **Форма вызова [`eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11637):**

  ```lm2
  image\gpu\sdl\eglQueryOutputPortAttribEXT(input_dpy input_port input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1723) · [egl.xml:1722](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1722)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42cd17d55b4c5b7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11605)

  **Форма вызова [`eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L11605):**

  ```lm2
  image\gpu\sdl\eglQueryOutputPortStringEXT(input_dpy input_port input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1724) · [egl.xml:1729](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05c074c60018df34).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11822)

  **Форма вызова [`eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11822):**

  ```lm2
  image\gpu\sdl\eglQueryStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1224) · [egl.xml:1742](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1742)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c6fea6b29387086).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L11752)

  **Форма вызова [`eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L11752):**

  ```lm2
  image\gpu\sdl\eglQueryStreamConsumerEventNV(input_dpy input_stream input_timeout input_event input_aux)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2090) · [egl.xml:2063](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2063)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b94d2788741d4a2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11854)

  **Форма вызова [`eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11854):**

  ```lm2
  image\gpu\sdl\eglQueryStreamKHR(input_dpy input_stream input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1207) · [egl.xml:1735](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1735)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29d89e5146fe58d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11806)

  **Форма вызова [`eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11806):**

  ```lm2
  image\gpu\sdl\eglQueryStreamMetadataNV(input_dpy input_stream input_name input_n input_offset input_size input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2185) · [egl.xml:1749](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff61588a7d636219).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L11838)

  **Форма вызова [`eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L11838):**

  ```lm2
  image\gpu\sdl\eglQueryStreamTimeKHR(input_dpy input_stream input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1269) · [egl.xml:1759](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1759)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f3d4cb47dd5097d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L11870)

  **Форма вызова [`eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L11870):**

  ```lm2
  image\gpu\sdl\eglQueryStreamu64KHR(input_dpy input_stream input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1208) · [egl.xml:1766](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1766)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04b0e0acb9ff515e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L12620)

  **Форма вызова [`eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L12620):**

  ```lm2
  image\gpu\sdl\eglQueryString(input_dpy input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L675) · [eglQueryString.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQueryString.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee52b00a4ce4a142).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L11350)

  **Форма вызова [`eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L11350):**

  ```lm2
  image\gpu\sdl\eglQuerySupportedCompressionRatesEXT(input_dpy input_config input_attrib_list input_rates input_rate_size input_num_rates)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1846) · [egl.xml:1778](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04ed6e04b8567fcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L12859)

  **Форма вызова [`eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L12859):**

  ```lm2
  image\gpu\sdl\eglQueryWaylandBufferWL(input_dpy input_buffer input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2335) · [egl.xml:2043](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2043)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8791fc6d52033524).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L11669)

  **Форма вызова [`eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L11669):**

  ```lm2
  image\gpu\sdl\eglResetStreamNV(input_dpy input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3bb42adc307cbad4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11651)

  **Форма вызова [`eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11651):**

  ```lm2
  image\gpu\sdl\eglSetBlobCacheFuncsANDROID(input_dpy input_set input_get)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1327) · [egl.xml:1822](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1822)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a52b91bb2a20eb56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L12273)

  **Форма вызова [`eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L12273):**

  ```lm2
  image\gpu\sdl\eglSetDamageRegionKHR(input_dpy input_surface input_rects input_n_rects)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1135) · [egl.xml:1828](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1828)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c794fb7758c7ad8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11768)

  **Форма вызова [`eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11768):**

  ```lm2
  image\gpu\sdl\eglSetStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1223) · [egl.xml:1835](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46eb99aacb8c6adc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11906)

  **Форма вызова [`eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L11906):**

  ```lm2
  image\gpu\sdl\eglSetStreamMetadataNV(input_dpy input_stream input_n input_offset input_size input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2184) · [egl.xml:1842](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1842)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5decf05daf5e8cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12390)

  **Форма вызова [`eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12390):**

  ```lm2
  image\gpu\sdl\eglSignalSyncKHR(input_dpy input_sync input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1175) · [egl.xml:1851](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1851)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4ef8b4a12aaf0dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12871)

  **Форма вызова [`eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L12871):**

  ```lm2
  image\gpu\sdl\eglSignalSyncNV(input_sync input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2281) · [egl.xml:1857](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1857)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_390c0be95c56aff9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L11940)

  **Форма вызова [`eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L11940):**

  ```lm2
  image\gpu\sdl\eglStreamAcquireImageNV(input_dpy input_stream input_pImage input_sync)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2091)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b219ae3fbf269aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11784)

  **Форма вызова [`eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11784):**

  ```lm2
  image\gpu\sdl\eglStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1206) · [egl.xml:1862](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1862)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f6aa49eb42bf131).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11954)

  **Форма вызова [`eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11954):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerAcquireAttribKHR(input_dpy input_stream input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1225)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_855233d3db5f5daf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L11675)

  **Форма вызова [`eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L11675):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerAcquireKHR(input_dpy input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1240)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67d99719f59b49b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L11961)

  **Форма вызова [`eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L11961):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerGLTextureExternalAttribsNV(input_dpy input_stream input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_47baf6dd795c2636).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L11681)

  **Форма вызова [`eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L11681):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerGLTextureExternalKHR(input_dpy input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1239)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8afed72a0428db1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L11734)

  **Форма вызова [`eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L11734):**

  ```lm2
  image\gpu\sdl\eglStreamConsumerOutputEXT(input_dpy input_stream input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1800) · [egl.xml:1891](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b94ffe1c6133cb1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L11693)

  **Форма вызова [`eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L11693):**

  ```lm2
  image\gpu\sdl\eglStreamFlushNV(input_dpy input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2153)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d464b27844a3761).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L11924)

  **Форма вызова [`eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L11924):**

  ```lm2
  image\gpu\sdl\eglStreamImageConsumerConnectNV(input_dpy input_stream input_num_modifiers input_modifiers input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2089) · [egl.xml:2055](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d65b5f934b4b85a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L3005)

  **Форма вызова [`eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L3005):**

  ```lm2
  image\gpu\sdl\eglTerminate(input_dpy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L678) · [eglTerminate.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglTerminate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_633462e1bcea5d1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12843)

  **Форма вызова [`eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L12843):**

  ```lm2
  image\gpu\sdl\eglUnbindWaylandDisplayWL(input_dpy input_display)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L2334) · [egl.xml:2038](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2038)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfba6186f9744452).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12503)

  **Форма вызова [`eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L12503):**

  ```lm2
  image\gpu\sdl\eglUnsignalSyncEXT(input_dpy input_sync input_attrib_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1862)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ea7329d53a067c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L48476)

  **Форма вызова [`eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L48476):**

  ```lm2
  image\gpu\sdl\eglWaitClient()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_egl.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L755)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3205d64c8342ab79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L48481)

  **Форма вызова [`eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L48481):**

  ```lm2
  image\gpu\sdl\eglWaitGL()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_egl.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L679)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e53c107c7874eeaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L3288)

  **Форма вызова [`eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L3288):**

  ```lm2
  image\gpu\sdl\eglWaitNative(input_engine)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L680) · [eglWaitNative.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglWaitNative.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_769e33f6e30797e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L12450)

  **Форма вызова [`eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L12450):**

  ```lm2
  image\gpu\sdl\eglWaitSync(input_dpy input_sync input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L860) · [egl.xml:1983](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7357477a05f92287).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12404)

  **Форма вызова [`eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L12404):**

  ```lm2
  image\gpu\sdl\eglWaitSyncKHR(input_dpy input_sync input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_egl.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_egl.h#L1312) · [egl.xml:1989](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69e5607e8ffac7ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L58768)

  Android: получить собственный handle активности

  **Форма вызова [`sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L58768):**

  ```lm2
  image\gpu\sokol\sapp_android_get_native_activity()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:15221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15221)

  Источник: [sokol_app.h:2316](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2316) · [sokol_app.h:2317](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2317)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0dc38fbfb164aaeb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_android_get_native_activity](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2317)

- [`image\gpu\sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L58269)

  свяжите собственное изображение курсора мыши с записью перечисления sapp_mouse_cursor

  **Форма вызова [`sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L58269):**

  ```lm2
  image\gpu\sokol\sapp_bind_mouse_cursor_image(input_cursor input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_app.h:14823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14823)

  Источник: [sokol_app.h:2243](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2243) · [sokol_app.h:2244](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2244)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4280226fe6e1f2d1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_bind_mouse_cursor_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2244)

- [`image\gpu\sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L58786)

  EGL: получить object EGLContext

  **Форма вызова [`sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L58786):**

  ```lm2
  image\gpu\sokol\sapp_egl_get_context()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14728)

  Источник: [sokol_app.h:2283](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2283) · [sokol_app.h:2284](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2284)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_88a795716111079c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_egl_get_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2284)

- [`image\gpu\sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L58792)

  EGL: получить object EGLDisplay

  **Форма вызова [`sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L58792):**

  ```lm2
  image\gpu\sokol\sapp_egl_get_display()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14717)

  Источник: [sokol_app.h:2281](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2281) · [sokol_app.h:2282](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2282)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2e1b6fe12d0bd646).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_egl_get_display](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2282)

<a id="family-context-input"></a>
### Курсор и ввод

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс касания в текущем событии. |
| `lock` | Блокировка курсора, его видимость и выбранная форма. |
| `request`, `str` | Запрос доступа к перетаскиваемому файлу либо текст буфера обмена. |

- [`image\gpu\sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L58759)

  прочитать string из буфера обмена (обычно во время SAPP_EVENTTYPE_CLIPBOARD_PASTED)

  **Форма вызова [`sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L58759):**

  ```lm2
  image\gpu\sokol\sapp_get_clipboard_string()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14914)

  Источник: [sokol_app.h:2267](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2267) · [sokol_app.h:2268](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2268)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f719405f94d55f13).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_get_clipboard_string](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2268)

- [`image\gpu\sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L57690)

  получает пути к удаленным файлам

  **Форма вызова [`sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L57690):**

  ```lm2
  image\gpu\sokol\sapp_get_dropped_file_path(input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_app.h:14979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14979)

  Источник: [sokol_app.h:2275](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2275) · [sokol_app.h:2276](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2276)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f67e8a425105e334).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_get_dropped_file_path](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2276)

- [`image\gpu\sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L59095)

  получить текущий type курсора мыши

  **Форма вызова [`sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L59095):**

  ```lm2
  image\gpu\sokol\sapp_get_mouse_cursor()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14819)

  Источник: [sokol_app.h:2241](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2241) · [sokol_app.h:2242](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2242)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_37d26a94174446af).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_get_mouse_cursor](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2242)

- [`image\gpu\sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L58933)

  получает общее количество удаленных файлов (после события SAPP_EVENTTYPE_FILES_DROPPED)

  **Форма вызова [`sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L58933):**

  ```lm2
  image\gpu\sokol\sapp_get_num_dropped_files()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14972)

  Источник: [sokol_app.h:2273](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2273) · [sokol_app.h:2274](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2274)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4a53f0adacf3d09f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_get_num_dropped_files](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2274)

- [`image\gpu\sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L59614)

  HTML5: асинхронно загружать содержимое переброшенного файла.

  **Форма вызова [`sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L59614):**

  ```lm2
  image\gpu\sokol\sapp_html5_fetch_dropped_file(input_request)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_app.h:15004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15004)

  Источник: [sokol_app.h:2290](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2290) · [sokol_app.h:2291](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2291)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f9c702824701754a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_html5_fetch_dropped_file](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2291)

- [`image\gpu\sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L57712)

  HTML5: получить размер переброшенного файла в byte.

  **Форма вызова [`sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L57712):**

  ```lm2
  image\gpu\sokol\sapp_html5_get_dropped_file_size(input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_app.h:14991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14991)

  Источник: [sokol_app.h:2288](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2288) · [sokol_app.h:2289](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2289)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_083771a9cc950cc0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_html5_get_dropped_file_size](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2289)

- [`image\gpu\sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L59025)

  вернуть true, если в данный момент отображается экранная клавиатура мобильного устройства

  **Форма вызова [`sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L59025):**

  ```lm2
  image\gpu\sokol\sapp_keyboard_shown()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14749)

  Источник: [sokol_app.h:2225](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2225) · [sokol_app.h:2226](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2226)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_09b7d6954ccbf63e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_keyboard_shown](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2226)

- [`image\gpu\sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L58734)

  включить/выключить режим lock pointer мыши

  **Форма вызова [`sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L58734):**

  ```lm2
  image\gpu\sokol\sapp_lock_mouse(input_lock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_app.h:14794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14794)

  Источник: [sokol_app.h:2235](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2235) · [sokol_app.h:2236](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2236)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ba882ce11468e55a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_lock_mouse](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2236)

- [`image\gpu\sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L59031)

  возвращает true, если находится в режиме lock pointer мыши (это может переключиться через несколько frame)

  **Форма вызова [`sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L59031):**

  ```lm2
  image\gpu\sokol\sapp_mouse_locked()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14808)

  Источник: [sokol_app.h:2237](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2237) · [sokol_app.h:2238](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2238)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_855b2eeaa5fe6064).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_mouse_locked](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2238)

- [`image\gpu\sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L59037)

  показать или скрыть курсор мыши

  **Форма вызова [`sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L59037):**

  ```lm2
  image\gpu\sokol\sapp_mouse_shown()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14790)

  Источник: [sokol_app.h:2233](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2233) · [sokol_app.h:2234](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2234)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6c5c5270c1bb6cbc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_mouse_shown](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2234)

- [`image\gpu\sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L56681)

  записать string в буфер обмена

  **Форма вызова [`sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L56681):**

  ```lm2
  image\gpu\sokol\sapp_set_clipboard_string(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_app.h:14895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14895)

  Источник: [sokol_app.h:2265](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2265) · [sokol_app.h:2266](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2266)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8876c61ce2715fb6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_set_clipboard_string](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2266)

<a id="family-context-properties"></a>
### Параметры окна и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `window` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `desc`, `props` | Настройки приложения/окна, объект свойств и описание значков окна. |
| `format_flags`, `texture`, `name` | Проверяемые форматы GPU, текстура или имя запрашиваемой возможности/драйвера. |

- [`image\gpu\GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L10239)

  Проверяет поддержку среды выполнения GPU.

  **Результат:** true, если поддерживается, и false в противном случае.

  **Форма вызова [`SDL_GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L10239):**

  ```lm2
  image\gpu\sdl\GPUSupportsProperties(input_props)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-685)

  Источник: [SDL_gpu.h:2217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2217) · [SDL_gpu.h:2227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad759623fa6b061e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GPUSupportsProperties](https://wiki.libsdl.org/SDL3/SDL_GPUSupportsProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L45616)

  Проверяет поддержку среды выполнения GPU.

  **Результат:** true, если поддерживается, и false в противном случае.

  **Форма вызова [`SDL_GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L45616):**

  ```lm2
  image\gpu\sdl\GPUSupportsShaderFormats(input_format_flags input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-668)

  Источник: [SDL_gpu.h:2200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2200) · [SDL_gpu.h:2213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d2ba5973fde80cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GPUSupportsShaderFormats](https://wiki.libsdl.org/SDL3/SDL_GPUSupportsShaderFormats) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L49055)

  Возвращает имя серверной части, использованной для создания context GPU.

  **Результат:** имя драйвера устройства или NULL в случае ошибки.

  **Форма вызова [`SDL_GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L49055):**

  ```lm2
  image\gpu\sdl\GetGPUDeviceDriver(input_device)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-781)

  Источник: [SDL_gpu.h:2467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2467) · [SDL_gpu.h:2475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2475)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb87f3ac1dcc4be0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetGPUDeviceDriver](https://wiki.libsdl.org/SDL3/SDL_GetGPUDeviceDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L49044)

  Получите свойства, связанные с устройством GPU.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L49044):**

  ```lm2
  image\gpu\sdl\GetGPUDeviceProperties(input_device)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_gpu.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-793)

  Источник: [SDL_gpu.h:2488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2488) · [SDL_gpu.h:2590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2590)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a88584c9abe50328).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetGPUDeviceProperties](https://wiki.libsdl.org/SDL3/SDL_GetGPUDeviceProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L49212)

  Верните устройство GPU, используемое средством рендеринга.

  **Результат:** устройство GPU, используемое средством рендеринга, или NULL, если средство рендеринга не является средством рендеринга GPU; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L49212):**

  ```lm2
  image\gpu\sdl\GetGPURendererDevice(input_renderer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1306)

  Источник: [SDL_render.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L389) · [SDL_render.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27184c2d7def8607).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetGPURendererDevice](https://wiki.libsdl.org/SDL3/SDL_GetGPURendererDevice) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L49328)

  Получите средство визуализации, связанное с окном.

  **Результат:** context рендеринга в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L49328):**

  ```lm2
  image\gpu\sdl\GetRenderer(input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1339)

  Источник: [SDL_render.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L423) · [SDL_render.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_118141c35c2b3609).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderer](https://wiki.libsdl.org/SDL3/SDL_GetRenderer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L49290)

  Получите средство визуализации, создавшее SDL_Texture.

  **Результат:** pointer на SDL_Renderer, создавший texture, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L49290):**

  ```lm2
  image\gpu\sdl\GetRendererFromTexture(input_texture)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1905)

  Источник: [SDL_render.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L966) · [SDL_render.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L977)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63578cd71f6d8a33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRendererFromTexture](https://wiki.libsdl.org/SDL3/SDL_GetRendererFromTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L49141)

  Получите имя рендерера.

  **Результат:** имя выбранного рендерера или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L49141):**

  ```lm2
  image\gpu\sdl\GetRendererName(input_renderer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1350)

  Источник: [SDL_render.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L449) · [SDL_render.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3cf8819ad0d6a20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRendererName](https://wiki.libsdl.org/SDL3/SDL_GetRendererName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L49130)

  Получите свойства, связанные с средством визуализации.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L49130):**

  ```lm2
  image\gpu\sdl\GetRendererProperties(input_renderer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_render.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1357)

  Источник: [SDL_render.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L465) · [SDL_render.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d3c9f24319558dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRendererProperties](https://wiki.libsdl.org/SDL3/SDL_GetRendererProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L59356)

  отменить ожидающий выход (когда получен SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L59356):**

  ```lm2
  image\gpu\sokol\sapp_cancel_quit()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14882)

  Источник: [sokol_app.h:2253](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2253) · [sokol_app.h:2254](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2254)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_20d3718a1efdda46).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_cancel_quit](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2254)

- [`image\gpu\sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L59104)

  получить format пикселей цветового framebuffer по умолчанию

  **Форма вызова [`sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L59104):**

  ```lm2
  image\gpu\sokol\sapp_color_format()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14632)

  Источник: [sokol_app.h:2213](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2213) · [sokol_app.h:2214](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2214)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c82c74ae38032841).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_color_format](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2214)

- [`image\gpu\sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L59110)

  получить format пикселей глубины framebuffer по умолчанию

  **Форма вызова [`sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L59110):**

  ```lm2
  image\gpu\sokol\sapp_depth_format()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14701)

  Источник: [sokol_app.h:2215](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2215) · [sokol_app.h:2216](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2216)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fa045acd9bd93e4f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_depth_format](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2216)

- [`image\gpu\sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L58912)

  возвращает коэффициент масштабирования dpi (пиксели окна в пиксели framebuffer)

  **Форма вызова [`sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L58912):**

  ```lm2
  image\gpu\sokol\sapp_dpi_scale()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14713)

  Источник: [sokol_app.h:2221](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2221) · [sokol_app.h:2222](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2222)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9080c6cabed50b03).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_dpi_scale](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2222)

- [`image\gpu\sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L59086)

  получить информацию о среде выполнения

  **Форма вызова [`sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L59086):**

  ```lm2
  image\gpu\sokol\sapp_get_environment()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:15040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15040)

  Источник: [sokol_app.h:2198](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2198) · [sokol_app.h:2199](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2199)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7fd7ba67608b0f7f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_get_environment](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2199)

- [`image\gpu\sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L58939)

  GL: получить основную версию

  **Форма вызова [`sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L58939):**

  ```lm2
  image\gpu\sokol\sapp_gl_get_major_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:15179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15179)

  Источник: [sokol_app.h:2304](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2304) · [sokol_app.h:2305](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2305)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c4b7cf648a223473).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_gl_get_major_version](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2305)

- [`image\gpu\sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L58945)

  GL: получить минорную версию

  **Форма вызова [`sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L58945):**

  ```lm2
  image\gpu\sokol\sapp_gl_get_minor_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:15188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15188)

  Источник: [sokol_app.h:2306](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2306) · [sokol_app.h:2307](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2307)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5f5665eced2a0e2a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_gl_get_minor_version](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2307)

- [`image\gpu\sapp_height`](../../docs/core_catalog/bindings/image.lm2#L58951)

  возвращает текущую высоту фреймбуфера в пикселях

  **Форма вызова [`sapp_height`](../../docs/core_catalog/bindings/image.lm2#L58951):**

  ```lm2
  image\gpu\sokol\sapp_height()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14624)

  Источник: [sokol_app.h:2209](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2209) · [sokol_app.h:2210](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2210)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_49df59d9cce996ad).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_height](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2210)

- [`image\gpu\sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L58918)

  то же, что sapp_height(), но возвращает float

  **Форма вызова [`sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L58918):**

  ```lm2
  image\gpu\sokol\sapp_heightf()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14628)

  Источник: [sokol_app.h:2211](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2211) · [sokol_app.h:2212](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2212)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_92c9b5f64733519e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_heightf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2212)

- [`image\gpu\sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L59007)

  возвращает true, когда high_dpi был запрошен и фактически выполняется в сценарии с высоким разрешением

  **Форма вызова [`sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L59007):**

  ```lm2
  image\gpu\sokol\sapp_high_dpi()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14709)

  Источник: [sokol_app.h:2219](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2219) · [sokol_app.h:2220](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2220)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_61014fbc9ed4db07).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_high_dpi](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2220)

- [`image\gpu\sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L59019)

  возвращает true после инициализации приложения sokol

  **Форма вызова [`sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L59019):**

  ```lm2
  image\gpu\sokol\sapp_isvalid()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14579)

  Источник: [sokol_app.h:2203](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2203) · [sokol_app.h:2204](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2204)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8258145ffae37235).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_isvalid](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2204)

- [`image\gpu\sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L59077)

  вернуть копию structure sapp_desc

  **Форма вызова [`sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L59077):**

  ```lm2
  image\gpu\sokol\sapp_query_desc()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14587)

  Источник: [sokol_app.h:2249](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2249) · [sokol_app.h:2250](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2250)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8357d0cbe844e672).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_query_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2250)

- [`image\gpu\sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L59368)

  инициировать "hard quit" (закрыть приложение без отправки SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L59368):**

  ```lm2
  image\gpu\sokol\sapp_quit()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14886)

  Источник: [sokol_app.h:2255](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2255) · [sokol_app.h:2256](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2256)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_490a09576b9fb415).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_quit](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2256)

- [`image\gpu\sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L59374)

  инициировать "soft quit" (отправляет SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L59374):**

  ```lm2
  image\gpu\sokol\sapp_request_quit()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14878)

  Источник: [sokol_app.h:2251](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2251) · [sokol_app.h:2252](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2252)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_da473aa61e98e4e4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_request_quit](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2252)

- [`image\gpu\sapp_run`](../../docs/core_catalog/bindings/image.lm2#L59604)

  специальная function запуска для SOKOL_NO_ENTRY (в стандартном режиме это пустая заглушка)

  **Форма вызова [`sapp_run`](../../docs/core_catalog/bindings/image.lm2#L59604):**

  ```lm2
  image\gpu\sokol\sapp_run(input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [sokol_app.h:14548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14548) · [sokol_app.h:14574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14574)

  Источник: [sokol_app.h:2278](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2278) · [sokol_app.h:2279](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2279)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_235e5a78a9c0715a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_run](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2279)

- [`image\gpu\sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L58957)

  получить количество выборок framebuffer по умолчанию

  **Форма вызова [`sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L58957):**

  ```lm2
  image\gpu\sokol\sapp_sample_count()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14705)

  Источник: [sokol_app.h:2217](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2217) · [sokol_app.h:2218](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2218)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0d9435c8130395e8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_sample_count](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2218)

<a id="family-context-events"></a>
### События и время кадра

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ask` | Признак запроса подтверждения перед закрытием вкладки/окна приложения. |

- [`image\gpu\sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L59362)

  вызвать callback внутреннего события, чтобы использовать текущее событие (не пересылать на платформу)

  **Форма вызова [`sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L59362):**

  ```lm2
  image\gpu\sokol\sapp_consume_event()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14890)

  Источник: [sokol_app.h:2257](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2257) · [sokol_app.h:2258](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2258)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_80674dcc4a1400e8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_consume_event](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2258)

- [`image\gpu\sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L59343)

  получить текущий счетчик frame (для сравнения с sapp_event.frame_count)

  **Форма вызова [`sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L59343):**

  ```lm2
  image\gpu\sokol\sapp_frame_count()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14591)

  Источник: [sokol_app.h:2259](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2259) · [sokol_app.h:2260](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2260)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8f6d09523ef35872).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_frame_count](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2260)

- [`image\gpu\sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L58897)

  получить усредненную/сглаженную длительность frame в секундах

  **Форма вызова [`sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L58897):**

  ```lm2
  image\gpu\sokol\sapp_frame_duration()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14595)

  Источник: [sokol_app.h:2261](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2261) · [sokol_app.h:2262](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2262)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a6411ebad487be8d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_frame_duration](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2262)

- [`image\gpu\sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L58903)

  получить 'raw' длительность нефильтрованного frame в секундах

  **Форма вызова [`sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L58903):**

  ```lm2
  image\gpu\sokol\sapp_frame_duration_unfiltered()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:14612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14612)

  Источник: [sokol_app.h:2263](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2263) · [sokol_app.h:2264](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2264)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_27d99a95fa7349c7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_frame_duration_unfiltered](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2264)

- [`image\gpu\sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L58725)

  HTML5: включить или отключить аппаратное диалоговое окно "Leave Site?".

  **Форма вызова [`sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L58725):**

  ```lm2
  image\gpu\sokol\sapp_html5_ask_leave_site(input_ask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_app.h:15239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15239)

  Источник: [sokol_app.h:2286](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2286) · [sokol_app.h:2287](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2287)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_115d6c5f6c6f923e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_html5_ask_leave_site](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2287)

<a id="family-context-environment"></a>
### Backend и окружение приложения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pname`, `params` | Селектор и данные расширения igloo; формат params задаётся выбранным pname. |

- [`image\gpu\glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L26170)

  **Форма вызова [`glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L26170):**

  ```lm2
  image\gpu\sdl\glIglooInterfaceSGIX(input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12740) · [gl.xml:16598](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5016b781c111bbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L59194)

  Скомпилированный API, доступный для запроса до того, как хост создаст context/устройство. Вместо этого восходящий sg_query_backend() описывает инициализированное состояние sg_setup.

  **Форма вызова [`lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L59194):**

  ```lm2
  image\gpu\sokol\lmx_sokol_compiled_backend()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sokol_renderer.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Fsrc%2Fsokol_renderer.c&lang=ru#line-9)

  Источник: [lmx_sokol_backend.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/graphics/include/lmx_sokol_backend.h#L7) · [lmx_sokol_backend.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/graphics/include/lmx_sokol_backend.h#L9)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d8a3397a06caea26).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L59001)

  GL: возвращает true, если context GLES.

  **Форма вызова [`sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L59001):**

  ```lm2
  image\gpu\sokol\sapp_gl_is_gles()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_app.h:15197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15197)

  Источник: [sokol_app.h:2308](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2308) · [sokol_app.h:2309](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2309)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e07b2847eda459da).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_gl_is_gles](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2309)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
