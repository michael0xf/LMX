# graphics:sokol — справка по методам

Закреплённая версия исходников: `09558a100857`. Лицензия: zlib.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_d8a3397a06caea26"></a>
## `lmx_sokol_compiled_backend`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_backend`.

```c
sg_backend lmx_sokol_compiled_backend ( void )
```

Скомпилированный API, доступный для запроса до того, как хост создаст context/устройство. Вместо этого восходящий sg_query_backend() описывает инициализированное состояние sg_setup.

**Нативный результат:** `sg_backend`.

**Форма вызова [`lmx_sokol_compiled_backend`](../image.lm2#L59194):**

```lm2
image\gpu\sokol\lmx_sokol_compiled_backend()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [sokol_renderer.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Fsrc%2Fsokol_renderer.c&lang=ru#line-9)

Источник: [lmx_sokol_backend.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/graphics/include/lmx_sokol_backend.h#L7) · [lmx_sokol_backend.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/graphics/include/lmx_sokol_backend.h#L9)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ea5fcb05c0ab645d"></a>
## `sapp_acquire_swapchain`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_swapchain`.

```c
SOKOL_APP_API_DECL sapp_swapchain sapp_acquire_swapchain ( void )
```

получить информацию о цепочке обмена для следующего прохода рендеринга цепочки обмена, вызывать ровно один раз за frame

**Нативный результат:** `sapp_swapchain`.

**Форма вызова [`sapp_acquire_swapchain`](../image.lm2#L59119):**

```lm2
image\gpu\sokol\sapp_acquire_swapchain()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15066)

Источник: [sokol_app.h:2200](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2200) · [sokol_app.h:2201](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2201)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_acquire_swapchain](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2201)


<a id="method-capi_0dc38fbfb164aaeb"></a>
## `sapp_android_get_native_activity`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_android_get_native_activity ( void )
```

Android: получить собственный handle активности

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_android_get_native_activity`](../image.lm2#L58768):**

```lm2
image\gpu\sokol\sapp_android_get_native_activity()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15221)

Источник: [sokol_app.h:2316](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2316) · [sokol_app.h:2317](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2317)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_android_get_native_activity](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2317)


<a id="method-capi_1caa34253c77e7de"></a>
## `sapp_android_get_native_window`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_android_get_native_window ( void )
```

Android: получить собственный window handle

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_android_get_native_window`](../image.lm2#L58774):**

```lm2
image\gpu\sokol\sapp_android_get_native_window()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15231)

Источник: [sokol_app.h:2318](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2318) · [sokol_app.h:2319](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2319)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_android_get_native_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2319)


<a id="method-capi_4280226fe6e1f2d1"></a>
## `sapp_bind_mouse_cursor_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Слот курсора мыши, выбранный значением sapp_mouse_cursor. † |
| `desc` | `@const_sapp_image_desc` | Размеры изображения, данные пикселей и активная точка пользовательского курсора. † |

**Тип результата LMX:** `sapp_mouse_cursor`.

```c
SOKOL_APP_API_DECL sapp_mouse_cursor sapp_bind_mouse_cursor_image ( sapp_mouse_cursor cursor , const sapp_image_desc * desc )
```

свяжите собственное изображение курсора мыши с записью перечисления sapp_mouse_cursor

**Нативный результат:** `sapp_mouse_cursor`.

**Форма вызова [`sapp_bind_mouse_cursor_image`](../image.lm2#L58269):**

```lm2
image\gpu\sokol\sapp_bind_mouse_cursor_image(input_cursor input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14823)

Источник: [sokol_app.h:2243](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2243) · [sokol_app.h:2244](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2244) · [sokol_app.h:2244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2244)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_bind_mouse_cursor_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2244)


<a id="method-capi_20d3718a1efdda46"></a>
## `sapp_cancel_quit`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_cancel_quit ( void )
```

отменить ожидающий выход (когда получен SAPP_EVENTTYPE_QUIT_REQUESTED)

**Нативный результат:** `void`.

**Форма вызова [`sapp_cancel_quit`](../image.lm2#L59356):**

```lm2
image\gpu\sokol\sapp_cancel_quit()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14882)

Источник: [sokol_app.h:2253](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2253) · [sokol_app.h:2254](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2254)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_cancel_quit](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2254)


<a id="method-capi_c82c74ae38032841"></a>
## `sapp_color_format`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_pixel_format`.

```c
SOKOL_APP_API_DECL sapp_pixel_format sapp_color_format ( void )
```

получить format пикселей цветового framebuffer по умолчанию

**Нативный результат:** `sapp_pixel_format`.

**Форма вызова [`sapp_color_format`](../image.lm2#L59104):**

```lm2
image\gpu\sokol\sapp_color_format()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14632)

Источник: [sokol_app.h:2213](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2213) · [sokol_app.h:2214](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2214)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_color_format](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2214)


<a id="method-capi_80674dcc4a1400e8"></a>
## `sapp_consume_event`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_consume_event ( void )
```

вызвать callback внутреннего события, чтобы использовать текущее событие (не пересылать на платформу)

**Нативный результат:** `void`.

**Форма вызова [`sapp_consume_event`](../image.lm2#L59362):**

```lm2
image\gpu\sokol\sapp_consume_event()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14890)

Источник: [sokol_app.h:2257](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2257) · [sokol_app.h:2258](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2258)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_consume_event](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2258)


<a id="method-capi_56db0f47188acfa0"></a>
## `sapp_d3d11_get_swap_chain`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_d3d11_get_swap_chain ( void )
```

D3D11: получить pointer на object IDXGISwapChain.

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_d3d11_get_swap_chain`](../image.lm2#L58780):**

```lm2
image\gpu\sokol\sapp_d3d11_get_swap_chain()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15161)

Источник: [sokol_app.h:2298](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2298) · [sokol_app.h:2299](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2299)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_d3d11_get_swap_chain](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2299)


<a id="method-capi_fa045acd9bd93e4f"></a>
## `sapp_depth_format`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_pixel_format`.

```c
SOKOL_APP_API_DECL sapp_pixel_format sapp_depth_format ( void )
```

получить format пикселей глубины framebuffer по умолчанию

**Нативный результат:** `sapp_pixel_format`.

**Форма вызова [`sapp_depth_format`](../image.lm2#L59110):**

```lm2
image\gpu\sokol\sapp_depth_format()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14701)

Источник: [sokol_app.h:2215](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2215) · [sokol_app.h:2216](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2216)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_depth_format](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2216)


<a id="method-capi_9080c6cabed50b03"></a>
## `sapp_dpi_scale`

### Аргументы

Без аргументов.

**Тип результата LMX:** `float`.

```c
SOKOL_APP_API_DECL float sapp_dpi_scale ( void )
```

возвращает коэффициент масштабирования dpi (пиксели окна в пиксели framebuffer)

**Нативный результат:** `float`.

**Форма вызова [`sapp_dpi_scale`](../image.lm2#L58912):**

```lm2
image\gpu\sokol\sapp_dpi_scale()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14713)

Источник: [sokol_app.h:2221](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2221) · [sokol_app.h:2222](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2222)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_dpi_scale](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2222)


<a id="method-capi_88a795716111079c"></a>
## `sapp_egl_get_context`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_egl_get_context ( void )
```

EGL: получить object EGLContext

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_egl_get_context`](../image.lm2#L58786):**

```lm2
image\gpu\sokol\sapp_egl_get_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14728)

Источник: [sokol_app.h:2283](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2283) · [sokol_app.h:2284](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2284)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_egl_get_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2284)


<a id="method-capi_2e1b6fe12d0bd646"></a>
## `sapp_egl_get_display`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_egl_get_display ( void )
```

EGL: получить object EGLDisplay

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_egl_get_display`](../image.lm2#L58792):**

```lm2
image\gpu\sokol\sapp_egl_get_display()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14717)

Источник: [sokol_app.h:2281](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2281) · [sokol_app.h:2282](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2282)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_egl_get_display](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2282)


<a id="method-capi_8f6d09523ef35872"></a>
## `sapp_frame_count`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint64_t`.

```c
SOKOL_APP_API_DECL uint64_t sapp_frame_count ( void )
```

получить текущий счетчик frame (для сравнения с sapp_event.frame_count)

**Нативный результат:** `uint64_t`.

**Форма вызова [`sapp_frame_count`](../image.lm2#L59343):**

```lm2
image\gpu\sokol\sapp_frame_count()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14591)

Источник: [sokol_app.h:2259](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2259) · [sokol_app.h:2260](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2260)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_frame_count](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2260)


<a id="method-capi_a6411ebad487be8d"></a>
## `sapp_frame_duration`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
SOKOL_APP_API_DECL double sapp_frame_duration ( void )
```

получить усредненную/сглаженную длительность frame в секундах

**Нативный результат:** `double`.

**Форма вызова [`sapp_frame_duration`](../image.lm2#L58897):**

```lm2
image\gpu\sokol\sapp_frame_duration()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14595)

Источник: [sokol_app.h:2261](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2261) · [sokol_app.h:2262](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2262)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_frame_duration](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2262)


<a id="method-capi_27d99a95fa7349c7"></a>
## `sapp_frame_duration_unfiltered`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
SOKOL_APP_API_DECL double sapp_frame_duration_unfiltered ( void )
```

получить 'raw' длительность нефильтрованного frame в секундах

**Нативный результат:** `double`.

**Форма вызова [`sapp_frame_duration_unfiltered`](../image.lm2#L58903):**

```lm2
image\gpu\sokol\sapp_frame_duration_unfiltered()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14612)

Источник: [sokol_app.h:2263](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2263) · [sokol_app.h:2264](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2264)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_frame_duration_unfiltered](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2264)


<a id="method-capi_f719405f94d55f13"></a>
## `sapp_get_clipboard_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
SOKOL_APP_API_DECL const char * sapp_get_clipboard_string ( void )
```

прочитать string из буфера обмена (обычно во время SAPP_EVENTTYPE_CLIPBOARD_PASTED)

**Нативный результат:** `const char *`.

**Форма вызова [`sapp_get_clipboard_string`](../image.lm2#L58759):**

```lm2
image\gpu\sokol\sapp_get_clipboard_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14914)

Источник: [sokol_app.h:2267](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2267) · [sokol_app.h:2268](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2268)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_get_clipboard_string](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2268)


<a id="method-capi_f67e8a425105e334"></a>
## `sapp_get_dropped_file_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `index` | `int` | Индекс файла в последнем событии перетаскивания файлов. † |

**Тип результата LMX:** `const_char_ptr`.

```c
SOKOL_APP_API_DECL const char * sapp_get_dropped_file_path ( int index )
```

получает пути к удаленным файлам

**Нативный результат:** `const char *`.

**Форма вызова [`sapp_get_dropped_file_path`](../image.lm2#L57690):**

```lm2
image\gpu\sokol\sapp_get_dropped_file_path(input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14979)

Источник: [sokol_app.h:2275](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2275) · [sokol_app.h:2276](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2276) · [sokol_app.h:2276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2276)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_get_dropped_file_path](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2276)


<a id="method-capi_7fd7ba67608b0f7f"></a>
## `sapp_get_environment`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_environment`.

```c
SOKOL_APP_API_DECL sapp_environment sapp_get_environment ( void )
```

получить информацию о среде выполнения

**Нативный результат:** `sapp_environment`.

**Форма вызова [`sapp_get_environment`](../image.lm2#L59086):**

```lm2
image\gpu\sokol\sapp_get_environment()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15040)

Источник: [sokol_app.h:2198](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2198) · [sokol_app.h:2199](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2199)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_get_environment](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2199)


<a id="method-capi_37d26a94174446af"></a>
## `sapp_get_mouse_cursor`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_mouse_cursor`.

```c
SOKOL_APP_API_DECL sapp_mouse_cursor sapp_get_mouse_cursor ( void )
```

получить текущий type курсора мыши

**Нативный результат:** `sapp_mouse_cursor`.

**Форма вызова [`sapp_get_mouse_cursor`](../image.lm2#L59095):**

```lm2
image\gpu\sokol\sapp_get_mouse_cursor()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14819)

Источник: [sokol_app.h:2241](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2241) · [sokol_app.h:2242](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2242)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_get_mouse_cursor](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2242)


<a id="method-capi_4a53f0adacf3d09f"></a>
## `sapp_get_num_dropped_files`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_get_num_dropped_files ( void )
```

получает общее количество удаленных файлов (после события SAPP_EVENTTYPE_FILES_DROPPED)

**Нативный результат:** `int`.

**Форма вызова [`sapp_get_num_dropped_files`](../image.lm2#L58933):**

```lm2
image\gpu\sokol\sapp_get_num_dropped_files()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14972)

Источник: [sokol_app.h:2273](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2273) · [sokol_app.h:2274](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2274)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_get_num_dropped_files](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2274)


<a id="method-capi_c4b7cf648a223473"></a>
## `sapp_gl_get_major_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_gl_get_major_version ( void )
```

GL: получить основную версию

**Нативный результат:** `int`.

**Форма вызова [`sapp_gl_get_major_version`](../image.lm2#L58939):**

```lm2
image\gpu\sokol\sapp_gl_get_major_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15179)

Источник: [sokol_app.h:2304](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2304) · [sokol_app.h:2305](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2305)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_gl_get_major_version](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2305)


<a id="method-capi_5f5665eced2a0e2a"></a>
## `sapp_gl_get_minor_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_gl_get_minor_version ( void )
```

GL: получить минорную версию

**Нативный результат:** `int`.

**Форма вызова [`sapp_gl_get_minor_version`](../image.lm2#L58945):**

```lm2
image\gpu\sokol\sapp_gl_get_minor_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15188)

Источник: [sokol_app.h:2306](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2306) · [sokol_app.h:2307](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2307)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_gl_get_minor_version](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2307)


<a id="method-capi_e07b2847eda459da"></a>
## `sapp_gl_is_gles`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_gl_is_gles ( void )
```

GL: возвращает true, если context GLES.

**Нативный результат:** `bool`.

**Форма вызова [`sapp_gl_is_gles`](../image.lm2#L59001):**

```lm2
image\gpu\sokol\sapp_gl_is_gles()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15197)

Источник: [sokol_app.h:2308](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2308) · [sokol_app.h:2309](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2309)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_gl_is_gles](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2309)


<a id="method-capi_49df59d9cce996ad"></a>
## `sapp_height`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_height ( void )
```

возвращает текущую высоту фреймбуфера в пикселях

**Нативный результат:** `int`.

**Форма вызова [`sapp_height`](../image.lm2#L58951):**

```lm2
image\gpu\sokol\sapp_height()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14624)

Источник: [sokol_app.h:2209](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2209) · [sokol_app.h:2210](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2210)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_height](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2210)


<a id="method-capi_92c9b5f64733519e"></a>
## `sapp_heightf`

### Аргументы

Без аргументов.

**Тип результата LMX:** `float`.

```c
SOKOL_APP_API_DECL float sapp_heightf ( void )
```

то же, что sapp_height(), но возвращает float

**Нативный результат:** `float`.

**Форма вызова [`sapp_heightf`](../image.lm2#L58918):**

```lm2
image\gpu\sokol\sapp_heightf()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14628)

Источник: [sokol_app.h:2211](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2211) · [sokol_app.h:2212](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2212)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_heightf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2212)


<a id="method-capi_61014fbc9ed4db07"></a>
## `sapp_high_dpi`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_high_dpi ( void )
```

возвращает true, когда high_dpi был запрошен и фактически выполняется в сценарии с высоким разрешением

**Нативный результат:** `bool`.

**Форма вызова [`sapp_high_dpi`](../image.lm2#L59007):**

```lm2
image\gpu\sokol\sapp_high_dpi()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14709)

Источник: [sokol_app.h:2219](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2219) · [sokol_app.h:2220](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2220)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_high_dpi](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2220)


<a id="method-capi_115d6c5f6c6f923e"></a>
## `sapp_html5_ask_leave_site`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ask` | `native_bool` | Признак запроса браузером подтверждения ухода со страницы. † |

```c
SOKOL_APP_API_DECL void sapp_html5_ask_leave_site ( bool ask )
```

HTML5: включить или отключить аппаратное диалоговое окно "Leave Site?".

**Нативный результат:** `void`.

**Форма вызова [`sapp_html5_ask_leave_site`](../image.lm2#L58725):**

```lm2
image\gpu\sokol\sapp_html5_ask_leave_site(input_ask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:15239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15239)

Источник: [sokol_app.h:2286](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2286) · [sokol_app.h:2287](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2287) · [sokol_app.h:2287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2287)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_html5_ask_leave_site](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2287)


<a id="method-capi_f9c702824701754a"></a>
## `sapp_html5_fetch_dropped_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `request` | `@const_sapp_html5_fetch_request` | Запрос загрузки перетащенного файла, задающий файл, целевой буфер и функцию завершения. † |

```c
SOKOL_APP_API_DECL void sapp_html5_fetch_dropped_file ( const sapp_html5_fetch_request * request )
```

HTML5: асинхронно загружать содержимое переброшенного файла.

**Нативный результат:** `void`.

**Форма вызова [`sapp_html5_fetch_dropped_file`](../image.lm2#L59614):**

```lm2
image\gpu\sokol\sapp_html5_fetch_dropped_file(input_request)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:15004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15004)

Источник: [sokol_app.h:2290](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2290) · [sokol_app.h:2291](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2291) · [sokol_app.h:2291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2291)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_html5_fetch_dropped_file](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2291)


<a id="method-capi_083771a9cc950cc0"></a>
## `sapp_html5_get_dropped_file_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `index` | `int` | Индекс файла в последнем событии перетаскивания файлов. † |

**Тип результата LMX:** `uint32_t`.

```c
SOKOL_APP_API_DECL uint32_t sapp_html5_get_dropped_file_size ( int index )
```

HTML5: получить размер переброшенного файла в byte.

**Нативный результат:** `uint32_t`.

**Форма вызова [`sapp_html5_get_dropped_file_size`](../image.lm2#L57712):**

```lm2
image\gpu\sokol\sapp_html5_get_dropped_file_size(input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14991)

Источник: [sokol_app.h:2288](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2288) · [sokol_app.h:2289](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2289) · [sokol_app.h:2289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2289)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_html5_get_dropped_file_size](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2289)


<a id="method-capi_c6812a963cca1085"></a>
## `sapp_ios_get_window`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_ios_get_window ( void )
```

iOS: получить мостовой pointer на iOS UIWindow.

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_ios_get_window`](../image.lm2#L58798):**

```lm2
image\gpu\sokol\sapp_ios_get_window()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15151)

Источник: [sokol_app.h:2295](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2295) · [sokol_app.h:2296](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2296)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_ios_get_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2296)


<a id="method-capi_a8952dcd462fe061"></a>
## `sapp_is_fullscreen`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_is_fullscreen ( void )
```

запросить полноэкранный режим

**Нативный результат:** `bool`.

**Форма вызова [`sapp_is_fullscreen`](../image.lm2#L59013):**

```lm2
image\gpu\sokol\sapp_is_fullscreen()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14753)

Источник: [sokol_app.h:2227](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2227) · [sokol_app.h:2228](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2228)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_is_fullscreen](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2228)


<a id="method-capi_8258145ffae37235"></a>
## `sapp_isvalid`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_isvalid ( void )
```

возвращает true после инициализации приложения sokol

**Нативный результат:** `bool`.

**Форма вызова [`sapp_isvalid`](../image.lm2#L59019):**

```lm2
image\gpu\sokol\sapp_isvalid()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14579)

Источник: [sokol_app.h:2203](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2203) · [sokol_app.h:2204](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2204)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_isvalid](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2204)


<a id="method-capi_09b7d6954ccbf63e"></a>
## `sapp_keyboard_shown`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_keyboard_shown ( void )
```

вернуть true, если в данный момент отображается экранная клавиатура мобильного устройства

**Нативный результат:** `bool`.

**Форма вызова [`sapp_keyboard_shown`](../image.lm2#L59025):**

```lm2
image\gpu\sokol\sapp_keyboard_shown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14749)

Источник: [sokol_app.h:2225](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2225) · [sokol_app.h:2226](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2226)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_keyboard_shown](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2226)


<a id="method-capi_ba882ce11468e55a"></a>
## `sapp_lock_mouse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lock` | `native_bool` | Признак захвата и блокировки курсора мыши. † |

```c
SOKOL_APP_API_DECL void sapp_lock_mouse ( bool lock )
```

включить/выключить режим lock pointer мыши

**Нативный результат:** `void`.

**Форма вызова [`sapp_lock_mouse`](../image.lm2#L58734):**

```lm2
image\gpu\sokol\sapp_lock_mouse(input_lock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14794)

Источник: [sokol_app.h:2235](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2235) · [sokol_app.h:2236](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2236) · [sokol_app.h:2236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2236)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_lock_mouse](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2236)


<a id="method-capi_cb8db6d5b7fc4ce9"></a>
## `sapp_macos_get_window`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_macos_get_window ( void )
```

macOS: получить мостовой pointer на macOS NSWindow.

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_macos_get_window`](../image.lm2#L58804):**

```lm2
image\gpu\sokol\sapp_macos_get_window()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15141)

Источник: [sokol_app.h:2293](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2293) · [sokol_app.h:2294](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2294)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_macos_get_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2294)


<a id="method-capi_855b2eeaa5fe6064"></a>
## `sapp_mouse_locked`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_mouse_locked ( void )
```

возвращает true, если находится в режиме lock pointer мыши (это может переключиться через несколько frame)

**Нативный результат:** `bool`.

**Форма вызова [`sapp_mouse_locked`](../image.lm2#L59031):**

```lm2
image\gpu\sokol\sapp_mouse_locked()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14808)

Источник: [sokol_app.h:2237](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2237) · [sokol_app.h:2238](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2238)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_mouse_locked](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2238)


<a id="method-capi_6c5c5270c1bb6cbc"></a>
## `sapp_mouse_shown`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_mouse_shown ( void )
```

показать или скрыть курсор мыши

**Нативный результат:** `bool`.

**Форма вызова [`sapp_mouse_shown`](../image.lm2#L59037):**

```lm2
image\gpu\sokol\sapp_mouse_shown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14790)

Источник: [sokol_app.h:2233](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2233) · [sokol_app.h:2234](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2234)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_mouse_shown](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2234)


<a id="method-capi_8357d0cbe844e672"></a>
## `sapp_query_desc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_desc`.

```c
SOKOL_APP_API_DECL sapp_desc sapp_query_desc ( void )
```

вернуть копию structure sapp_desc

**Нативный результат:** `sapp_desc`.

**Форма вызова [`sapp_query_desc`](../image.lm2#L59077):**

```lm2
image\gpu\sokol\sapp_query_desc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14587)

Источник: [sokol_app.h:2249](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2249) · [sokol_app.h:2250](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2250)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_query_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2250)


<a id="method-capi_490a09576b9fb415"></a>
## `sapp_quit`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_quit ( void )
```

инициировать "hard quit" (закрыть приложение без отправки SAPP_EVENTTYPE_QUIT_REQUESTED)

**Нативный результат:** `void`.

**Форма вызова [`sapp_quit`](../image.lm2#L59368):**

```lm2
image\gpu\sokol\sapp_quit()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14886)

Источник: [sokol_app.h:2255](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2255) · [sokol_app.h:2256](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2256)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_quit](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2256)


<a id="method-capi_da473aa61e98e4e4"></a>
## `sapp_request_quit`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_request_quit ( void )
```

инициировать "soft quit" (отправляет SAPP_EVENTTYPE_QUIT_REQUESTED)

**Нативный результат:** `void`.

**Форма вызова [`sapp_request_quit`](../image.lm2#L59374):**

```lm2
image\gpu\sokol\sapp_request_quit()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14878)

Источник: [sokol_app.h:2251](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2251) · [sokol_app.h:2252](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2252)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_request_quit](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2252)


<a id="method-capi_235e5a78a9c0715a"></a>
## `sapp_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sapp_desc` | Подготовленные настройки приложения Sokol, передаваемые операции. † |

```c
SOKOL_APP_API_DECL void sapp_run ( const sapp_desc * desc )
```

специальная function запуска для SOKOL_NO_ENTRY (в стандартном режиме это пустая заглушка)

**Нативный результат:** `void`.

**Форма вызова [`sapp_run`](../image.lm2#L59604):**

```lm2
image\gpu\sokol\sapp_run(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [sokol_app.h:14548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14548) · [sokol_app.h:14574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14574)

Источник: [sokol_app.h:2278](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2278) · [sokol_app.h:2279](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2279)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_run](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2279)


<a id="method-capi_0d9435c8130395e8"></a>
## `sapp_sample_count`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_sample_count ( void )
```

получить количество выборок framebuffer по умолчанию

**Нативный результат:** `int`.

**Форма вызова [`sapp_sample_count`](../image.lm2#L58957):**

```lm2
image\gpu\sokol\sapp_sample_count()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14705)

Источник: [sokol_app.h:2217](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2217) · [sokol_app.h:2218](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2218)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_sample_count](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2218)


<a id="method-capi_8876c61ce2715fb6"></a>
## `sapp_set_clipboard_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
SOKOL_APP_API_DECL void sapp_set_clipboard_string ( const char * str )
```

записать string в буфер обмена

**Нативный результат:** `void`.

**Форма вызова [`sapp_set_clipboard_string`](../image.lm2#L56681):**

```lm2
image\gpu\sokol\sapp_set_clipboard_string(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14895)

Источник: [sokol_app.h:2265](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2265) · [sokol_app.h:2266](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2266)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_set_clipboard_string](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2266)


<a id="method-capi_64fc134a29f79b1f"></a>
## `sapp_set_icon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `icon_desc` | `@const_sapp_icon_desc` | Изображения значка приложения и данные их пикселей. † |

```c
SOKOL_APP_API_DECL void sapp_set_icon ( const sapp_icon_desc * icon_desc )
```

установить значок окна (только в Windows и Linux)

**Нативный результат:** `void`.

**Форма вызова [`sapp_set_icon`](../image.lm2#L59624):**

```lm2
image\gpu\sokol\sapp_set_icon(input_icon_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14944)

Источник: [sokol_app.h:2271](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2271) · [sokol_app.h:2272](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2272) · [sokol_app.h:2272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2272)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_set_icon](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2272)


<a id="method-capi_4f9a788a55e2a66d"></a>
## `sapp_set_mouse_cursor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Слот курсора мыши, выбранный значением sapp_mouse_cursor. † |

```c
SOKOL_APP_API_DECL void sapp_set_mouse_cursor ( sapp_mouse_cursor cursor )
```

установить type курсора мыши

**Нативный результат:** `void`.

**Форма вызова [`sapp_set_mouse_cursor`](../image.lm2#L60079):**

```lm2
image\gpu\sokol\sapp_set_mouse_cursor(input_cursor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14812)

Источник: [sokol_app.h:2239](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2239) · [sokol_app.h:2240](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2240) · [sokol_app.h:2240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2240)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_set_mouse_cursor](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2240)


<a id="method-capi_a16182cb1264fa3c"></a>
## `sapp_set_window_title`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
SOKOL_APP_API_DECL void sapp_set_window_title ( const char * str )
```

установить заголовок окна (только на настольных платформах)

**Нативный результат:** `void`.

**Форма вызова [`sapp_set_window_title`](../image.lm2#L56687):**

```lm2
image\gpu\sokol\sapp_set_window_title(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14932)

Источник: [sokol_app.h:2269](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2269) · [sokol_app.h:2270](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2270)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_set_window_title](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2270)


<a id="method-capi_466f09151d4ab72e"></a>
## `sapp_show_keyboard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `show` | `native_bool` | Признак видимости экранной клавиатуры. † |

```c
SOKOL_APP_API_DECL void sapp_show_keyboard ( bool show )
```

показать или скрыть экранную клавиатуру мобильного устройства

**Нативный результат:** `void`.

**Форма вызова [`sapp_show_keyboard`](../image.lm2#L58743):**

```lm2
image\gpu\sokol\sapp_show_keyboard(input_show)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14739)

Источник: [sokol_app.h:2223](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2223) · [sokol_app.h:2224](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2224) · [sokol_app.h:2224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2224)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_show_keyboard](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2224)


<a id="method-capi_84398679bc19841f"></a>
## `sapp_show_mouse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `show` | `native_bool` | Признак видимости курсора мыши. † |

```c
SOKOL_APP_API_DECL void sapp_show_mouse ( bool show )
```

показать или скрыть курсор мыши

**Нативный результат:** `void`.

**Форма вызова [`sapp_show_mouse`](../image.lm2#L58749):**

```lm2
image\gpu\sokol\sapp_show_mouse(input_show)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14784)

Источник: [sokol_app.h:2231](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2231) · [sokol_app.h:2232](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2232) · [sokol_app.h:2232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2232)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_show_mouse](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2232)


<a id="method-capi_5cad4510bc023e6b"></a>
## `sapp_toggle_fullscreen`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_toggle_fullscreen ( void )
```

переключить полноэкранный режим

**Нативный результат:** `void`.

**Форма вызова [`sapp_toggle_fullscreen`](../image.lm2#L59380):**

```lm2
image\gpu\sokol\sapp_toggle_fullscreen()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14757)

Источник: [sokol_app.h:2229](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2229) · [sokol_app.h:2230](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2230)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_toggle_fullscreen](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2230)


<a id="method-capi_f22c39375ce23287"></a>
## `sapp_unbind_mouse_cursor_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Слот курсора мыши, выбранный значением sapp_mouse_cursor. † |

```c
SOKOL_APP_API_DECL void sapp_unbind_mouse_cursor_image ( sapp_mouse_cursor cursor )
```

восстановить запись перечисления sapp_mouse_cursor до системного вида по умолчанию

**Нативный результат:** `void`.

**Форма вызова [`sapp_unbind_mouse_cursor_image`](../image.lm2#L60085):**

```lm2
image\gpu\sokol\sapp_unbind_mouse_cursor_image(input_cursor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14856)

Источник: [sokol_app.h:2245](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2245) · [sokol_app.h:2246](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2246) · [sokol_app.h:2246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2246)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_unbind_mouse_cursor_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2246)


<a id="method-capi_57f4d59185203e75"></a>
## `sapp_userdata`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@`.

```c
SOKOL_APP_API_DECL void * sapp_userdata ( void )
```

вернуть pointer пользовательских данных, опционально предоставленный в sapp_desc

**Нативный результат:** `void *`.

**Форма вызова [`sapp_userdata`](../image.lm2#L59068):**

```lm2
image\gpu\sokol\sapp_userdata()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14583)

Источник: [sokol_app.h:2247](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2247) · [sokol_app.h:2248](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2248)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_userdata](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2248)


<a id="method-capi_02bac28d5695febe"></a>
## `sapp_width`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_width ( void )
```

возвращает текущую ширину фреймбуфера в пикселях

**Нативный результат:** `int`.

**Форма вызова [`sapp_width`](../image.lm2#L58963):**

```lm2
image\gpu\sokol\sapp_width()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14616)

Источник: [sokol_app.h:2205](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2205) · [sokol_app.h:2206](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2206)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_width](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2206)


<a id="method-capi_f96bdd372983d3d9"></a>
## `sapp_widthf`

### Аргументы

Без аргументов.

**Тип результата LMX:** `float`.

```c
SOKOL_APP_API_DECL float sapp_widthf ( void )
```

то же, что sapp_width(), но возвращает float

**Нативный результат:** `float`.

**Форма вызова [`sapp_widthf`](../image.lm2#L58924):**

```lm2
image\gpu\sokol\sapp_widthf()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:14620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14620)

Источник: [sokol_app.h:2207](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2207) · [sokol_app.h:2208](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2208)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_widthf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2208)


<a id="method-capi_25d842952495a37f"></a>
## `sapp_win32_get_hwnd`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_win32_get_hwnd ( void )
```

Win32: получите window handle HWND

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_win32_get_hwnd`](../image.lm2#L58810):**

```lm2
image\gpu\sokol\sapp_win32_get_hwnd()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15170)

Источник: [sokol_app.h:2301](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2301) · [sokol_app.h:2302](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2302)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_win32_get_hwnd](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2302)


<a id="method-capi_d19225752bc91e1d"></a>
## `sapp_x11_get_display`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_x11_get_display ( void )
```

X11: получить дисплей

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_x11_get_display`](../image.lm2#L58816):**

```lm2
image\gpu\sokol\sapp_x11_get_display()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15213)

Источник: [sokol_app.h:2313](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2313) · [sokol_app.h:2314](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2314)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_x11_get_display](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2314)


<a id="method-capi_e2b0c3a3732168e4"></a>
## `sapp_x11_get_window`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_APP_API_DECL const void * sapp_x11_get_window ( void )
```

X11: получить окно

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_x11_get_window`](../image.lm2#L58822):**

```lm2
image\gpu\sokol\sapp_x11_get_window()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_app.h:15205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15205)

Источник: [sokol_app.h:2311](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2311) · [sokol_app.h:2312](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2312)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sapp_x11_get_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2312)


<a id="method-capi_fe8abf2eb106b130"></a>
## `sargs_boolean`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const_char_ptr` | Имя параметра командной строки для поиска. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_boolean ( const char * key )
```

вернуть true, если значение ключа равно "true", "yes", "on"  или существующий ключ не имеет значения

**Нативный результат:** `bool`.

**Форма вызова [`sargs_boolean`](../image.lm2#L56646):**

```lm2
image\gpu\sokol\sargs_boolean(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_args.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-842)

Источник: [sokol_args.h:350](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L350) · [sokol_args.h:351](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L351) · [sokol_args.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L351)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_dee5fc551c304078"></a>
## `sargs_equals`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const_char_ptr` | Имя параметра командной строки для поиска. † |
| `val` | `const_char_ptr` | Ожидаемое значение для сравнения параметра командной строки. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_equals ( const char * key , const char * val )
```

вернуть true, если val arg соответствует значению, связанному с ключом

**Нативный результат:** `bool`.

**Форма вызова [`sargs_equals`](../image.lm2#L56664):**

```lm2
image\gpu\sokol\sargs_equals(input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_args.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-837)

Источник: [sokol_args.h:348](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L348) · [sokol_args.h:349](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L349) · [sokol_args.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L349)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_994190245292b1f9"></a>
## `sargs_exists`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const_char_ptr` | Имя параметра командной строки для поиска. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_exists ( const char * key )
```

проверить, существует ли argument по имени ключа

**Нативный результат:** `bool`.

**Форма вызова [`sargs_exists`](../image.lm2#L56652):**

```lm2
image\gpu\sokol\sargs_exists(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_args.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-811)

Источник: [sokol_args.h:342](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L342) · [sokol_args.h:343](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L343) · [sokol_args.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L343)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d63dee681f910296"></a>
## `sargs_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const_char_ptr` | Имя параметра командной строки для поиска. † |

**Тип результата LMX:** `int`.

```c
SOKOL_ARGS_API_DECL int sargs_find ( const char * key )
```

получить index аргумента по имени ключа, вернуть -1, если он не существует

**Нативный результат:** `int`.

**Форма вызова [`sargs_find`](../image.lm2#L56636):**

```lm2
image\gpu\sokol\sargs_find(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_args.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-776)

Источник: [sokol_args.h:352](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L352) · [sokol_args.h:353](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L353) · [sokol_args.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L353)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_222b6bf6e6ff7fc2"></a>
## `sargs_isvalid`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_isvalid ( void )
```

true между sargs_setup() и sargs_shutdown()

**Нативный результат:** `bool`.

**Форма вызова [`sargs_isvalid`](../image.lm2#L59043):**

```lm2
image\gpu\sokol\sargs_isvalid()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_args.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-772)

Источник: [sokol_args.h:340](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L340) · [sokol_args.h:341](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L341)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7230a82a34f47566"></a>
## `sargs_key_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `index` | `int` | Индекс записи разобранных аргументов командной строки. † |

**Тип результата LMX:** `const_char_ptr`.

```c
SOKOL_ARGS_API_DECL const char * sargs_key_at ( int index )
```

получить ключевое имя argument по index или пустую string

**Нативный результат:** `const char *`.

**Форма вызова [`sargs_key_at`](../image.lm2#L57696):**

```lm2
image\gpu\sokol\sargs_key_at(input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_args.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-791)

Источник: [sokol_args.h:356](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L356) · [sokol_args.h:357](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L357) · [sokol_args.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L357)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e48bd3f1f2923583"></a>
## `sargs_num_args`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_ARGS_API_DECL int sargs_num_args ( void )
```

получить количество проанализированных argument

**Нативный результат:** `int`.

**Форма вызова [`sargs_num_args`](../image.lm2#L58969):**

```lm2
image\gpu\sokol\sargs_num_args()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_args.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-786)

Источник: [sokol_args.h:354](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L354) · [sokol_args.h:355](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L355)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2571d1b93ea694fe"></a>
## `sargs_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sargs_desc` | Настройки разбора командной строки с аргументами и ограничениями памяти разборщика. † |

```c
SOKOL_ARGS_API_DECL void sargs_setup ( const sargs_desc * desc )
```

настройка сокол-args

**Нативный результат:** `void`.

**Форма вызова [`sargs_setup`](../image.lm2#L59634):**

```lm2
image\gpu\sokol\sargs_setup(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_args.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-737)

Источник: [sokol_args.h:336](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L336) · [sokol_args.h:337](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L337) · [sokol_args.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L337)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bbb9f8b48e5a2bb7"></a>
## `sargs_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_ARGS_API_DECL void sargs_shutdown ( void )
```

завершение работы sokol-args

**Нативный результат:** `void`.

**Форма вызова [`sargs_shutdown`](../image.lm2#L59386):**

```lm2
image\gpu\sokol\sargs_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_args.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-759)

Источник: [sokol_args.h:338](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L338) · [sokol_args.h:339](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L339)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b586ff9c91aedc3c"></a>
## `sargs_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const_char_ptr` | Имя параметра командной строки для поиска. † |

**Тип результата LMX:** `const_char_ptr`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value ( const char * key )
```

получить значение по имени ключа, вернуть пустую string, если ключ не существует или существующий ключ не имеет значения

**Нативный результат:** `const char *`.

**Форма вызова [`sargs_value`](../image.lm2#L56614):**

```lm2
image\gpu\sokol\sargs_value(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_args.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-816)

Источник: [sokol_args.h:344](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L344) · [sokol_args.h:345](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L345) · [sokol_args.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L345)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bd98e08bf3880ac4"></a>
## `sargs_value_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `index` | `int` | Индекс записи разобранных аргументов командной строки. † |

**Тип результата LMX:** `const_char_ptr`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value_at ( int index )
```

получить string значения argument по index или пустую string

**Нативный результат:** `const char *`.

**Форма вызова [`sargs_value_at`](../image.lm2#L57702):**

```lm2
image\gpu\sokol\sargs_value_at(input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_args.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-801)

Источник: [sokol_args.h:358](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L358) · [sokol_args.h:359](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L359) · [sokol_args.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L359)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f89beab4a60f10ac"></a>
## `sargs_value_def`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const_char_ptr` | Имя параметра командной строки для поиска. † |
| `def` | `const_char_ptr` | Значение по умолчанию при отсутствии параметра. † |

**Тип результата LMX:** `const_char_ptr`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value_def ( const char * key , const char * def )
```

получить значение по имени ключа, вернуть значение по умолчанию, если ключ не существует или не имеет значения

**Нативный результат:** `const char *`.

**Форма вызова [`sargs_value_def`](../image.lm2#L56626):**

```lm2
image\gpu\sokol\sargs_value_def(input_key input_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_args.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-821)

Источник: [sokol_args.h:346](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L346) · [sokol_args.h:347](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L347) · [sokol_args.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_args.h#L347)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_00feed6ad57d195a"></a>
## `scb_apply_bindings`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `bindings` | `@const_sg_bindings` | Графические привязки буферов вершин и индексов, изображений и сэмплеров. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_bindings ( scb_cmdbuf cb , const sg_bindings * bindings )
```

записать команду применения привязок

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_bindings`](../image.lm2#L58408):**

```lm2
image\gpu\sokol\scb_apply_bindings(input_cb input_bindings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1373)

Источник: [sokol_cmdbuf.h:427](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L427) · [sokol_cmdbuf.h:428](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L428)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ea490dac4c73e808"></a>
## `scb_apply_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_pipeline ( scb_cmdbuf cb , sg_pipeline pip )
```

записать команду применить конвейер

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_pipeline`](../image.lm2#L58442):**

```lm2
image\gpu\sokol\scb_apply_pipeline(input_cb input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1363)

Источник: [sokol_cmdbuf.h:425](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L425) · [sokol_cmdbuf.h:426](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L426)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e42221d3c491d903"></a>
## `scb_apply_scissor_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `x` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `width` | `int` | Ширина прямоугольной области рисования. † |
| `height` | `int` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_scissor_rect ( scb_cmdbuf cb , int x , int y , int width , int height , bool origin_top_left )
```

записать команду apply-scissor-rect (integer вариант)

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_scissor_rect`](../image.lm2#L58371):**

```lm2
image\gpu\sokol\scb_apply_scissor_rect(input_cb input_x input_y input_width input_height input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1342)

Источник: [sokol_cmdbuf.h:421](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L421) · [sokol_cmdbuf.h:422](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L422)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9bf32404a33fb0b5"></a>
## `scb_apply_scissor_rectf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `x` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `width` | `float` | Ширина прямоугольной области рисования. † |
| `height` | `float` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_scissor_rectf ( scb_cmdbuf cb , float x , float y , float width , float height , bool origin_top_left )
```

записать команду apply-scissor-rect (вариант float)

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_scissor_rectf`](../image.lm2#L58289):**

```lm2
image\gpu\sokol\scb_apply_scissor_rectf(input_cb input_x input_y input_width input_height input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1352)

Источник: [sokol_cmdbuf.h:423](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L423) · [sokol_cmdbuf.h:424](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L424)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0b23ca2b2e7d7f79"></a>
## `scb_apply_uniforms`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `ub_slot` | `int` | Слот блока uniform-параметров шейдера для передаваемых данных. † |
| `data` | `@const_sg_range` | Описание области памяти с адресом и размером. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_uniforms ( scb_cmdbuf cb , int ub_slot , const sg_range * data )
```

записать команду применения униформы

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_uniforms`](../image.lm2#L58396):**

```lm2
image\gpu\sokol\scb_apply_uniforms(input_cb input_ub_slot input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1384)

Источник: [sokol_cmdbuf.h:429](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L429) · [sokol_cmdbuf.h:430](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L430) · [sokol_cmdbuf.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L430)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5d0e3812176532b4"></a>
## `scb_apply_viewport`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `x` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `width` | `int` | Ширина прямоугольной области рисования. † |
| `height` | `int` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_viewport ( scb_cmdbuf cb , int x , int y , int width , int height , bool origin_top_left )
```

записать команду apply-viewport (integer вариант)

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_viewport`](../image.lm2#L58382):**

```lm2
image\gpu\sokol\scb_apply_viewport(input_cb input_x input_y input_width input_height input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1321)

Источник: [sokol_cmdbuf.h:417](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L417) · [sokol_cmdbuf.h:418](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L418)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_8f6b065fa88c7568"></a>
## `scb_apply_viewportf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `x` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `width` | `float` | Ширина прямоугольной области рисования. † |
| `height` | `float` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_viewportf ( scb_cmdbuf cb , float x , float y , float width , float height , bool origin_top_left )
```

записать команду apply-viewport (вариант float)

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_viewportf`](../image.lm2#L58300):**

```lm2
image\gpu\sokol\scb_apply_viewportf(input_cb input_x input_y input_width input_height input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1331)

Источник: [sokol_cmdbuf.h:419](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L419) · [sokol_cmdbuf.h:420](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L420)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_62571f3d562178bd"></a>
## `scb_destroy_cmdbuf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |

```c
SOKOL_CMDBUF_API_DECL void scb_destroy_cmdbuf ( scb_cmdbuf cb )
```

уничтожить object cmdbuf

**Нативный результат:** `void`.

**Форма вызова [`scb_destroy_cmdbuf`](../image.lm2#L60145):**

```lm2
image\gpu\sokol\scb_destroy_cmdbuf(input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1284)

Источник: [sokol_cmdbuf.h:410](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L410) · [sokol_cmdbuf.h:411](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L411)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5829eee1bfbab247"></a>
## `scb_dispatch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `num_groups_x` | `int` | Количество вычислительных рабочих групп вдоль оси x. † |
| `num_groups_y` | `int` | Количество вычислительных рабочих групп вдоль оси y. † |
| `num_groups_z` | `int` | Количество вычислительных рабочих групп вдоль оси z. † |

```c
SOKOL_CMDBUF_API_DECL void scb_dispatch ( scb_cmdbuf cb , int num_groups_x , int num_groups_y , int num_groups_z )
```

записать команду отправки

**Нативный результат:** `void`.

**Форма вызова [`scb_dispatch`](../image.lm2#L58331):**

```lm2
image\gpu\sokol\scb_dispatch(input_cb input_num_groups_x input_num_groups_y input_num_groups_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1425)

Источник: [sokol_cmdbuf.h:437](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L437) · [sokol_cmdbuf.h:438](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L438) · [sokol_cmdbuf.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L438)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_861e61afa6a4304e"></a>
## `scb_dispatch_indirect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |
| `offset` | `int` | Смещение параметров команды в байтах внутри буфера косвенных команд. † |

```c
SOKOL_CMDBUF_API_DECL void scb_dispatch_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )
```

record косвенной команды отправки

**Нативный результат:** `void`.

**Форма вызова [`scb_dispatch_indirect`](../image.lm2#L58422):**

```lm2
image\gpu\sokol\scb_dispatch_indirect(input_cb input_buf input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1435)

Источник: [sokol_cmdbuf.h:439](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L439) · [sokol_cmdbuf.h:440](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L440) · [sokol_cmdbuf.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L440)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f90d8b9bff619402"></a>
## `scb_draw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `base_element` | `int` | Индекс первой вершины или элемента индексного буфера для рисования. † |
| `num_elements` | `int` | Число вершин или элементов индексного буфера для рисования. † |
| `num_instances` | `int` | Число рисуемых экземпляров. † |

```c
SOKOL_CMDBUF_API_DECL void scb_draw ( scb_cmdbuf cb , int base_element , int num_elements , int num_instances )
```

команда рисования record

**Нативный результат:** `void`.

**Форма вызова [`scb_draw`](../image.lm2#L58316):**

```lm2
image\gpu\sokol\scb_draw(input_cb input_base_element input_num_elements input_num_instances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1395)

Источник: [sokol_cmdbuf.h:431](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L431) · [sokol_cmdbuf.h:432](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L432)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a199630b026537eb"></a>
## `scb_draw_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `base_element` | `int` | Индекс первой вершины или элемента индексного буфера для рисования. † |
| `num_elements` | `int` | Число вершин или элементов индексного буфера для рисования. † |
| `num_instances` | `int` | Число рисуемых экземпляров. † |
| `base_vertex` | `int` | Смещение базовой вершины индексированного рисования. † |
| `base_instance` | `int` | Начальный индекс экземпляра при рисовании. † |

```c
SOKOL_CMDBUF_API_DECL void scb_draw_ex ( scb_cmdbuf cb , int base_element , int num_elements , int num_instances , int base_vertex , int base_instance )
```

записать команду draw-ex

**Нативный результат:** `void`.

**Форма вызова [`scb_draw_ex`](../image.lm2#L58351):**

```lm2
image\gpu\sokol\scb_draw_ex(input_cb input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1405)

Источник: [sokol_cmdbuf.h:433](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L433) · [sokol_cmdbuf.h:434](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L434) · [sokol_cmdbuf.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L434)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f369882713cd681c"></a>
## `scb_draw_indirect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |
| `offset` | `int` | Смещение параметров команды в байтах внутри буфера косвенных команд. † |

```c
SOKOL_CMDBUF_API_DECL void scb_draw_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )
```

record косвенной команды рисования

**Нативный результат:** `void`.

**Форма вызова [`scb_draw_indirect`](../image.lm2#L58430):**

```lm2
image\gpu\sokol\scb_draw_indirect(input_cb input_buf input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1415)

Источник: [sokol_cmdbuf.h:435](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L435) · [sokol_cmdbuf.h:436](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L436) · [sokol_cmdbuf.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L436)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6dbac76ff62de967"></a>
## `scb_make_cmdbuf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_scb_cmdbuf_desc` | Описание буфера команд, задающее память и записываемые команды. † |

**Тип результата LMX:** `scb_cmdbuf`.

```c
SOKOL_CMDBUF_API_DECL scb_cmdbuf scb_make_cmdbuf ( const scb_cmdbuf_desc * desc )
```

создать object cmdbuf

**Нативный результат:** `scb_cmdbuf`.

**Форма вызова [`scb_make_cmdbuf`](../image.lm2#L59645):**

```lm2
image\gpu\sokol\scb_make_cmdbuf(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1270)

Источник: [sokol_cmdbuf.h:408](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L408) · [sokol_cmdbuf.h:409](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L409) · [sokol_cmdbuf.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L409)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_838140879eaa6e1a"></a>
## `scb_query_cmdbuf_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |

**Тип результата LMX:** `scb_cmdbuf_info`.

```c
SOKOL_CMDBUF_API_DECL scb_cmdbuf_info scb_query_cmdbuf_info ( scb_cmdbuf cb )
```

запросить свойства текущего командного buffer

**Нативный результат:** `scb_cmdbuf_info`.

**Форма вызова [`scb_query_cmdbuf_info`](../image.lm2#L60126):**

```lm2
image\gpu\sokol\scb_query_cmdbuf_info(input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1305)

Источник: [sokol_cmdbuf.h:444](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L444) · [sokol_cmdbuf.h:445](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L445)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7ecd18d74d578286"></a>
## `scb_query_cmdbuf_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |

**Тип результата LMX:** `scb_resource_state`.

```c
SOKOL_CMDBUF_API_DECL scb_resource_state scb_query_cmdbuf_state ( scb_cmdbuf cb )
```

состояние ресурса command buffer запроса (действительно, неудачно, недействительно)

**Нативный результат:** `scb_resource_state`.

**Форма вызова [`scb_query_cmdbuf_state`](../image.lm2#L60136):**

```lm2
image\gpu\sokol\scb_query_cmdbuf_state(input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1299)

Источник: [sokol_cmdbuf.h:442](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L442) · [sokol_cmdbuf.h:443](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L443)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f70805c15cb5d53d"></a>
## `scb_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |

```c
SOKOL_CMDBUF_API_DECL void scb_reset ( scb_cmdbuf cb )
```

сбросить записанный command buffer, отбросив его содержимое

**Нативный результат:** `void`.

**Форма вызова [`scb_reset`](../image.lm2#L60151):**

```lm2
image\gpu\sokol\scb_reset(input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1512)

Источник: [sokol_cmdbuf.h:414](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L414) · [sokol_cmdbuf.h:415](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L415)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f2d045ae349cc935"></a>
## `scb_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_scb_desc` | Настройки подсистемы буферов команд, выделения памяти и журналирования. † |

```c
SOKOL_CMDBUF_API_DECL void scb_setup ( const scb_desc * desc )
```

настройка sokol-cmdbuf

**Нативный результат:** `void`.

**Форма вызова [`scb_setup`](../image.lm2#L59655):**

```lm2
image\gpu\sokol\scb_setup(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1254)

Источник: [sokol_cmdbuf.h:403](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L403) · [sokol_cmdbuf.h:404](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L404) · [sokol_cmdbuf.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L404)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2688487161835955"></a>
## `scb_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_CMDBUF_API_DECL void scb_shutdown ( void )
```

завершение работы sokol-cmdbuf

**Нативный результат:** `void`.

**Форма вызова [`scb_shutdown`](../image.lm2#L59392):**

```lm2
image\gpu\sokol\scb_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_cmdbuf.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1263)

Источник: [sokol_cmdbuf.h:405](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L405) · [sokol_cmdbuf.h:406](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L406)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9473501d55c3ffb2"></a>
## `scb_submit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |

```c
SOKOL_CMDBUF_API_DECL void scb_submit ( scb_cmdbuf cb )
```

отправить командный buffer в sokol-gfx и перемотать командный buffer (вызов внутри прохода sokol-gfx)

**Нативный результат:** `void`.

**Форма вызова [`scb_submit`](../image.lm2#L60157):**

```lm2
image\gpu\sokol\scb_submit(input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_cmdbuf.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1445)

Источник: [sokol_cmdbuf.h:412](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L412) · [sokol_cmdbuf.h:413](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L413)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1b243b73f44475aa"></a>
## `sdtx_canvas`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `w` | `float` | Ширина прямоугольной области рисования. † |
| `h` | `float` | Высота прямоугольной области рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_canvas ( float w , float h )
```

установить новый размер виртуального холста в пикселях экрана

**Нативный результат:** `void`.

**Форма вызова [`sdtx_canvas`](../image.lm2#L57387):**

```lm2
image\gpu\sokol\sdtx_canvas(input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4522)

Источник: [sokol_debugtext.h:727](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L727) · [sokol_debugtext.h:728](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L728)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5ad1044ab21486a2"></a>
## `sdtx_color1i`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rgba` | `uint32_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color1i ( uint32_t rgba )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_color1i`](../image.lm2#L61806):**

```lm2
image\gpu\sokol\sdtx_color1i(input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4649)

Источник: [sokol_debugtext.h:748](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L748)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6bec9442227d3dbe"></a>
## `sdtx_color3b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color3b ( uint8_t r , uint8_t g , uint8_t b )
```

установить текущий цвет текста

**Нативный результат:** `void`.

**Форма вызова [`sdtx_color3b`](../image.lm2#L61892):**

```lm2
image\gpu\sokol\sdtx_color3b(input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4617)

Источник: [sokol_debugtext.h:743](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L743) · [sokol_debugtext.h:744](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L744)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0a9c2a9e3046e7b7"></a>
## `sdtx_color3f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color3f ( float r , float g , float b )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_color3f`](../image.lm2#L57311):**

```lm2
image\gpu\sokol\sdtx_color3f(input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4625)

Источник: [sokol_debugtext.h:745](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L745)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5f0110e15f8740ae"></a>
## `sdtx_color4b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_color4b`](../image.lm2#L61951):**

```lm2
image\gpu\sokol\sdtx_color4b(input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4633)

Источник: [sokol_debugtext.h:746](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L746)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1f90e5c76e116490"></a>
## `sdtx_color4f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color4f ( float r , float g , float b , float a )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_color4f`](../image.lm2#L57348):**

```lm2
image\gpu\sokol\sdtx_color4f(input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4641)

Источник: [sokol_debugtext.h:747](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L747)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9d159c9f4d3865db"></a>
## `sdtx_context_draw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `sdtx_context` | Контекст отрисовки отладочного текста. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_context_draw ( sdtx_context ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_context_draw`](../image.lm2#L60196):**

```lm2
image\gpu\sokol\sdtx_context_draw(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4731)

Источник: [sokol_debugtext.h:717](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L717)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_978a90d1e255b643"></a>
## `sdtx_context_draw_layer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `sdtx_context` | Контекст отрисовки отладочного текста. † |
| `layer_id` | `int` | Слой отладочного текста для выбора или рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_context_draw_layer ( sdtx_context ctx , int layer_id )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_context_draw_layer`](../image.lm2#L58453):**

```lm2
image\gpu\sokol\sdtx_context_draw_layer(input_ctx input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4747)

Источник: [sokol_debugtext.h:719](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L719) · [sokol_debugtext.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L719)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_dc4c2b0a6d97fb84"></a>
## `sdtx_crlf`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_crlf ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_crlf`](../image.lm2#L59397):**

```lm2
image\gpu\sokol\sdtx_crlf()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4608)

Источник: [sokol_debugtext.h:741](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L741)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_589bfb39595d12d6"></a>
## `sdtx_default_context`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sdtx_context`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_default_context ( void )
```

**Нативный результат:** `sdtx_context`.

**Форма вызова [`sdtx_default_context`](../image.lm2#L59127):**

```lm2
image\gpu\sokol\sdtx_default_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4501)

Источник: [sokol_debugtext.h:713](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L713)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d1b7aaddb5dce3ca"></a>
## `sdtx_destroy_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `sdtx_context` | Контекст отрисовки отладочного текста. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_destroy_context ( sdtx_context ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_destroy_context`](../image.lm2#L60201):**

```lm2
image\gpu\sokol\sdtx_destroy_context(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4473)

Источник: [sokol_debugtext.h:710](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L710)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_c338f542c7e21e39"></a>
## `sdtx_draw`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_draw ( void )
```

function рисования (вызов внутри прохода рендеринга sokol-gfx)

**Нативный результат:** `void`.

**Форма вызова [`sdtx_draw`](../image.lm2#L59403):**

```lm2
image\gpu\sokol\sdtx_draw()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4723)

Источник: [sokol_debugtext.h:715](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L715) · [sokol_debugtext.h:716](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L716)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_15b06f2fd6ab3c66"></a>
## `sdtx_draw_layer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer_id` | `int` | Слой отладочного текста для выбора или рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_draw_layer ( int layer_id )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_draw_layer`](../image.lm2#L57720):**

```lm2
image\gpu\sokol\sdtx_draw_layer(input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4739)

Источник: [sokol_debugtext.h:718](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L718) · [sokol_debugtext.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L718)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ef0e67f19d58f34e"></a>
## `sdtx_font`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_index` | `int` | Индекс настроенного шрифта отладочного текста. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_font ( int font_index )
```

переключиться на другой шрифт

**Нативный результат:** `void`.

**Форма вызова [`sdtx_font`](../image.lm2#L57680):**

```lm2
image\gpu\sokol\sdtx_font(input_font_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4513)

Источник: [sokol_debugtext.h:724](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L724) · [sokol_debugtext.h:725](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L725) · [sokol_debugtext.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L725)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9750597071322422"></a>
## `sdtx_font_c64`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_c64 ( void )
```

**Нативный результат:** `sdtx_font_desc_t`.

**Форма вызова [`sdtx_font_c64`](../image.lm2#L59140):**

```lm2
image\gpu\sokol\sdtx_font_c64()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4451)

Источник: [sokol_debugtext.h:705](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L705)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ad2b724a0d363f6e"></a>
## `sdtx_font_cpc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_cpc ( void )
```

**Нативный результат:** `sdtx_font_desc_t`.

**Форма вызова [`sdtx_font_cpc`](../image.lm2#L59145):**

```lm2
image\gpu\sokol\sdtx_font_cpc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4446)

Источник: [sokol_debugtext.h:704](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L704)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1c124ff15efc715e"></a>
## `sdtx_font_kc853`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_kc853 ( void )
```

встроенные данные шрифта (используйте для заполнения sdtx_desc.font[])

**Нативный результат:** `sdtx_font_desc_t`.

**Форма вызова [`sdtx_font_kc853`](../image.lm2#L59151):**

```lm2
image\gpu\sokol\sdtx_font_kc853()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4431)

Источник: [sokol_debugtext.h:700](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L700) · [sokol_debugtext.h:701](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L701)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a95e7f4998967af1"></a>
## `sdtx_font_kc854`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_kc854 ( void )
```

**Нативный результат:** `sdtx_font_desc_t`.

**Форма вызова [`sdtx_font_kc854`](../image.lm2#L59156):**

```lm2
image\gpu\sokol\sdtx_font_kc854()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4436)

Источник: [sokol_debugtext.h:702](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L702)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2310b78e995a933e"></a>
## `sdtx_font_oric`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_oric ( void )
```

**Нативный результат:** `sdtx_font_desc_t`.

**Форма вызова [`sdtx_font_oric`](../image.lm2#L59161):**

```lm2
image\gpu\sokol\sdtx_font_oric()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4456)

Источник: [sokol_debugtext.h:706](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L706)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_18148aed3c977434"></a>
## `sdtx_font_z1013`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_z1013 ( void )
```

**Нативный результат:** `sdtx_font_desc_t`.

**Форма вызова [`sdtx_font_z1013`](../image.lm2#L59166):**

```lm2
image\gpu\sokol\sdtx_font_z1013()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4441)

Источник: [sokol_debugtext.h:703](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L703)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f5daf4dc9ed8cedf"></a>
## `sdtx_get_cleared_fmt_buffer`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sdtx_range`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_range sdtx_get_cleared_fmt_buffer ( void )
```

Помощник по binding языка: получить внутренний buffer format printf

**Нативный результат:** `sdtx_range`.

**Форма вызова [`sdtx_get_cleared_fmt_buffer`](../image.lm2#L59175):**

```lm2
image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4713)

Источник: [sokol_debugtext.h:757](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L757) · [sokol_debugtext.h:758](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L758)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_eed6e1cce0f2ccae"></a>
## `sdtx_get_context`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sdtx_context`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_get_context ( void )
```

**Нативный результат:** `sdtx_context`.

**Форма вызова [`sdtx_get_context`](../image.lm2#L59132):**

```lm2
image\gpu\sokol\sdtx_get_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4496)

Источник: [sokol_debugtext.h:712](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L712)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_093d3a6c6fa8a54a"></a>
## `sdtx_home`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_home ( void )
```

function перемещения курсора (относительно начала координат в символьной сетке)

**Нативный результат:** `void`.

**Форма вызова [`sdtx_home`](../image.lm2#L59409):**

```lm2
image\gpu\sokol\sdtx_home()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4549)

Источник: [sokol_debugtext.h:733](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L733) · [sokol_debugtext.h:734](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L734)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a201bc2aea883220"></a>
## `sdtx_layer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer_id` | `int` | Слой отладочного текста для выбора или рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_layer ( int layer_id )
```

переключить слой рендеринга

**Нативный результат:** `void`.

**Форма вызова [`sdtx_layer`](../image.lm2#L57726):**

```lm2
image\gpu\sokol\sdtx_layer(input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4505)

Источник: [sokol_debugtext.h:721](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L721) · [sokol_debugtext.h:722](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L722) · [sokol_debugtext.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L722)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_61786012798584d1"></a>
## `sdtx_make_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sdtx_context_desc_t` | Настройки текстового контекста: вместимость текста, размеры холста и форматы целей рисования. † |

**Тип результата LMX:** `sdtx_context`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_make_context ( const sdtx_context_desc_t * desc )
```

контекстные function

**Нативный результат:** `sdtx_context`.

**Форма вызова [`sdtx_make_context`](../image.lm2#L59666):**

```lm2
image\gpu\sokol\sdtx_make_context(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4461)

Источник: [sokol_debugtext.h:708](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L708) · [sokol_debugtext.h:709](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L709) · [sokol_debugtext.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L709)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5772101e93494b4b"></a>
## `sdtx_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dx` | `float` | Горизонтальное смещение текстового курсора. † |
| `dy` | `float` | Вертикальное смещение текстового курсора. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_move ( float dx , float dy )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_move`](../image.lm2#L57195):**

```lm2
image\gpu\sokol\sdtx_move(input_dx input_dy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4583)

Источник: [sokol_debugtext.h:738](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L738) · [sokol_debugtext.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L738)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_201be948beb789c9"></a>
## `sdtx_move_x`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dx` | `float` | Горизонтальное смещение текстового курсора. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_move_x ( float dx )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_move_x`](../image.lm2#L57203):**

```lm2
image\gpu\sokol\sdtx_move_x(input_dx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4592)

Источник: [sokol_debugtext.h:739](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L739) · [sokol_debugtext.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L739)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_8ab59d57a4895e3a"></a>
## `sdtx_move_y`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dy` | `float` | Вертикальное смещение текстового курсора. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_move_y ( float dy )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_move_y`](../image.lm2#L57211):**

```lm2
image\gpu\sokol\sdtx_move_y(input_dy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4600)

Источник: [sokol_debugtext.h:740](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L740) · [sokol_debugtext.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L740)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_203dc6b697e9ade7"></a>
## `sdtx_origin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_origin ( float x , float y )
```

установить новое начало координат в сетке символов

**Нативный результат:** `void`.

**Форма вызова [`sdtx_origin`](../image.lm2#L57406):**

```lm2
image\gpu\sokol\sdtx_origin(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4540)

Источник: [sokol_debugtext.h:730](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L730) · [sokol_debugtext.h:731](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L731)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_644b59e63d606722"></a>
## `sdtx_pos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_pos ( float x , float y )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_pos`](../image.lm2#L57412):**

```lm2
image\gpu\sokol\sdtx_pos(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4558)

Источник: [sokol_debugtext.h:735](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L735)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1908f83534139a83"></a>
## `sdtx_pos_x`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_pos_x ( float x )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_pos_x`](../image.lm2#L57395):**

```lm2
image\gpu\sokol\sdtx_pos_x(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4567)

Источник: [sokol_debugtext.h:736](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L736)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7eb3a91df056ef72"></a>
## `sdtx_pos_y`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `y` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_pos_y ( float y )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_pos_y`](../image.lm2#L57642):**

```lm2
image\gpu\sokol\sdtx_pos_y(input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4575)

Источник: [sokol_debugtext.h:737](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L737)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_3f19a11d23165678"></a>
## `sdtx_printf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
SOKOL_DEBUGTEXT_API_DECL int sdtx_printf ( const char * fmt , ... ) SOKOL_DEBUGTEXT_PRINTF_ATTR
```

**Нативный результат:** `int`.

**Форма вызова `sdtx_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [sokol_debugtext.h:4700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4700)

Источник: [sokol_debugtext.h:754](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L754)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0636c408909c897a"></a>
## `sdtx_putc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ для добавления в отладочный текст. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_putc ( char c )
```

рендеринг текста

**Нативный результат:** `void`.

**Форма вызова [`sdtx_putc`](../image.lm2#L56603):**

```lm2
image\gpu\sokol\sdtx_putc(input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4657)

Источник: [sokol_debugtext.h:750](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L750) · [sokol_debugtext.h:751](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L751) · [sokol_debugtext.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L751)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_96a532c193633905"></a>
## `sdtx_putr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `len` | `int` | Количество символов, добавляемых из текстового диапазона. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_putr ( const char * str , int len )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_putr`](../image.lm2#L57759):**

```lm2
image\gpu\sokol\sdtx_putr(input_str input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4676)

Источник: [sokol_debugtext.h:753](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L753) · [sokol_debugtext.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0649b9dc2dca3ce5"></a>
## `sdtx_puts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_puts ( const char * str )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_puts`](../image.lm2#L56692):**

```lm2
image\gpu\sokol\sdtx_puts(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4665)

Источник: [sokol_debugtext.h:752](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L752)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bf10a822c4e5deec"></a>
## `sdtx_set_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `sdtx_context` | Контекст отрисовки отладочного текста. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_set_context ( sdtx_context ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_set_context`](../image.lm2#L60206):**

```lm2
image\gpu\sokol\sdtx_set_context(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4485)

Источник: [sokol_debugtext.h:711](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L711)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_3a78e512e288d930"></a>
## `sdtx_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sdtx_desc_t` | Настройки отладочного текста: шрифты, исходный контекст и ресурсы. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_setup ( const sdtx_desc_t * desc )
```

инициализация/выключение

**Нативный результат:** `void`.

**Форма вызова [`sdtx_setup`](../image.lm2#L59676):**

```lm2
image\gpu\sokol\sdtx_setup(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4408)

Источник: [sokol_debugtext.h:696](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L696) · [sokol_debugtext.h:697](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L697) · [sokol_debugtext.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L697)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7dd2b9d55b20b83a"></a>
## `sdtx_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_shutdown ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_shutdown`](../image.lm2#L59414):**

```lm2
image\gpu\sokol\sdtx_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_debugtext.h:4420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4420)

Источник: [sokol_debugtext.h:698](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L698)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_fe3196d5d07f52ad"></a>
## `sdtx_vprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `args` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
SOKOL_DEBUGTEXT_API_DECL int sdtx_vprintf ( const char * fmt , va_list args )
```

**Нативный результат:** `int`.

**Форма вызова [`sdtx_vprintf`](../image.lm2#L57794):**

```lm2
image\gpu\sokol\sdtx_vprintf(input_fmt input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_debugtext.h:4690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4690)

Источник: [sokol_debugtext.h:755](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L755)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_14f001ecf379b527"></a>
## `sfb_destroy_framebuffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_destroy_framebuffer ( sfb_framebuffer fb )
```

уничтожить object фреймбуфера

**Нативный результат:** `void`.

**Форма вызова [`sfb_destroy_framebuffer`](../image.lm2#L60276):**

```lm2
image\gpu\sokol\sfb_destroy_framebuffer(input_fb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_framebuffer.h:5539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5539)

Источник: [sokol_framebuffer.h:538](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L538) · [sokol_framebuffer.h:539](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L539)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4bb429fb25b09e58"></a>
## `sfb_make_framebuffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sfb_framebuffer_desc` | Размеры буфера кадра, форматы присоединений и параметры выборок. † |

**Тип результата LMX:** `sfb_framebuffer`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer sfb_make_framebuffer ( const sfb_framebuffer_desc * desc )
```

создать object фреймбуфера

**Нативный результат:** `sfb_framebuffer`.

**Форма вызова [`sfb_make_framebuffer`](../image.lm2#L59697):**

```lm2
image\gpu\sokol\sfb_make_framebuffer(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_framebuffer.h:5526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5526)

Источник: [sokol_framebuffer.h:536](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L536) · [sokol_framebuffer.h:537](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L537) · [sokol_framebuffer.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L537)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_46973499858fb29b"></a>
## `sfb_query_framebuffer_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |

**Тип результата LMX:** `sfb_framebuffer_desc`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_desc sfb_query_framebuffer_desc ( sfb_framebuffer fb )
```

запросить описание framebuffer с исправленными значениями по умолчанию

**Нативный результат:** `sfb_framebuffer_desc`.

**Форма вызова [`sfb_query_framebuffer_desc`](../image.lm2#L60247):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_desc(input_fb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_framebuffer.h:5594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5594)

Источник: [sokol_framebuffer.h:553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L553) · [sokol_framebuffer.h:554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L554)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a342b8e63fa0d465"></a>
## `sfb_query_framebuffer_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |

**Тип результата LMX:** `sfb_framebuffer_info`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_info sfb_query_framebuffer_info ( sfb_framebuffer fb )
```

запросить текущие свойства фреймбуфера

**Нативный результат:** `sfb_framebuffer_info`.

**Форма вызова [`sfb_query_framebuffer_info`](../image.lm2#L60257):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_info(input_fb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_framebuffer.h:5560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5560)

Источник: [sokol_framebuffer.h:551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L551) · [sokol_framebuffer.h:552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L552)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_037e1ee040cc35cc"></a>
## `sfb_query_framebuffer_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |

**Тип результата LMX:** `sfb_resource_state`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_resource_state sfb_query_framebuffer_state ( sfb_framebuffer fb )
```

запрос состояния ресурса framebuffer (действителен или недействителен)

**Нативный результат:** `sfb_resource_state`.

**Форма вызова [`sfb_query_framebuffer_state`](../image.lm2#L60267):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_state(input_fb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_framebuffer.h:5554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5554)

Источник: [sokol_framebuffer.h:549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L549) · [sokol_framebuffer.h:550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L550)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_28e1fb3c968a5a5c"></a>
## `sfb_render`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_render ( sfb_framebuffer fb )
```

рисовать содержимое фреймбуфера с помощью shader по умолчанию (должен вызываться внутри прохода рендеринга sokol-gfx)

**Нативный результат:** `void`.

**Форма вызова [`sfb_render`](../image.lm2#L60282):**

```lm2
image\gpu\sokol\sfb_render(input_fb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_framebuffer.h:5708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5708)

Источник: [sokol_framebuffer.h:544](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L544) · [sokol_framebuffer.h:545](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L545)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bfc15723a39ef88a"></a>
## `sfb_render_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |
| `desc` | `@const_sfb_render_desc` | Параметры вывода буфера кадра, включая целевой прямоугольник и состояние рисования. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_render_ex ( sfb_framebuffer fb , const sfb_render_desc * desc )
```

отрисовать содержимое фреймбуфера с помощью внедренного shader (должен вызываться внутри прохода рендеринга sokol-gfx)

**Нативный результат:** `void`.

**Форма вызова [`sfb_render_ex`](../image.lm2#L58465):**

```lm2
image\gpu\sokol\sfb_render_ex(input_fb input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_framebuffer.h:5714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5714)

Источник: [sokol_framebuffer.h:546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L546) · [sokol_framebuffer.h:547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L547) · [sokol_framebuffer.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L547)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_52e8da7ad0fd667e"></a>
## `sfb_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |
| `desc` | `@const_sfb_resize_desc` | Дескриптор буфера кадра и новые размеры для изменения размера. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_FRAMEBUFFER_API_DECL bool sfb_resize ( sfb_framebuffer fb , const sfb_resize_desc * desc )
```

изменить размер внутренних изображений (без операций, если изменение размера не требуется), вернуть true, когда изображения необходимо создать заново

**Нативный результат:** `bool`.

**Форма вызова [`sfb_resize`](../image.lm2#L58478):**

```lm2
image\gpu\sokol\sfb_resize(input_fb input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_framebuffer.h:5612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5612)

Источник: [sokol_framebuffer.h:540](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L540) · [sokol_framebuffer.h:541](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L541) · [sokol_framebuffer.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L541)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_11c4cd32053f073a"></a>
## `sfb_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sfb_desc` | Настройка помощника буфера кадра: пул ресурсов, выделение памяти и журналирование. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_setup ( const sfb_desc * desc )
```

настройка сокол-фреймбуфера

**Нативный результат:** `void`.

**Форма вызова [`sfb_setup`](../image.lm2#L59686):**

```lm2
image\gpu\sokol\sfb_setup(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_framebuffer.h:5506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5506)

Источник: [sokol_framebuffer.h:531](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L531) · [sokol_framebuffer.h:532](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L532) · [sokol_framebuffer.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L532)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_277e5712b3f60aaa"></a>
## `sfb_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_shutdown ( void )
```

выключение sokol-framebuffer

**Нативный результат:** `void`.

**Форма вызова [`sfb_shutdown`](../image.lm2#L59420):**

```lm2
image\gpu\sokol\sfb_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_framebuffer.h:5517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5517)

Источник: [sokol_framebuffer.h:533](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L533) · [sokol_framebuffer.h:534](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L534)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_54a5499b232860c8"></a>
## `sfb_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |
| `desc` | `@const_sfb_update_desc` | Дескриптор буфера кадра и данные пикселей для обновления его изображения. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_update ( sfb_framebuffer fb , const sfb_update_desc * desc )
```

обновить содержимое framebuffer и/или цветовой палитры (должен вызываться вне любого прохода sokol-gfx)

**Нативный результат:** `void`.

**Форма вызова [`sfb_update`](../image.lm2#L58490):**

```lm2
image\gpu\sokol\sfb_update(input_fb input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_framebuffer.h:5648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5648)

Источник: [sokol_framebuffer.h:542](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L542) · [sokol_framebuffer.h:543](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L543) · [sokol_framebuffer.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L543)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_29e32547e7c87923"></a>
## `sfetch_bind_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |
| `buffer` | `sfetch_range_t` | Область памяти для получения загружаемых данных файла. † |

```c
SOKOL_FETCH_API_DECL void sfetch_bind_buffer ( sfetch_handle_t h , sfetch_range_t buffer )
```

привязать buffer данных к запросу (запрос в настоящее время не должен иметь привязки к buffer, должен вызываться из callback ответа

**Нативный результат:** `void`.

**Форма вызова [`sfetch_bind_buffer`](../image.lm2#L58503):**

```lm2
image\gpu\sokol\sfetch_bind_buffer(input_h input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_fetch.h:2748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2748)

Источник: [sokol_fetch.h:1105](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1105) · [sokol_fetch.h:1106](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1106) · [sokol_fetch.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1106)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1d1d0999cd245bf5"></a>
## `sfetch_cancel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |

```c
SOKOL_FETCH_API_DECL void sfetch_cancel ( sfetch_handle_t h )
```

отменить запрос, который находится в стадии выполнения (вызовет callback ответа с помощью .cancelled + .finished)

**Нативный результат:** `void`.

**Форма вызова [`sfetch_cancel`](../image.lm2#L60363):**

```lm2
image\gpu\sokol\sfetch_cancel(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_fetch.h:2795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2795)

Источник: [sokol_fetch.h:1109](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1109) · [sokol_fetch.h:1110](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1110)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d57e6fa33b499ea4"></a>
## `sfetch_continue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |

```c
SOKOL_FETCH_API_DECL void sfetch_continue ( sfetch_handle_t h )
```

продолжить приостановленный запрос

**Нативный результат:** `void`.

**Форма вызова [`sfetch_continue`](../image.lm2#L60369):**

```lm2
image\gpu\sokol\sfetch_continue(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_fetch.h:2785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2785)

Источник: [sokol_fetch.h:1113](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1113) · [sokol_fetch.h:1114](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1114)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e030d28b9a93e786"></a>
## `sfetch_desc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sfetch_desc_t`.

```c
SOKOL_FETCH_API_DECL sfetch_desc_t sfetch_desc ( void )
```

получить структуру desc, переданную в sfetch_setup()

**Нативный результат:** `sfetch_desc_t`.

**Форма вызова [`sfetch_desc`](../image.lm2#L59184):**

```lm2
image\gpu\sokol\sfetch_desc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_fetch.h:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2679)

Источник: [sokol_fetch.h:1091](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1091) · [sokol_fetch.h:1092](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1092)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_c816a048b9fc50a1"></a>
## `sfetch_dowork`

### Аргументы

Без аргументов.

```c
SOKOL_FETCH_API_DECL void sfetch_dowork ( void )
```

выполняет покадровую работу, перемещает запросы в thread IO и из них, а также вызывает callback ответов

**Нативный результат:** `void`.

**Форма вызова [`sfetch_dowork`](../image.lm2#L59426):**

```lm2
image\gpu\sokol\sfetch_dowork()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_fetch.h:2729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2729)

Источник: [sokol_fetch.h:1102](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1102) · [sokol_fetch.h:1103](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1103)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a423a31cacd78c04"></a>
## `sfetch_handle_valid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_FETCH_API_DECL bool sfetch_handle_valid ( sfetch_handle_t h )
```

вернуть true, если handle действителен *и* запрос активен

**Нативный результат:** `bool`.

**Форма вызова [`sfetch_handle_valid`](../image.lm2#L60343):**

```lm2
image\gpu\sokol\sfetch_handle_valid(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_fetch.h:2693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2693)

Источник: [sokol_fetch.h:1100](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1100) · [sokol_fetch.h:1101](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1101)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_cd4725b56a252026"></a>
## `sfetch_max_path`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_FETCH_API_DECL int sfetch_max_path ( void )
```

вернуть значение значения конфигурации реализации SFETCH_MAX_PATH

**Нативный результат:** `int`.

**Форма вызова [`sfetch_max_path`](../image.lm2#L58975):**

```lm2
image\gpu\sokol\sfetch_max_path()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_fetch.h:2689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2689)

Источник: [sokol_fetch.h:1095](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1095) · [sokol_fetch.h:1096](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1096)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_335889a590959b85"></a>
## `sfetch_max_userdata_bytes`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_FETCH_API_DECL int sfetch_max_userdata_bytes ( void )
```

вернуть максимальный размер пользовательских данных в byte (SFETCH_MAX_USERDATA_UINT64 * sizeof(uint64_t))

**Нативный результат:** `int`.

**Форма вызова [`sfetch_max_userdata_bytes`](../image.lm2#L58981):**

```lm2
image\gpu\sokol\sfetch_max_userdata_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_fetch.h:2685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2685)

Источник: [sokol_fetch.h:1093](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1093) · [sokol_fetch.h:1094](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1094)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_33535e37564a56ae"></a>
## `sfetch_pause`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |

```c
SOKOL_FETCH_API_DECL void sfetch_pause ( sfetch_handle_t h )
```

приостановить запрос (будет вызывать callback ответа каждый frame с .paused)

**Нативный результат:** `void`.

**Форма вызова [`sfetch_pause`](../image.lm2#L60375):**

```lm2
image\gpu\sokol\sfetch_pause(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_fetch.h:2775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2775)

Источник: [sokol_fetch.h:1111](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1111) · [sokol_fetch.h:1112](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1112)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_284b03b8528bb0ac"></a>
## `sfetch_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `request` | `@const_sfetch_request_t` | Асинхронный запрос файла, задающий путь, диапазон, буфер и функцию обратного вызова. † |

**Тип результата LMX:** `sfetch_handle_t`.

```c
SOKOL_FETCH_API_DECL sfetch_handle_t sfetch_send ( const sfetch_request_t * request )
```

отправить запрос на выборку, получить handle для обратного запроса

**Нативный результат:** `sfetch_handle_t`.

**Форма вызова [`sfetch_send`](../image.lm2#L59718):**

```lm2
image\gpu\sokol\sfetch_send(input_request)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_fetch.h:2703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2703)

Источник: [sokol_fetch.h:1098](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1098) · [sokol_fetch.h:1099](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1099) · [sokol_fetch.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1099)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4d0aa44ade260cb3"></a>
## `sfetch_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sfetch_desc_t` | Ограничения асинхронной загрузки, число каналов и линий, параметры памяти и журнала. † |

```c
SOKOL_FETCH_API_DECL void sfetch_setup ( const sfetch_desc_t * desc )
```

настройка sokol-fetch (может вызываться в нескольких thread)

**Нативный результат:** `void`.

**Форма вызова [`sfetch_setup`](../image.lm2#L59707):**

```lm2
image\gpu\sokol\sfetch_setup(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_fetch.h:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2630)

Источник: [sokol_fetch.h:1085](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1085) · [sokol_fetch.h:1086](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1086) · [sokol_fetch.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_fetch.h#L1086)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6ac27dcbe143a197"></a>
## `sfetch_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_FETCH_API_DECL void sfetch_shutdown ( void )
```

отказаться от context sokol-fetch

**Нативный результат:** `void`.

**Форма вызова [`sfetch_shutdown`](../image.lm2#L59432):**

```lm2
image\gpu\sokol\sfetch_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_fetch.h:2658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2658)

Источник: [sokol_fetch.h:1087](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1087) · [sokol_fetch.h:1088](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1088)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a7de266250cd401c"></a>
## `sfetch_unbind_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |

**Тип результата LMX:** `@`.

```c
SOKOL_FETCH_API_DECL void * sfetch_unbind_buffer ( sfetch_handle_t h )
```

очищает «binding buffer» запроса, возвращает pointer предыдущего buffer (может быть 0), должен вызываться из callback ответа

**Нативный результат:** `void *`.

**Форма вызова [`sfetch_unbind_buffer`](../image.lm2#L60354):**

```lm2
image\gpu\sokol\sfetch_unbind_buffer(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_fetch.h:2760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2760)

Источник: [sokol_fetch.h:1107](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1107) · [sokol_fetch.h:1108](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1108)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4d8a6f54865540f1"></a>
## `sfetch_valid`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_FETCH_API_DECL bool sfetch_valid ( void )
```

вернуть true, если sokol-fetch настроен

**Нативный результат:** `bool`.

**Форма вызова [`sfetch_valid`](../image.lm2#L59049):**

```lm2
image\gpu\sokol\sfetch_valid()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_fetch.h:2674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2674)

Источник: [sokol_fetch.h:1089](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1089) · [sokol_fetch.h:1090](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1090)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b1cea3acbd560b9f"></a>
## `sg_add_commit_listener`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `listener` | `sg_commit_listener` | Функция уведомления о завершении кадра и связанный пользовательский контекст. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_add_commit_listener ( sg_commit_listener listener )
```

**Нативный результат:** `bool`.

**Форма вызова [`sg_add_commit_listener`](../image.lm2#L60583):**

```lm2
image\gpu\sokol\sg_add_commit_listener(input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30119)

Источник: [sokol_gfx.h:6293](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6293) · [sokol_gfx.h:6293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6293)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_add_commit_listener](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6293)


<a id="method-capi_09738acafa7e4d1a"></a>
## `sg_alloc_buffer`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_buffer`.

```c
SOKOL_GFX_API_DECL sg_buffer sg_alloc_buffer ( void )
```

отдельное распределение и инициализация ресурсов (для асинхронной настройки)

**Нативный результат:** `sg_buffer`.

**Форма вызова [`sg_alloc_buffer`](../image.lm2#L59208):**

```lm2
image\gpu\sokol\sg_alloc_buffer()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28915)

Источник: [sokol_gfx.h:6390](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6390) · [sokol_gfx.h:6391](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6391)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_alloc_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6391)


<a id="method-capi_8c88be59670521a9"></a>
## `sg_alloc_image`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_image`.

```c
SOKOL_GFX_API_DECL sg_image sg_alloc_image ( void )
```

**Нативный результат:** `sg_image`.

**Форма вызова [`sg_alloc_image`](../image.lm2#L59241):**

```lm2
image\gpu\sokol\sg_alloc_image()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28922)

Источник: [sokol_gfx.h:6392](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6392)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_alloc_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6392)


<a id="method-capi_1f290f1c1e6f4239"></a>
## `sg_alloc_pipeline`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_pipeline`.

```c
SOKOL_GFX_API_DECL sg_pipeline sg_alloc_pipeline ( void )
```

**Нативный результат:** `sg_pipeline`.

**Форма вызова [`sg_alloc_pipeline`](../image.lm2#L59265):**

```lm2
image\gpu\sokol\sg_alloc_pipeline()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28943)

Источник: [sokol_gfx.h:6395](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6395)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_alloc_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6395)


<a id="method-capi_7a597791f21655cb"></a>
## `sg_alloc_sampler`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_sampler`.

```c
SOKOL_GFX_API_DECL sg_sampler sg_alloc_sampler ( void )
```

**Нативный результат:** `sg_sampler`.

**Форма вызова [`sg_alloc_sampler`](../image.lm2#L59273):**

```lm2
image\gpu\sokol\sg_alloc_sampler()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28929)

Источник: [sokol_gfx.h:6393](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6393)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_alloc_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6393)


<a id="method-capi_7782fbd68a4798e7"></a>
## `sg_alloc_shader`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_shader`.

```c
SOKOL_GFX_API_DECL sg_shader sg_alloc_shader ( void )
```

**Нативный результат:** `sg_shader`.

**Форма вызова [`sg_alloc_shader`](../image.lm2#L59281):**

```lm2
image\gpu\sokol\sg_alloc_shader()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28936)

Источник: [sokol_gfx.h:6394](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6394)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_alloc_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6394)


<a id="method-capi_20c05f0bb70312b2"></a>
## `sg_alloc_view`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_view`.

```c
SOKOL_GFX_API_DECL sg_view sg_alloc_view ( void )
```

**Нативный результат:** `sg_view`.

**Форма вызова [`sg_alloc_view`](../image.lm2#L59305):**

```lm2
image\gpu\sokol\sg_alloc_view()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28950)

Источник: [sokol_gfx.h:6396](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6396)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_alloc_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6396)


<a id="method-capi_5ef6423c728e1edd"></a>
## `sg_apply_bindings`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bindings` | `@const_sg_bindings` | Графические привязки буферов вершин и индексов, изображений и сэмплеров. † |

```c
SOKOL_GFX_API_DECL void sg_apply_bindings ( const sg_bindings * bindings )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_apply_bindings`](../image.lm2#L59727):**

```lm2
image\gpu\sokol\sg_apply_bindings(input_bindings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29628)

Источник: [sokol_gfx.h:6317](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6317)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_apply_bindings](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6317)


<a id="method-capi_087c95bdd70e1fc1"></a>
## `sg_apply_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

```c
SOKOL_GFX_API_DECL void sg_apply_pipeline ( sg_pipeline pip )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_apply_pipeline`](../image.lm2#L61076):**

```lm2
image\gpu\sokol\sg_apply_pipeline(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29604)

Источник: [sokol_gfx.h:6316](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6316)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_apply_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6316)


<a id="method-capi_86db32f9d39f32da"></a>
## `sg_apply_scissor_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `width` | `int` | Ширина прямоугольной области рисования. † |
| `height` | `int` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_GFX_API_DECL void sg_apply_scissor_rect ( int x , int y , int width , int height , bool origin_top_left )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_apply_scissor_rect`](../image.lm2#L58132):**

```lm2
image\gpu\sokol\sg_apply_scissor_rect(input_x input_y input_width input_height input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29585)

Источник: [sokol_gfx.h:6314](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6314)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_apply_scissor_rect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6314)


<a id="method-capi_a2b04e4f0e06e0de"></a>
## `sg_apply_scissor_rectf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `width` | `float` | Ширина прямоугольной области рисования. † |
| `height` | `float` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_GFX_API_DECL void sg_apply_scissor_rectf ( float x , float y , float width , float height , bool origin_top_left )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_apply_scissor_rectf`](../image.lm2#L57903):**

```lm2
image\gpu\sokol\sg_apply_scissor_rectf(input_x input_y input_width input_height input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29600)

Источник: [sokol_gfx.h:6315](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6315)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_apply_scissor_rectf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6315)


<a id="method-capi_1f513f20dc749dec"></a>
## `sg_apply_uniforms`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ub_slot` | `int` | Слот блока uniform-параметров шейдера для передаваемых данных. † |
| `data` | `@const_sg_range` | Описание области памяти с адресом и размером. † |

```c
SOKOL_GFX_API_DECL void sg_apply_uniforms ( int ub_slot , const sg_range * data )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_apply_uniforms`](../image.lm2#L58167):**

```lm2
image\gpu\sokol\sg_apply_uniforms(input_ub_slot input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29711)

Источник: [sokol_gfx.h:6318](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6318) · [sokol_gfx.h:6318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6318)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_apply_uniforms](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6318)


<a id="method-capi_fbde6b549d6a895c"></a>
## `sg_apply_viewport`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `width` | `int` | Ширина прямоугольной области рисования. † |
| `height` | `int` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_GFX_API_DECL void sg_apply_viewport ( int x , int y , int width , int height , bool origin_top_left )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_apply_viewport`](../image.lm2#L58141):**

```lm2
image\gpu\sokol\sg_apply_viewport(input_x input_y input_width input_height input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29566)

Источник: [sokol_gfx.h:6312](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6312)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_apply_viewport](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6312)


<a id="method-capi_b8ac36f1eb9b01b3"></a>
## `sg_apply_viewportf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `width` | `float` | Ширина прямоугольной области рисования. † |
| `height` | `float` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_GFX_API_DECL void sg_apply_viewportf ( float x , float y , float width , float height , bool origin_top_left )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_apply_viewportf`](../image.lm2#L57912):**

```lm2
image\gpu\sokol\sg_apply_viewportf(input_x input_y input_width input_height input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29581)

Источник: [sokol_gfx.h:6313](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6313)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_apply_viewportf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6313)


<a id="method-capi_083a7f9f856384e9"></a>
## `sg_begin_pass`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pass` | `@const_sg_pass` | Присоединения прохода рисования, действия очистки/загрузки и выбор цепочки вывода. † |

```c
SOKOL_GFX_API_DECL void sg_begin_pass ( const sg_pass * pass )
```

function рендеринга и вычисления

**Нативный результат:** `void`.

**Форма вызова [`sg_begin_pass`](../image.lm2#L59814):**

```lm2
image\gpu\sokol\sg_begin_pass(input_pass)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29521)

Источник: [sokol_gfx.h:6310](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6310) · [sokol_gfx.h:6311](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6311) · [sokol_gfx.h:6311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6311)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_begin_pass](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6311)


<a id="method-capi_f135ca15f0fa0ae5"></a>
## `sg_color_lerp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `color_a` | `@const_sg_color` | Значение цвета RGBA. † |
| `color_b` | `@const_sg_color` | Значение цвета RGBA. † |
| `amount` | `float` | Коэффициент интерполяции между двумя исходными цветами. † |

**Тип результата LMX:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_lerp ( const sg_color * color_a , const sg_color * color_b , float amount )
```

**Нативный результат:** `sg_color`.

**Форма вызова [`sg_color_lerp`](../image.lm2#L58193):**

```lm2
image\gpu\sokol\sg_color_lerp(input_color_a input_color_b input_amount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_color.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1114)

Источник: [sokol_color.h:157](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L157) · [sokol_color.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L157)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_47d704b9cc76d005"></a>
## `sg_color_lerp_precise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `color_a` | `@const_sg_color` | Значение цвета RGBA. † |
| `color_b` | `@const_sg_color` | Значение цвета RGBA. † |
| `amount` | `float` | Коэффициент интерполяции между двумя исходными цветами. † |

**Тип результата LMX:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_lerp_precise ( const sg_color * color_a , const sg_color * color_b , float amount )
```

**Нативный результат:** `sg_color`.

**Форма вызова [`sg_color_lerp_precise`](../image.lm2#L58200):**

```lm2
image\gpu\sokol\sg_color_lerp_precise(input_color_a input_color_b input_amount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_color.h:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1126)

Источник: [sokol_color.h:158](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L158) · [sokol_color.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L158)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_487ac5882f456983"></a>
## `sg_color_multiply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `color` | `@const_sg_color` | Значение цвета RGBA. † |
| `scale` | `float` | Скалярный множитель компонент исходного цвета. † |

**Тип результата LMX:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_multiply ( const sg_color * color , float scale )
```

**Нативный результат:** `sg_color`.

**Форма вызова [`sg_color_multiply`](../image.lm2#L58179):**

```lm2
image\gpu\sokol\sg_color_multiply(input_color input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_color.h:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1138)

Источник: [sokol_color.h:159](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L159) · [sokol_color.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L159)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e1680854d18b5ae7"></a>
## `sg_commit`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_commit ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_commit`](../image.lm2#L59437):**

```lm2
image\gpu\sokol\sg_commit()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:29857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29857)

Источник: [sokol_gfx.h:6325](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6325)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_commit](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6325)


<a id="method-capi_d8914ac9086374e8"></a>
## `sg_copy_buffer_to_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_copy_buffer_to_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_copy_buffer_to_buffer ( const sg_copy_buffer_to_buffer_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_copy_buffer_to_buffer`](../image.lm2#L59757):**

```lm2
image\gpu\sokol\sg_copy_buffer_to_buffer(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30002)

Источник: [sokol_gfx.h:6334](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6334)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_copy_buffer_to_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6334)


<a id="method-capi_c78ffec26a83a3f8"></a>
## `sg_copy_buffer_to_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_copy_buffer_to_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_copy_buffer_to_image ( const sg_copy_buffer_to_image_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_copy_buffer_to_image`](../image.lm2#L59766):**

```lm2
image\gpu\sokol\sg_copy_buffer_to_image(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30031)

Источник: [sokol_gfx.h:6335](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6335)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_copy_buffer_to_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6335)


<a id="method-capi_9ae0a1c3111dc8ee"></a>
## `sg_copy_image_to_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_copy_image_to_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_copy_image_to_image ( const sg_copy_image_to_image_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_copy_image_to_image`](../image.lm2#L59775):**

```lm2
image\gpu\sokol\sg_copy_image_to_image(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30067)

Источник: [sokol_gfx.h:6336](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6336)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_copy_image_to_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6336)


<a id="method-capi_6327a15c0ca548e6"></a>
## `sg_d3d11_device`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_d3d11_device ( void )
```

D3D11: вернуть ID3D11Device

**Нативный результат:** `const void *`.

**Форма вызова [`sg_d3d11_device`](../image.lm2#L58828):**

```lm2
image\gpu\sokol\sg_d3d11_device()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30548)

Источник: [sokol_gfx.h:6546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6546) · [sokol_gfx.h:6547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6547)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_d3d11_device](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6547)


<a id="method-capi_ff2fbfe62da9a483"></a>
## `sg_d3d11_device_context`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_d3d11_device_context ( void )
```

D3D11: вернуть ID3D11DeviceContext

**Нативный результат:** `const void *`.

**Форма вызова [`sg_d3d11_device_context`](../image.lm2#L58834):**

```lm2
image\gpu\sokol\sg_d3d11_device_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30556)

Источник: [sokol_gfx.h:6548](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6548) · [sokol_gfx.h:6549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6549)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_d3d11_device_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6549)


<a id="method-capi_50a0653fa3bea8e9"></a>
## `sg_d3d11_query_buffer_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_d3d11_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_buffer_info sg_d3d11_query_buffer_info ( sg_buffer buf )
```

D3D11: получить object ресурсов внутреннего buffer.

**Нативный результат:** `sg_d3d11_buffer_info`.

**Форма вызова [`sg_d3d11_query_buffer_info`](../image.lm2#L60445):**

```lm2
image\gpu\sokol\sg_d3d11_query_buffer_info(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30564)

Источник: [sokol_gfx.h:6550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6550) · [sokol_gfx.h:6551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6551)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_d3d11_query_buffer_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6551)


<a id="method-capi_ca06fc0762145145"></a>
## `sg_d3d11_query_image_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_d3d11_image_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_image_info sg_d3d11_query_image_info ( sg_image img )
```

D3D11: получить внутренние object ресурсов изображения.

**Нативный результат:** `sg_d3d11_image_info`.

**Форма вызова [`sg_d3d11_query_image_info`](../image.lm2#L60778):**

```lm2
image\gpu\sokol\sg_d3d11_query_image_info(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30578)

Источник: [sokol_gfx.h:6552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6552) · [sokol_gfx.h:6553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6553)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_d3d11_query_image_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6553)


<a id="method-capi_fc6dbc9febb90a87"></a>
## `sg_d3d11_query_pipeline_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

**Тип результата LMX:** `sg_d3d11_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_pipeline_info sg_d3d11_query_pipeline_info ( sg_pipeline pip )
```

D3D11: получить object ресурсов внутреннего конвейера.

**Нативный результат:** `sg_d3d11_pipeline_info`.

**Форма вызова [`sg_d3d11_query_pipeline_info`](../image.lm2#L61021):**

```lm2
image\gpu\sokol\sg_d3d11_query_pipeline_info(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30626)

Источник: [sokol_gfx.h:6558](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6558) · [sokol_gfx.h:6559](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6559)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_d3d11_query_pipeline_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6559)


<a id="method-capi_afee6860332f9683"></a>
## `sg_d3d11_query_sampler_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

**Тип результата LMX:** `sg_d3d11_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_sampler_info sg_d3d11_query_sampler_info ( sg_sampler smp )
```

D3D11: получить внутренние object ресурсов сэмплера.

**Нативный результат:** `sg_d3d11_sampler_info`.

**Форма вызова [`sg_d3d11_query_sampler_info`](../image.lm2#L61177):**

```lm2
image\gpu\sokol\sg_d3d11_query_sampler_info(input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30594)

Источник: [sokol_gfx.h:6554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6554) · [sokol_gfx.h:6555](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6555)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_d3d11_query_sampler_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6555)


<a id="method-capi_fc09662a54efe2c2"></a>
## `sg_d3d11_query_shader_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

**Тип результата LMX:** `sg_d3d11_shader_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_shader_info sg_d3d11_query_shader_info ( sg_shader shd )
```

D3D11: получить внутренние object ресурсов shader.

**Нативный результат:** `sg_d3d11_shader_info`.

**Форма вызова [`sg_d3d11_query_shader_info`](../image.lm2#L61298):**

```lm2
image\gpu\sokol\sg_d3d11_query_shader_info(input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30608)

Источник: [sokol_gfx.h:6556](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6556) · [sokol_gfx.h:6557](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_d3d11_query_shader_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6557)


<a id="method-capi_917a2c5203f338a0"></a>
## `sg_d3d11_query_view_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_d3d11_view_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_view_info sg_d3d11_query_view_info ( sg_view view )
```

D3D11: получить object ресурсов внутреннего представления.

**Нативный результат:** `sg_d3d11_view_info`.

**Форма вызова [`sg_d3d11_query_view_info`](../image.lm2#L61478):**

```lm2
image\gpu\sokol\sg_d3d11_query_view_info(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30643)

Источник: [sokol_gfx.h:6560](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6560) · [sokol_gfx.h:6561](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6561)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_d3d11_query_view_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6561)


<a id="method-capi_6b449d0d4ab9a9de"></a>
## `sg_dealloc_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_buffer ( sg_buffer buf )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_dealloc_buffer`](../image.lm2#L60503):**

```lm2
image\gpu\sokol\sg_dealloc_buffer(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:28957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28957)

Источник: [sokol_gfx.h:6397](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6397)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_dealloc_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6397)


<a id="method-capi_e64146c6302a9b9b"></a>
## `sg_dealloc_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_image ( sg_image img )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_dealloc_image`](../image.lm2#L60870):**

```lm2
image\gpu\sokol\sg_dealloc_image(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:28970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28970)

Источник: [sokol_gfx.h:6398](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6398)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_dealloc_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6398)


<a id="method-capi_a1a2599832a1157c"></a>
## `sg_dealloc_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_pipeline ( sg_pipeline pip )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_dealloc_pipeline`](../image.lm2#L61081):**

```lm2
image\gpu\sokol\sg_dealloc_pipeline(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29009)

Источник: [sokol_gfx.h:6401](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6401)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_dealloc_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6401)


<a id="method-capi_3c36098b6bbc2f48"></a>
## `sg_dealloc_sampler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_sampler ( sg_sampler smp )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_dealloc_sampler`](../image.lm2#L61242):**

```lm2
image\gpu\sokol\sg_dealloc_sampler(input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:28983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28983)

Источник: [sokol_gfx.h:6399](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6399)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_dealloc_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6399)


<a id="method-capi_cb5d62c61610ace1"></a>
## `sg_dealloc_shader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_shader ( sg_shader shd )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_dealloc_shader`](../image.lm2#L61363):**

```lm2
image\gpu\sokol\sg_dealloc_shader(input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:28996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28996)

Источник: [sokol_gfx.h:6400](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6400)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_dealloc_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6400)


<a id="method-capi_549f65daf73ae24c"></a>
## `sg_dealloc_view`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

```c
SOKOL_GFX_API_DECL void sg_dealloc_view ( sg_view view )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_dealloc_view`](../image.lm2#L61551):**

```lm2
image\gpu\sokol\sg_dealloc_view(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29022)

Источник: [sokol_gfx.h:6402](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6402)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_dealloc_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6402)


<a id="method-capi_9bd7737b5156b35f"></a>
## `sg_destroy_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_buffer ( sg_buffer buf )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_destroy_buffer`](../image.lm2#L60508):**

```lm2
image\gpu\sokol\sg_destroy_buffer(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29425)

Источник: [sokol_gfx.h:6303](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6303)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_destroy_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6303)


<a id="method-capi_798d598ceb158854"></a>
## `sg_destroy_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_image ( sg_image img )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_destroy_image`](../image.lm2#L60875):**

```lm2
image\gpu\sokol\sg_destroy_image(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29441)

Источник: [sokol_gfx.h:6304](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6304)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_destroy_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6304)


<a id="method-capi_626ef9fba6e99613"></a>
## `sg_destroy_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_pipeline ( sg_pipeline pip )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_destroy_pipeline`](../image.lm2#L61086):**

```lm2
image\gpu\sokol\sg_destroy_pipeline(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29489)

Источник: [sokol_gfx.h:6307](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6307)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_destroy_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6307)


<a id="method-capi_e462f309b0f61cec"></a>
## `sg_destroy_sampler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_sampler ( sg_sampler smp )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_destroy_sampler`](../image.lm2#L61247):**

```lm2
image\gpu\sokol\sg_destroy_sampler(input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29457)

Источник: [sokol_gfx.h:6305](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6305)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_destroy_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6305)


<a id="method-capi_8dde7e5d47f86f55"></a>
## `sg_destroy_shader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_shader ( sg_shader shd )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_destroy_shader`](../image.lm2#L61368):**

```lm2
image\gpu\sokol\sg_destroy_shader(input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29473)

Источник: [sokol_gfx.h:6306](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6306)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_destroy_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6306)


<a id="method-capi_fef051df395644fd"></a>
## `sg_destroy_view`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

```c
SOKOL_GFX_API_DECL void sg_destroy_view ( sg_view view )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_destroy_view`](../image.lm2#L61556):**

```lm2
image\gpu\sokol\sg_destroy_view(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29505)

Источник: [sokol_gfx.h:6308](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6308)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_destroy_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6308)


<a id="method-capi_4ae8db1f0b6a6dd8"></a>
## `sg_disable_stats`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_disable_stats ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_disable_stats`](../image.lm2#L59442):**

```lm2
image\gpu\sokol\sg_disable_stats()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30134)

Источник: [sokol_gfx.h:6424](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6424)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_disable_stats](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6424)


<a id="method-capi_56f13cf1957ec1e6"></a>
## `sg_dispatch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_groups_x` | `int` | Количество вычислительных рабочих групп вдоль оси x. † |
| `num_groups_y` | `int` | Количество вычислительных рабочих групп вдоль оси y. † |
| `num_groups_z` | `int` | Количество вычислительных рабочих групп вдоль оси z. † |

```c
SOKOL_GFX_API_DECL void sg_dispatch ( int num_groups_x , int num_groups_y , int num_groups_z )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_dispatch`](../image.lm2#L57748):**

```lm2
image\gpu\sokol\sg_dispatch(input_num_groups_x input_num_groups_y input_num_groups_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29798)

Источник: [sokol_gfx.h:6322](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6322) · [sokol_gfx.h:6322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6322)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_dispatch](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6322)


<a id="method-capi_a79e48141c6eb60e"></a>
## `sg_dispatch_indirect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |
| `offset` | `int` | Смещение параметров команды в байтах внутри буфера косвенных команд. † |

```c
SOKOL_GFX_API_DECL void sg_dispatch_indirect ( sg_buffer buf , int offset )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_dispatch_indirect`](../image.lm2#L58514):**

```lm2
image\gpu\sokol\sg_dispatch_indirect(input_buf input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29817)

Источник: [sokol_gfx.h:6323](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6323) · [sokol_gfx.h:6323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6323)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_dispatch_indirect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6323)


<a id="method-capi_04b22cb3e6c17b60"></a>
## `sg_draw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base_element` | `int` | Индекс первой вершины или элемента индексного буфера для рисования. † |
| `num_elements` | `int` | Число вершин или элементов индексного буфера для рисования. † |
| `num_instances` | `int` | Число рисуемых экземпляров. † |

```c
SOKOL_GFX_API_DECL void sg_draw ( int base_element , int num_elements , int num_instances )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_draw`](../image.lm2#L57671):**

```lm2
image\gpu\sokol\sg_draw(input_base_element input_num_elements input_num_instances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29742)

Источник: [sokol_gfx.h:6319](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6319)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_draw](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6319)


<a id="method-capi_51f83e33ee2361ae"></a>
## `sg_draw_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base_element` | `int` | Индекс первой вершины или элемента индексного буфера для рисования. † |
| `num_elements` | `int` | Число вершин или элементов индексного буфера для рисования. † |
| `num_instances` | `int` | Число рисуемых экземпляров. † |
| `base_vertex` | `int` | Смещение базовой вершины индексированного рисования. † |
| `base_instance` | `int` | Начальный индекс экземпляра при рисовании. † |

```c
SOKOL_GFX_API_DECL void sg_draw_ex ( int base_element , int num_elements , int num_instances , int base_vertex , int base_instance )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_draw_ex`](../image.lm2#L57659):**

```lm2
image\gpu\sokol\sg_draw_ex(input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29757)

Источник: [sokol_gfx.h:6320](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6320) · [sokol_gfx.h:6320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6320)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_draw_ex](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6320)


<a id="method-capi_9224b9376933d079"></a>
## `sg_draw_indirect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |
| `offset` | `int` | Смещение параметров команды в байтах внутри буфера косвенных команд. † |

```c
SOKOL_GFX_API_DECL void sg_draw_indirect ( sg_buffer buf , int offset )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_draw_indirect`](../image.lm2#L58520):**

```lm2
image\gpu\sokol\sg_draw_indirect(input_buf input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29772)

Источник: [sokol_gfx.h:6321](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6321) · [sokol_gfx.h:6321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6321)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_draw_indirect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6321)


<a id="method-capi_0f85543de587714e"></a>
## `sg_enable_stats`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_enable_stats ( void )
```

фрейм и общая статистика

**Нативный результат:** `void`.

**Форма вызова [`sg_enable_stats`](../image.lm2#L59448):**

```lm2
image\gpu\sokol\sg_enable_stats()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30129)

Источник: [sokol_gfx.h:6422](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6422) · [sokol_gfx.h:6423](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6423)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_enable_stats](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6423)


<a id="method-capi_5820b1e798b883c5"></a>
## `sg_end_pass`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_end_pass ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_end_pass`](../image.lm2#L59453):**

```lm2
image\gpu\sokol\sg_end_pass()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:29843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29843)

Источник: [sokol_gfx.h:6324](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6324)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_end_pass](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6324)


<a id="method-capi_d956ef303da6b892"></a>
## `sg_fail_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

```c
SOKOL_GFX_API_DECL void sg_fail_buffer ( sg_buffer buf )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_fail_buffer`](../image.lm2#L60513):**

```lm2
image\gpu\sokol\sg_fail_buffer(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29215)

Источник: [sokol_gfx.h:6415](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6415)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_fail_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6415)


<a id="method-capi_1b26ca9499806324"></a>
## `sg_fail_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

```c
SOKOL_GFX_API_DECL void sg_fail_image ( sg_image img )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_fail_image`](../image.lm2#L60880):**

```lm2
image\gpu\sokol\sg_fail_image(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29228)

Источник: [sokol_gfx.h:6416](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6416)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_fail_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6416)


<a id="method-capi_2d100f4f909997ac"></a>
## `sg_fail_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

```c
SOKOL_GFX_API_DECL void sg_fail_pipeline ( sg_pipeline pip )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_fail_pipeline`](../image.lm2#L61091):**

```lm2
image\gpu\sokol\sg_fail_pipeline(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29267)

Источник: [sokol_gfx.h:6419](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6419)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_fail_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6419)


<a id="method-capi_c8deac8957defbb8"></a>
## `sg_fail_sampler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

```c
SOKOL_GFX_API_DECL void sg_fail_sampler ( sg_sampler smp )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_fail_sampler`](../image.lm2#L61252):**

```lm2
image\gpu\sokol\sg_fail_sampler(input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29241)

Источник: [sokol_gfx.h:6417](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6417)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_fail_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6417)


<a id="method-capi_28c9d4493e8c0fb7"></a>
## `sg_fail_shader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

```c
SOKOL_GFX_API_DECL void sg_fail_shader ( sg_shader shd )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_fail_shader`](../image.lm2#L61373):**

```lm2
image\gpu\sokol\sg_fail_shader(input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29254)

Источник: [sokol_gfx.h:6418](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6418)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_fail_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6418)


<a id="method-capi_c95080c32278c875"></a>
## `sg_fail_view`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

```c
SOKOL_GFX_API_DECL void sg_fail_view ( sg_view view )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_fail_view`](../image.lm2#L61561):**

```lm2
image\gpu\sokol\sg_fail_view(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29280)

Источник: [sokol_gfx.h:6420](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6420)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_fail_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6420)


<a id="method-capi_40c4068eba976987"></a>
## `sg_gl_query_buffer_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_gl_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_gl_buffer_info sg_gl_query_buffer_info ( sg_buffer buf )
```

GL: получить object ресурсов внутреннего buffer.

**Нативный результат:** `sg_gl_buffer_info`.

**Форма вызова [`sg_gl_query_buffer_info`](../image.lm2#L60455):**

```lm2
image\gpu\sokol\sg_gl_query_buffer_info(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30937)

Источник: [sokol_gfx.h:6605](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6605) · [sokol_gfx.h:6606](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6606)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_gl_query_buffer_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6606)


<a id="method-capi_7638835bd159df24"></a>
## `sg_gl_query_image_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_gl_image_info`.

```c
SOKOL_GFX_API_DECL sg_gl_image_info sg_gl_query_image_info ( sg_image img )
```

GL: получить внутренние object ресурсов изображения.

**Нативный результат:** `sg_gl_image_info`.

**Форма вызова [`sg_gl_query_image_info`](../image.lm2#L60788):**

```lm2
image\gpu\sokol\sg_gl_query_image_info(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30954)

Источник: [sokol_gfx.h:6607](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6607) · [sokol_gfx.h:6608](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6608)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_gl_query_image_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6608)


<a id="method-capi_7f8b0113b465c04b"></a>
## `sg_gl_query_sampler_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

**Тип результата LMX:** `sg_gl_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_gl_sampler_info sg_gl_query_sampler_info ( sg_sampler smp )
```

GL: получить внутренние object ресурсов сэмплера.

**Нативный результат:** `sg_gl_sampler_info`.

**Форма вызова [`sg_gl_query_sampler_info`](../image.lm2#L61187):**

```lm2
image\gpu\sokol\sg_gl_query_sampler_info(input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30972)

Источник: [sokol_gfx.h:6609](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6609) · [sokol_gfx.h:6610](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6610)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_gl_query_sampler_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6610)


<a id="method-capi_3788fdb4396a0267"></a>
## `sg_gl_query_shader_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

**Тип результата LMX:** `sg_gl_shader_info`.

```c
SOKOL_GFX_API_DECL sg_gl_shader_info sg_gl_query_shader_info ( sg_shader shd )
```

GL: получить внутренние object ресурсов shader.

**Нативный результат:** `sg_gl_shader_info`.

**Форма вызова [`sg_gl_query_shader_info`](../image.lm2#L61308):**

```lm2
image\gpu\sokol\sg_gl_query_shader_info(input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30986)

Источник: [sokol_gfx.h:6611](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6611) · [sokol_gfx.h:6612](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6612)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_gl_query_shader_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6612)


<a id="method-capi_e8b895ded74f4817"></a>
## `sg_gl_query_view_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_gl_view_info`.

```c
SOKOL_GFX_API_DECL sg_gl_view_info sg_gl_query_view_info ( sg_view view )
```

GL: получить object ресурсов внутреннего представления.

**Нативный результат:** `sg_gl_view_info`.

**Форма вызова [`sg_gl_query_view_info`](../image.lm2#L61488):**

```lm2
image\gpu\sokol\sg_gl_query_view_info(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:31000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-31000)

Источник: [sokol_gfx.h:6613](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6613) · [sokol_gfx.h:6614](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6614)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_gl_query_view_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6614)


<a id="method-capi_7d6d9d0b4b33f8b5"></a>
## `sg_init_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |
| `desc` | `@const_sg_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_buffer ( sg_buffer buf , const sg_buffer_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_buffer`](../image.lm2#L58531):**

```lm2
image\gpu\sokol\sg_init_buffer(input_buf input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29035)

Источник: [sokol_gfx.h:6403](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6403)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_init_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6403)


<a id="method-capi_bf8bf5c38ced686b"></a>
## `sg_init_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |
| `desc` | `@const_sg_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_image ( sg_image img , const sg_image_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_image`](../image.lm2#L58542):**

```lm2
image\gpu\sokol\sg_init_image(input_img input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29051)

Источник: [sokol_gfx.h:6404](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6404)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_init_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6404)


<a id="method-capi_c0710656402da259"></a>
## `sg_init_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |
| `desc` | `@const_sg_pipeline_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_pipeline ( sg_pipeline pip , const sg_pipeline_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_pipeline`](../image.lm2#L58553):**

```lm2
image\gpu\sokol\sg_init_pipeline(input_pip input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29099)

Источник: [sokol_gfx.h:6407](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6407)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_init_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6407)


<a id="method-capi_acf346912ad5c88d"></a>
## `sg_init_sampler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smg` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |
| `desc` | `@const_sg_sampler_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_sampler ( sg_sampler smg , const sg_sampler_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_sampler`](../image.lm2#L58594):**

```lm2
image\gpu\sokol\sg_init_sampler(input_smg input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29067)

Источник: [sokol_gfx.h:6405](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6405)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_init_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6405)


<a id="method-capi_37749d756578ae63"></a>
## `sg_init_shader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |
| `desc` | `@const_sg_shader_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_shader ( sg_shader shd , const sg_shader_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_shader`](../image.lm2#L58605):**

```lm2
image\gpu\sokol\sg_init_shader(input_shd input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29083)

Источник: [sokol_gfx.h:6406](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6406)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_init_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6406)


<a id="method-capi_500ff17eb1bddbbf"></a>
## `sg_init_view`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |
| `desc` | `@const_sg_view_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_view ( sg_view view , const sg_view_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_view`](../image.lm2#L58616):**

```lm2
image\gpu\sokol\sg_init_view(input_view input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29115)

Источник: [sokol_gfx.h:6408](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6408)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_init_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6408)


<a id="method-capi_fc707a7d40365aa3"></a>
## `sg_install_trace_hooks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `trace_hooks` | `@const_sg_trace_hooks` | Функции наблюдения за операциями графического API для трассировки. † |

**Тип результата LMX:** `sg_trace_hooks`.

```c
SOKOL_GFX_API_DECL sg_trace_hooks sg_install_trace_hooks ( const sg_trace_hooks * trace_hooks )
```

**Нативный результат:** `sg_trace_hooks`.

**Форма вызова [`sg_install_trace_hooks`](../image.lm2#L59891):**

```lm2
image\gpu\sokol\sg_install_trace_hooks(input_trace_hooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:28901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28901)

Источник: [sokol_gfx.h:6290](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6290) · [sokol_gfx.h:6290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6290)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_install_trace_hooks](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6290)


<a id="method-capi_5ba9f62d7d2ec7ef"></a>
## `sg_isvalid`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_isvalid ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sg_isvalid`](../image.lm2#L59054):**

```lm2
image\gpu\sokol\sg_isvalid()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28818)

Источник: [sokol_gfx.h:6288](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6288)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_isvalid](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6288)


<a id="method-capi_0c6947c205901ea5"></a>
## `sg_make_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_buffer`.

```c
SOKOL_GFX_API_DECL sg_buffer sg_make_buffer ( const sg_buffer_desc * desc )
```

создание и уничтожение ресурсов

**Нативный результат:** `sg_buffer`.

**Форма вызова [`sg_make_buffer`](../image.lm2#L59738):**

```lm2
image\gpu\sokol\sg_make_buffer(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29335)

Источник: [sokol_gfx.h:6296](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6296) · [sokol_gfx.h:6297](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6297)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_make_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6297)


<a id="method-capi_63b3246c7935454a"></a>
## `sg_make_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

**Тип результата LMX:** `sg_color`.

```c
inline sg_color sg_make_color ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Нативный результат:** `sg_color`.

**Форма вызова [`sg_make_color`](../image.lm2#L61914):**

```lm2
image\gpu\sokol\sg_make_color(input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_color.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1043)

Источник: [sokol_color.h:1043](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L1043)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_847faeaf4c70010c"></a>
## `sg_make_color_1i`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rgba` | `uint32_t` | Компонента цвета или упакованное значение цвета для рисования. † |

**Тип результата LMX:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_make_color_1i ( uint32_t rgba )
```

**Нативный результат:** `sg_color`.

**Форма вызова [`sg_make_color_1i`](../image.lm2#L61798):**

```lm2
image\gpu\sokol\sg_make_color_1i(input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_color.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1105)

Источник: [sokol_color.h:156](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L156)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_17b988bbf92b4c34"></a>
## `sg_make_color_4b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

**Тип результата LMX:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_make_color_4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Нативный результат:** `sg_color`.

**Форма вызова [`sg_make_color_4b`](../image.lm2#L61922):**

```lm2
image\gpu\sokol\sg_make_color_4b(input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_color.h:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1096)

Источник: [sokol_color.h:155](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L155)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_cce7d56c35ad349b"></a>
## `sg_make_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_image`.

```c
SOKOL_GFX_API_DECL sg_image sg_make_image ( const sg_image_desc * desc )
```

**Нативный результат:** `sg_image`.

**Форма вызова [`sg_make_image`](../image.lm2#L59795):**

```lm2
image\gpu\sokol\sg_make_image(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29350)

Источник: [sokol_gfx.h:6298](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6298)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_make_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6298)


<a id="method-capi_b63352b3c89bbde6"></a>
## `sg_make_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_pipeline_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_pipeline`.

```c
SOKOL_GFX_API_DECL sg_pipeline sg_make_pipeline ( const sg_pipeline_desc * desc )
```

**Нативный результат:** `sg_pipeline`.

**Форма вызова [`sg_make_pipeline`](../image.lm2#L59824):**

```lm2
image\gpu\sokol\sg_make_pipeline(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29395)

Источник: [sokol_gfx.h:6301](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6301)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_make_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6301)


<a id="method-capi_cbc97fa46b0773bf"></a>
## `sg_make_sampler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_sampler_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_sampler`.

```c
SOKOL_GFX_API_DECL sg_sampler sg_make_sampler ( const sg_sampler_desc * desc )
```

**Нативный результат:** `sg_sampler`.

**Форма вызова [`sg_make_sampler`](../image.lm2#L59853):**

```lm2
image\gpu\sokol\sg_make_sampler(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29365)

Источник: [sokol_gfx.h:6299](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6299)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_make_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6299)


<a id="method-capi_85ba67e1db2b469a"></a>
## `sg_make_shader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_shader_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_shader`.

```c
SOKOL_GFX_API_DECL sg_shader sg_make_shader ( const sg_shader_desc * desc )
```

**Нативный результат:** `sg_shader`.

**Форма вызова [`sg_make_shader`](../image.lm2#L59872):**

```lm2
image\gpu\sokol\sg_make_shader(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29380)

Источник: [sokol_gfx.h:6300](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6300)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_make_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6300)


<a id="method-capi_c9ca93e6bdaa04fd"></a>
## `sg_make_view`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_view_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_view`.

```c
SOKOL_GFX_API_DECL sg_view sg_make_view ( const sg_view_desc * desc )
```

**Нативный результат:** `sg_view`.

**Форма вызова [`sg_make_view`](../image.lm2#L59901):**

```lm2
image\gpu\sokol\sg_make_view(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29410)

Источник: [sokol_gfx.h:6302](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6302)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_make_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6302)


<a id="method-capi_d13017f1192edad6"></a>
## `sg_mtl_command_queue`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_command_queue ( void )
```

Металл: вернуть __bridge, преобразованный MTLCommandQueue

**Нативный результат:** `const void *`.

**Форма вызова [`sg_mtl_command_queue`](../image.lm2#L58840):**

```lm2
image\gpu\sokol\sg_mtl_command_queue()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30696)

Источник: [sokol_gfx.h:6569](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6569) · [sokol_gfx.h:6570](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6570)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_mtl_command_queue](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6570)


<a id="method-capi_53d1e166447e156b"></a>
## `sg_mtl_compute_command_encoder`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_compute_command_encoder ( void )
```

Metal: возвращает MTLComputeCommandEncoder, преобразованный в __bridge, при выполнении внутри прохода вычислений (в противном случае — ноль).

**Нативный результат:** `const void *`.

**Форма вызова [`sg_mtl_compute_command_encoder`](../image.lm2#L58846):**

```lm2
image\gpu\sokol\sg_mtl_compute_command_encoder()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30684)

Источник: [sokol_gfx.h:6567](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6567) · [sokol_gfx.h:6568](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6568)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_mtl_compute_command_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6568)


<a id="method-capi_e6ce67faa7eef5dc"></a>
## `sg_mtl_device`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_device ( void )
```

Металл: возврат __bridge, отлитый MTLDevice

**Нативный результат:** `const void *`.

**Форма вызова [`sg_mtl_device`](../image.lm2#L58852):**

```lm2
image\gpu\sokol\sg_mtl_device()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30660)

Источник: [sokol_gfx.h:6563](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6563) · [sokol_gfx.h:6564](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6564)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_mtl_device](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6564)


<a id="method-capi_922b23adc829ee28"></a>
## `sg_mtl_query_buffer_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_mtl_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_buffer_info sg_mtl_query_buffer_info ( sg_buffer buf )
```

Metal: получить внутренние object ресурсов buffer, созданные с помощью __bridge.

**Нативный результат:** `sg_mtl_buffer_info`.

**Форма вызова [`sg_mtl_query_buffer_info`](../image.lm2#L60465):**

```lm2
image\gpu\sokol\sg_mtl_query_buffer_info(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30708)

Источник: [sokol_gfx.h:6571](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6571) · [sokol_gfx.h:6572](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6572)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_mtl_query_buffer_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6572)


<a id="method-capi_62c87473198c2377"></a>
## `sg_mtl_query_image_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_mtl_image_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_image_info sg_mtl_query_image_info ( sg_image img )
```

Металл: получить внутренние object ресурсов изображения, преобразованные в __bridge.

**Нативный результат:** `sg_mtl_image_info`.

**Форма вызова [`sg_mtl_query_image_info`](../image.lm2#L60834):**

```lm2
image\gpu\sokol\sg_mtl_query_image_info(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30727)

Источник: [sokol_gfx.h:6573](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6573) · [sokol_gfx.h:6574](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6574)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_mtl_query_image_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6574)


<a id="method-capi_e28a815c982cbce9"></a>
## `sg_mtl_query_pipeline_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

**Тип результата LMX:** `sg_mtl_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_pipeline_info sg_mtl_query_pipeline_info ( sg_pipeline pip )
```

Металл: получите внутренние object ресурсов трубопровода, отлитые из __bridge.

**Нативный результат:** `sg_mtl_pipeline_info`.

**Форма вызова [`sg_mtl_query_pipeline_info`](../image.lm2#L61031):**

```lm2
image\gpu\sokol\sg_mtl_query_pipeline_info(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30791)

Источник: [sokol_gfx.h:6579](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6579) · [sokol_gfx.h:6580](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6580)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_mtl_query_pipeline_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6580)


<a id="method-capi_162617a4eb23ea01"></a>
## `sg_mtl_query_sampler_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

**Тип результата LMX:** `sg_mtl_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_sampler_info sg_mtl_query_sampler_info ( sg_sampler smp )
```

Металл: получите внутренние object ресурсов сэмплера, созданные с помощью __bridge.

**Нативный результат:** `sg_mtl_sampler_info`.

**Форма вызова [`sg_mtl_query_sampler_info`](../image.lm2#L61197):**

```lm2
image\gpu\sokol\sg_mtl_query_sampler_info(input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30746)

Источник: [sokol_gfx.h:6575](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6575) · [sokol_gfx.h:6576](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6576)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_mtl_query_sampler_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6576)


<a id="method-capi_e6cf78e8b5912925"></a>
## `sg_mtl_query_shader_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

**Тип результата LMX:** `sg_mtl_shader_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_shader_info sg_mtl_query_shader_info ( sg_shader shd )
```

Металл: получите внутренние object ресурсов shader, созданные с помощью __bridge.

**Нативный результат:** `sg_mtl_shader_info`.

**Форма вызова [`sg_mtl_query_shader_info`](../image.lm2#L61318):**

```lm2
image\gpu\sokol\sg_mtl_query_shader_info(input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30762)

Источник: [sokol_gfx.h:6577](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6577) · [sokol_gfx.h:6578](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6578)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_mtl_query_shader_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6578)


<a id="method-capi_25f96e04dc0d3def"></a>
## `sg_mtl_render_command_encoder`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_render_command_encoder ( void )
```

Metal: возвращает преобразованный __bridge MTLRenderCommandEncoder при внутреннем проходе рендеринга (в противном случае — ноль)

**Нативный результат:** `const void *`.

**Форма вызова [`sg_mtl_render_command_encoder`](../image.lm2#L58858):**

```lm2
image\gpu\sokol\sg_mtl_render_command_encoder()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30672)

Источник: [sokol_gfx.h:6565](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6565) · [sokol_gfx.h:6566](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6566)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_mtl_render_command_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6566)


<a id="method-capi_37265cdaeacc12d3"></a>
## `sg_pop_debug_group`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_pop_debug_group ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_pop_debug_group`](../image.lm2#L59458):**

```lm2
image\gpu\sokol\sg_pop_debug_group()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30113)

Источник: [sokol_gfx.h:6292](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6292)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_pop_debug_group](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6292)


<a id="method-capi_553395a61496c229"></a>
## `sg_push_debug_group`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | Подпись отладочной группы графики. † |

```c
SOKOL_GFX_API_DECL void sg_push_debug_group ( const char * name )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_push_debug_group`](../image.lm2#L56672):**

```lm2
image\gpu\sokol\sg_push_debug_group(input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30106)

Источник: [sokol_gfx.h:6291](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6291) · [sokol_gfx.h:6291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6291)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_push_debug_group](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6291)


<a id="method-capi_96ebffc685c00a9b"></a>
## `sg_query_backend`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_backend`.

```c
SOKOL_GFX_API_DECL sg_backend sg_query_backend ( void )
```

**Нативный результат:** `sg_backend`.

**Форма вызова [`sg_query_backend`](../image.lm2#L59199):**

```lm2
image\gpu\sokol\sg_query_backend()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28827)

Источник: [sokol_gfx.h:6340](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6340)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_backend](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6340)


<a id="method-capi_6e6b2b4dbcd182d7"></a>
## `sg_query_buffer_defaults`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_buffer_desc`.

```c
SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_defaults ( const sg_buffer_desc * desc )
```

получить структуру описания создания ресурса с заменой их значений по умолчанию

**Нативный результат:** `sg_buffer_desc`.

**Форма вызова [`sg_query_buffer_defaults`](../image.lm2#L59748):**

```lm2
image\gpu\sokol\sg_query_buffer_defaults(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30518)

Источник: [sokol_gfx.h:6368](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6368) · [sokol_gfx.h:6369](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6369)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_buffer_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6369)


<a id="method-capi_fa304bbf38b053dd"></a>
## `sg_query_buffer_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_buffer_desc`.

```c
SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_desc ( sg_buffer buf )
```

получить структуры desc, соответствующие конкретному ресурсу (обратите внимание, что не все атрибуты создания могут быть предоставлены)

**Нативный результат:** `sg_buffer_desc`.

**Форма вызова [`sg_query_buffer_desc`](../image.lm2#L60416):**

```lm2
image\gpu\sokol\sg_query_buffer_desc(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30229)

Источник: [sokol_gfx.h:6361](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6361) · [sokol_gfx.h:6362](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6362)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_buffer_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6362)


<a id="method-capi_61da51dc43fb38d9"></a>
## `sg_query_buffer_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_buffer_info sg_query_buffer_info ( sg_buffer buf )
```

получить информацию времени выполнения о ресурсе

**Нативный результат:** `sg_buffer_info`.

**Форма вызова [`sg_query_buffer_info`](../image.lm2#L60426):**

```lm2
image\gpu\sokol\sg_query_buffer_info(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30143)

Источник: [sokol_gfx.h:6354](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6354) · [sokol_gfx.h:6355](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6355)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_buffer_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6355)


<a id="method-capi_5c8f02a8b41b6479"></a>
## `sg_query_buffer_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `size_t`.

```c
SOKOL_GFX_API_DECL size_t sg_query_buffer_size ( sg_buffer buf )
```

различные function запроса

**Нативный результат:** `size_t`.

**Форма вызова [`sg_query_buffer_size`](../image.lm2#L60495):**

```lm2
image\gpu\sokol\sg_query_buffer_size(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30240)

Источник: [sokol_gfx.h:6375](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6375) · [sokol_gfx.h:6376](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6376)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_buffer_size](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6376)


<a id="method-capi_4a9c4aa72e703ed4"></a>
## `sg_query_buffer_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_buffer_state ( sg_buffer buf )
```

получить текущее состояние ресурса (INITIAL, ALLOC, VALID, FAILED, INVALID)

**Нативный результат:** `sg_resource_state`.

**Форма вызова [`sg_query_buffer_state`](../image.lm2#L60475):**

```lm2
image\gpu\sokol\sg_query_buffer_state(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29293)

Источник: [sokol_gfx.h:6347](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6347) · [sokol_gfx.h:6348](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6348)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_buffer_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6348)


<a id="method-capi_3fd68c8d618a2f18"></a>
## `sg_query_buffer_usage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_buffer_usage`.

```c
SOKOL_GFX_API_DECL sg_buffer_usage sg_query_buffer_usage ( sg_buffer buf )
```

**Нативный результат:** `sg_buffer_usage`.

**Форма вызова [`sg_query_buffer_usage`](../image.lm2#L60435):**

```lm2
image\gpu\sokol\sg_query_buffer_usage(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30249)

Источник: [sokol_gfx.h:6377](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6377)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_buffer_usage](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6377)


<a id="method-capi_9613dda770f3bdd6"></a>
## `sg_query_desc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_desc`.

```c
SOKOL_GFX_API_DECL sg_desc sg_query_desc ( void )
```

получение информации

**Нативный результат:** `sg_desc`.

**Форма вызова [`sg_query_desc`](../image.lm2#L59217):**

```lm2
image\gpu\sokol\sg_query_desc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28822)

Источник: [sokol_gfx.h:6338](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6338) · [sokol_gfx.h:6339](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6339)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6339)


<a id="method-capi_913e3fbfef94c03a"></a>
## `sg_query_features`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_features`.

```c
SOKOL_GFX_API_DECL sg_features sg_query_features ( void )
```

**Нативный результат:** `sg_features`.

**Форма вызова [`sg_query_features`](../image.lm2#L59233):**

```lm2
image\gpu\sokol\sg_query_features()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28832)

Источник: [sokol_gfx.h:6341](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6341)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_features](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6341)


<a id="method-capi_b951bb50119e04fe"></a>
## `sg_query_image_defaults`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_image_desc`.

```c
SOKOL_GFX_API_DECL sg_image_desc sg_query_image_defaults ( const sg_image_desc * desc )
```

**Нативный результат:** `sg_image_desc`.

**Форма вызова [`sg_query_image_defaults`](../image.lm2#L59804):**

```lm2
image\gpu\sokol\sg_query_image_defaults(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30523)

Источник: [sokol_gfx.h:6370](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6370)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6370)


<a id="method-capi_e4947bc504af194f"></a>
## `sg_query_image_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_image_desc`.

```c
SOKOL_GFX_API_DECL sg_image_desc sg_query_image_desc ( sg_image img )
```

**Нативный результат:** `sg_image_desc`.

**Форма вызова [`sg_query_image_desc`](../image.lm2#L60797):**

```lm2
image\gpu\sokol\sg_query_image_desc(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30259)

Источник: [sokol_gfx.h:6363](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6363)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6363)


<a id="method-capi_564f665e6e2ecc4a"></a>
## `sg_query_image_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_image_height ( sg_image img )
```

**Нативный результат:** `int`.

**Форма вызова [`sg_query_image_height`](../image.lm2#L60748):**

```lm2
image\gpu\sokol\sg_query_image_height(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30294)

Источник: [sokol_gfx.h:6380](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6380)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_height](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6380)


<a id="method-capi_21c6f9d19c389527"></a>
## `sg_query_image_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_image_info`.

```c
SOKOL_GFX_API_DECL sg_image_info sg_query_image_info ( sg_image img )
```

**Нативный результат:** `sg_image_info`.

**Форма вызова [`sg_query_image_info`](../image.lm2#L60806):**

```lm2
image\gpu\sokol\sg_query_image_info(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30162)

Источник: [sokol_gfx.h:6356](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6356)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6356)


<a id="method-capi_d1cebd2b262780ed"></a>
## `sg_query_image_num_mipmaps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_image_num_mipmaps ( sg_image img )
```

**Нативный результат:** `int`.

**Форма вызова [`sg_query_image_num_mipmaps`](../image.lm2#L60753):**

```lm2
image\gpu\sokol\sg_query_image_num_mipmaps(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30312)

Источник: [sokol_gfx.h:6382](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6382)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_num_mipmaps](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6382)


<a id="method-capi_933752c1400a4b03"></a>
## `sg_query_image_num_slices`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_image_num_slices ( sg_image img )
```

**Нативный результат:** `int`.

**Форма вызова [`sg_query_image_num_slices`](../image.lm2#L60758):**

```lm2
image\gpu\sokol\sg_query_image_num_slices(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30303)

Источник: [sokol_gfx.h:6381](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6381)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_num_slices](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6381)


<a id="method-capi_76696e2c84d4b194"></a>
## `sg_query_image_pixelformat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_pixel_format`.

```c
SOKOL_GFX_API_DECL sg_pixel_format sg_query_image_pixelformat ( sg_image img )
```

**Нативный результат:** `sg_pixel_format`.

**Форма вызова [`sg_query_image_pixelformat`](../image.lm2#L60843):**

```lm2
image\gpu\sokol\sg_query_image_pixelformat(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30321)

Источник: [sokol_gfx.h:6383](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6383)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_pixelformat](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6383)


<a id="method-capi_786b8c8ae07c9c6c"></a>
## `sg_query_image_sample_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_image_sample_count ( sg_image img )
```

**Нативный результат:** `int`.

**Форма вызова [`sg_query_image_sample_count`](../image.lm2#L60763):**

```lm2
image\gpu\sokol\sg_query_image_sample_count(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30340)

Источник: [sokol_gfx.h:6385](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6385)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_sample_count](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6385)


<a id="method-capi_065896f5dcd47084"></a>
## `sg_query_image_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_image_state ( sg_image img )
```

**Нативный результат:** `sg_resource_state`.

**Форма вызова [`sg_query_image_state`](../image.lm2#L60852):**

```lm2
image\gpu\sokol\sg_query_image_state(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29300)

Источник: [sokol_gfx.h:6349](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6349)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6349)


<a id="method-capi_9d6bc21efdc59f13"></a>
## `sg_query_image_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_image_type`.

```c
SOKOL_GFX_API_DECL sg_image_type sg_query_image_type ( sg_image img )
```

**Нативный результат:** `sg_image_type`.

**Форма вызова [`sg_query_image_type`](../image.lm2#L60815):**

```lm2
image\gpu\sokol\sg_query_image_type(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30276)

Источник: [sokol_gfx.h:6378](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6378)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_type](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6378)


<a id="method-capi_c0bed83970093b06"></a>
## `sg_query_image_usage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_image_usage`.

```c
SOKOL_GFX_API_DECL sg_image_usage sg_query_image_usage ( sg_image img )
```

**Нативный результат:** `sg_image_usage`.

**Форма вызова [`sg_query_image_usage`](../image.lm2#L60824):**

```lm2
image\gpu\sokol\sg_query_image_usage(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30330)

Источник: [sokol_gfx.h:6384](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6384)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_usage](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6384)


<a id="method-capi_31409ce0de6bd272"></a>
## `sg_query_image_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_image_width ( sg_image img )
```

**Нативный результат:** `int`.

**Форма вызова [`sg_query_image_width`](../image.lm2#L60768):**

```lm2
image\gpu\sokol\sg_query_image_width(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30285)

Источник: [sokol_gfx.h:6379](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6379)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_image_width](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6379)


<a id="method-capi_9bc61ae1ed089dff"></a>
## `sg_query_limits`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_limits`.

```c
SOKOL_GFX_API_DECL sg_limits sg_query_limits ( void )
```

**Нативный результат:** `sg_limits`.

**Форма вызова [`sg_query_limits`](../image.lm2#L59249):**

```lm2
image\gpu\sokol\sg_query_limits()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28837)

Источник: [sokol_gfx.h:6342](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6342)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_limits](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6342)


<a id="method-capi_061c11473983e06d"></a>
## `sg_query_pass_state`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_pass_state`.

```c
SOKOL_GFX_API_DECL sg_pass_state sg_query_pass_state ( void )
```

**Нативный результат:** `sg_pass_state`.

**Форма вызова [`sg_query_pass_state`](../image.lm2#L59257):**

```lm2
image\gpu\sokol\sg_query_pass_state()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28879)

Источник: [sokol_gfx.h:6346](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6346)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_pass_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6346)


<a id="method-capi_f2371f69f8d7835c"></a>
## `sg_query_pipeline_defaults`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_pipeline_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_pipeline_desc`.

```c
SOKOL_GFX_API_DECL sg_pipeline_desc sg_query_pipeline_defaults ( const sg_pipeline_desc * desc )
```

**Нативный результат:** `sg_pipeline_desc`.

**Форма вызова [`sg_query_pipeline_defaults`](../image.lm2#L59833):**

```lm2
image\gpu\sokol\sg_query_pipeline_defaults(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30538)

Источник: [sokol_gfx.h:6373](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6373)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_pipeline_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6373)


<a id="method-capi_d8f6a556e966b528"></a>
## `sg_query_pipeline_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

**Тип результата LMX:** `sg_pipeline_desc`.

```c
SOKOL_GFX_API_DECL sg_pipeline_desc sg_query_pipeline_desc ( sg_pipeline pip )
```

**Нативный результат:** `sg_pipeline_desc`.

**Форма вызова [`sg_query_pipeline_desc`](../image.lm2#L61040):**

```lm2
image\gpu\sokol\sg_query_pipeline_desc(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30449)

Источник: [sokol_gfx.h:6366](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6366)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_pipeline_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6366)


<a id="method-capi_900be839f7954ef4"></a>
## `sg_query_pipeline_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

**Тип результата LMX:** `sg_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_pipeline_info sg_query_pipeline_info ( sg_pipeline pip )
```

**Нативный результат:** `sg_pipeline_info`.

**Форма вызова [`sg_query_pipeline_info`](../image.lm2#L61049):**

```lm2
image\gpu\sokol\sg_query_pipeline_info(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30205)

Источник: [sokol_gfx.h:6359](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6359)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_pipeline_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6359)


<a id="method-capi_eeb94ad81af68dff"></a>
## `sg_query_pipeline_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

**Тип результата LMX:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_pipeline_state ( sg_pipeline pip )
```

**Нативный результат:** `sg_resource_state`.

**Форма вызова [`sg_query_pipeline_state`](../image.lm2#L61058):**

```lm2
image\gpu\sokol\sg_query_pipeline_state(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29321)

Источник: [sokol_gfx.h:6352](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6352)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_pipeline_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6352)


<a id="method-capi_fcd263ed2a9fb8d1"></a>
## `sg_query_pixelformat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `sg_pixel_format` | Формат пикселей, для которого запрашиваются требования к памяти или возможности. † |

**Тип результата LMX:** `sg_pixelformat_info`.

```c
SOKOL_GFX_API_DECL sg_pixelformat_info sg_query_pixelformat ( sg_pixel_format fmt )
```

**Нативный результат:** `sg_pixelformat_info`.

**Форма вызова [`sg_query_pixelformat`](../image.lm2#L61136):**

```lm2
image\gpu\sokol\sg_query_pixelformat(input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:28842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28842)

Источник: [sokol_gfx.h:6343](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6343) · [sokol_gfx.h:6343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6343)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_pixelformat](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6343)


<a id="method-capi_7c32289d09b49221"></a>
## `sg_query_row_pitch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `sg_pixel_format` | Формат пикселей, для которого запрашиваются требования к памяти или возможности. † |
| `width` | `int` | Ширина изображения для расчёта требований к памяти. † |
| `row_align_bytes` | `int` | Требуемое выравнивание строки пикселей в байтах. † |

**Тип результата LMX:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_row_pitch ( sg_pixel_format fmt , int width , int row_align_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`sg_query_row_pitch`](../image.lm2#L58567):**

```lm2
image\gpu\sokol\sg_query_row_pitch(input_fmt input_width input_row_align_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:28863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28863)

Источник: [sokol_gfx.h:6344](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6344) · [sokol_gfx.h:6344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6344)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_row_pitch](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6344)


<a id="method-capi_c997d99414742128"></a>
## `sg_query_sampler_defaults`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_sampler_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_sampler_desc`.

```c
SOKOL_GFX_API_DECL sg_sampler_desc sg_query_sampler_defaults ( const sg_sampler_desc * desc )
```

**Нативный результат:** `sg_sampler_desc`.

**Форма вызова [`sg_query_sampler_defaults`](../image.lm2#L59862):**

```lm2
image\gpu\sokol\sg_query_sampler_defaults(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30528)

Источник: [sokol_gfx.h:6371](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6371)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_sampler_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6371)


<a id="method-capi_2abd81d11c132762"></a>
## `sg_query_sampler_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

**Тип результата LMX:** `sg_sampler_desc`.

```c
SOKOL_GFX_API_DECL sg_sampler_desc sg_query_sampler_desc ( sg_sampler smp )
```

**Нативный результат:** `sg_sampler_desc`.

**Форма вызова [`sg_query_sampler_desc`](../image.lm2#L61215):**

```lm2
image\gpu\sokol\sg_query_sampler_desc(input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30381)

Источник: [sokol_gfx.h:6364](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6364)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_sampler_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6364)


<a id="method-capi_f2ef24c365f1d6a2"></a>
## `sg_query_sampler_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

**Тип результата LMX:** `sg_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_sampler_info sg_query_sampler_info ( sg_sampler smp )
```

**Нативный результат:** `sg_sampler_info`.

**Форма вызова [`sg_query_sampler_info`](../image.lm2#L61224):**

```lm2
image\gpu\sokol\sg_query_sampler_info(input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30181)

Источник: [sokol_gfx.h:6357](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6357)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_sampler_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6357)


<a id="method-capi_80338e7d46326010"></a>
## `sg_query_sampler_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

**Тип результата LMX:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_sampler_state ( sg_sampler smp )
```

**Нативный результат:** `sg_resource_state`.

**Форма вызова [`sg_query_sampler_state`](../image.lm2#L61206):**

```lm2
image\gpu\sokol\sg_query_sampler_state(input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29307)

Источник: [sokol_gfx.h:6350](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6350)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_sampler_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6350)


<a id="method-capi_76f367949bbaf742"></a>
## `sg_query_shader_defaults`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_shader_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_shader_desc`.

```c
SOKOL_GFX_API_DECL sg_shader_desc sg_query_shader_defaults ( const sg_shader_desc * desc )
```

**Нативный результат:** `sg_shader_desc`.

**Форма вызова [`sg_query_shader_defaults`](../image.lm2#L59881):**

```lm2
image\gpu\sokol\sg_query_shader_defaults(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30533)

Источник: [sokol_gfx.h:6372](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6372)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_shader_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6372)


<a id="method-capi_d0fff3c59ed04ae2"></a>
## `sg_query_shader_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

**Тип результата LMX:** `sg_shader_desc`.

```c
SOKOL_GFX_API_DECL sg_shader_desc sg_query_shader_desc ( sg_shader shd )
```

**Нативный результат:** `sg_shader_desc`.

**Форма вызова [`sg_query_shader_desc`](../image.lm2#L61336):**

```lm2
image\gpu\sokol\sg_query_shader_desc(input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30401)

Источник: [sokol_gfx.h:6365](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6365)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_shader_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6365)


<a id="method-capi_3a41ca370044b6e0"></a>
## `sg_query_shader_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

**Тип результата LMX:** `sg_shader_info`.

```c
SOKOL_GFX_API_DECL sg_shader_info sg_query_shader_info ( sg_shader shd )
```

**Нативный результат:** `sg_shader_info`.

**Форма вызова [`sg_query_shader_info`](../image.lm2#L61345):**

```lm2
image\gpu\sokol\sg_query_shader_info(input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30193)

Источник: [sokol_gfx.h:6358](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6358)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_shader_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6358)


<a id="method-capi_d7f5a8a008c9a185"></a>
## `sg_query_shader_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

**Тип результата LMX:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_shader_state ( sg_shader shd )
```

**Нативный результат:** `sg_resource_state`.

**Форма вызова [`sg_query_shader_state`](../image.lm2#L61327):**

```lm2
image\gpu\sokol\sg_query_shader_state(input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29314)

Источник: [sokol_gfx.h:6351](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6351)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_shader_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6351)


<a id="method-capi_eb5a4dfea3f81055"></a>
## `sg_query_stats`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_stats`.

```c
SOKOL_GFX_API_DECL sg_stats sg_query_stats ( void )
```

**Нативный результат:** `sg_stats`.

**Форма вызова [`sg_query_stats`](../image.lm2#L59289):**

```lm2
image\gpu\sokol\sg_query_stats()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28890)

Источник: [sokol_gfx.h:6426](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6426)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_stats](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6426)


<a id="method-capi_bcce3b9a755db941"></a>
## `sg_query_surface_pitch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `sg_pixel_format` | Формат пикселей, для которого запрашиваются требования к памяти или возможности. † |
| `width` | `int` | Ширина изображения для расчёта требований к памяти. † |
| `height` | `int` | Высота изображения для расчёта требований к памяти. † |
| `row_align_bytes` | `int` | Требуемое выравнивание строки пикселей в байтах. † |

**Тип результата LMX:** `int`.

```c
SOKOL_GFX_API_DECL int sg_query_surface_pitch ( sg_pixel_format fmt , int width , int height , int row_align_bytes )
```

**Нативный результат:** `int`.

**Форма вызова [`sg_query_surface_pitch`](../image.lm2#L58583):**

```lm2
image\gpu\sokol\sg_query_surface_pitch(input_fmt input_width input_height input_row_align_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:28871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28871)

Источник: [sokol_gfx.h:6345](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6345) · [sokol_gfx.h:6345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6345)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_surface_pitch](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6345)


<a id="method-capi_2821b2e6acdc58e6"></a>
## `sg_query_view_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_buffer`.

```c
SOKOL_GFX_API_DECL sg_buffer sg_query_view_buffer ( sg_view view )
```

**Нативный результат:** `sg_buffer`.

**Форма вызова [`sg_query_view_buffer`](../image.lm2#L61468):**

```lm2
image\gpu\sokol\sg_query_view_buffer(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30371)

Источник: [sokol_gfx.h:6388](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6388)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_view_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6388)


<a id="method-capi_8104266ae14e5ce7"></a>
## `sg_query_view_defaults`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_view_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_view_desc`.

```c
SOKOL_GFX_API_DECL sg_view_desc sg_query_view_defaults ( const sg_view_desc * desc )
```

**Нативный результат:** `sg_view_desc`.

**Форма вызова [`sg_query_view_defaults`](../image.lm2#L59910):**

```lm2
image\gpu\sokol\sg_query_view_defaults(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30543)

Источник: [sokol_gfx.h:6374](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6374)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_view_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6374)


<a id="method-capi_354565194343c7fb"></a>
## `sg_query_view_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_view_desc`.

```c
SOKOL_GFX_API_DECL sg_view_desc sg_query_view_desc ( sg_view view )
```

**Нативный результат:** `sg_view_desc`.

**Форма вызова [`sg_query_view_desc`](../image.lm2#L61515):**

```lm2
image\gpu\sokol\sg_query_view_desc(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30474)

Источник: [sokol_gfx.h:6367](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6367)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_view_desc](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6367)


<a id="method-capi_f4f3db78824f8e54"></a>
## `sg_query_view_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_image`.

```c
SOKOL_GFX_API_DECL sg_image sg_query_view_image ( sg_view view )
```

**Нативный результат:** `sg_image`.

**Форма вызова [`sg_query_view_image`](../image.lm2#L61497):**

```lm2
image\gpu\sokol\sg_query_view_image(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30360)

Источник: [sokol_gfx.h:6387](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6387)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_view_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6387)


<a id="method-capi_b2bb3e0e7a6c446c"></a>
## `sg_query_view_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_view_info`.

```c
SOKOL_GFX_API_DECL sg_view_info sg_query_view_info ( sg_view view )
```

**Нативный результат:** `sg_view_info`.

**Форма вызова [`sg_query_view_info`](../image.lm2#L61524):**

```lm2
image\gpu\sokol\sg_query_view_info(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30217)

Источник: [sokol_gfx.h:6360](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6360)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_view_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6360)


<a id="method-capi_8b18b6daf69b9996"></a>
## `sg_query_view_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_view_state ( sg_view view )
```

**Нативный результат:** `sg_resource_state`.

**Форма вызова [`sg_query_view_state`](../image.lm2#L61506):**

```lm2
image\gpu\sokol\sg_query_view_state(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29328)

Источник: [sokol_gfx.h:6353](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6353)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_view_state](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6353)


<a id="method-capi_6a915d035def106d"></a>
## `sg_query_view_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_view_type`.

```c
SOKOL_GFX_API_DECL sg_view_type sg_query_view_type ( sg_view view )
```

**Нативный результат:** `sg_view_type`.

**Форма вызова [`sg_query_view_type`](../image.lm2#L61533):**

```lm2
image\gpu\sokol\sg_query_view_type(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30349)

Источник: [sokol_gfx.h:6386](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6386)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_query_view_type](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6386)


<a id="method-capi_31aaf36b0a60203d"></a>
## `sg_remove_commit_listener`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `listener` | `sg_commit_listener` | Функция уведомления о завершении кадра и связанный пользовательский контекст. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_remove_commit_listener ( sg_commit_listener listener )
```

**Нативный результат:** `bool`.

**Форма вызова [`sg_remove_commit_listener`](../image.lm2#L60588):**

```lm2
image\gpu\sokol\sg_remove_commit_listener(input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30124)

Источник: [sokol_gfx.h:6294](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6294) · [sokol_gfx.h:6294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6294)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_remove_commit_listener](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6294)


<a id="method-capi_b34ef914245948fc"></a>
## `sg_reset_state_cache`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_reset_state_cache ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_reset_state_cache`](../image.lm2#L59463):**

```lm2
image\gpu\sokol\sg_reset_state_cache()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:29868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29868)

Источник: [sokol_gfx.h:6289](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6289)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_reset_state_cache](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6289)


<a id="method-capi_3e52d683cafc4b20"></a>
## `sg_seal_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

```c
SOKOL_GFX_API_DECL void sg_seal_buffer ( sg_buffer buf )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_seal_buffer`](../image.lm2#L60518):**

```lm2
image\gpu\sokol\sg_seal_buffer(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29972)

Источник: [sokol_gfx.h:6332](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6332)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_seal_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6332)


<a id="method-capi_1f2fd7aa907fe1c5"></a>
## `sg_seal_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

```c
SOKOL_GFX_API_DECL void sg_seal_image ( sg_image img )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_seal_image`](../image.lm2#L60885):**

```lm2
image\gpu\sokol\sg_seal_image(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29987)

Источник: [sokol_gfx.h:6333](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6333)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_seal_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6333)


<a id="method-capi_5ba4459c1b7e019e"></a>
## `sg_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_desc` | Настройки графической подсистемы: ограничения ресурсов, выделение памяти, журнал и среда реализации. † |

```c
SOKOL_GFX_API_DECL void sg_setup ( const sg_desc * desc )
```

настройки и различные function

**Нативный результат:** `void`.

**Форма вызова [`sg_setup`](../image.lm2#L59785):**

```lm2
image\gpu\sokol\sg_setup(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:28793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28793)

Источник: [sokol_gfx.h:6285](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6285) · [sokol_gfx.h:6286](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6286) · [sokol_gfx.h:6286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_gfx.h#L6286)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_setup](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6286)


<a id="method-capi_09a464e7d00e3bb1"></a>
## `sg_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_shutdown ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_shutdown`](../image.lm2#L59468):**

```lm2
image\gpu\sokol\sg_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:28809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28809)

Источник: [sokol_gfx.h:6287](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_shutdown](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6287)


<a id="method-capi_51fd64087da44d49"></a>
## `sg_stats_enabled`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_stats_enabled ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sg_stats_enabled`](../image.lm2#L59059):**

```lm2
image\gpu\sokol\sg_stats_enabled()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30139)

Источник: [sokol_gfx.h:6425](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6425)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_stats_enabled](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6425)


<a id="method-capi_3242ef4eec8c6ece"></a>
## `sg_uninit_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_buffer ( sg_buffer buf )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_uninit_buffer`](../image.lm2#L60523):**

```lm2
image\gpu\sokol\sg_uninit_buffer(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29131)

Источник: [sokol_gfx.h:6409](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6409)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_uninit_buffer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6409)


<a id="method-capi_55480fb33cc4b4a7"></a>
## `sg_uninit_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_image ( sg_image img )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_uninit_image`](../image.lm2#L60890):**

```lm2
image\gpu\sokol\sg_uninit_image(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29145)

Источник: [sokol_gfx.h:6410](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6410)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_uninit_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6410)


<a id="method-capi_9dec7817e6c0bcc3"></a>
## `sg_uninit_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_pipeline ( sg_pipeline pip )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_uninit_pipeline`](../image.lm2#L61096):**

```lm2
image\gpu\sokol\sg_uninit_pipeline(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29187)

Источник: [sokol_gfx.h:6413](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6413)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_uninit_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6413)


<a id="method-capi_bf5c4c73be54a675"></a>
## `sg_uninit_sampler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_sampler ( sg_sampler smp )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_uninit_sampler`](../image.lm2#L61257):**

```lm2
image\gpu\sokol\sg_uninit_sampler(input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29159)

Источник: [sokol_gfx.h:6411](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6411)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_uninit_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6411)


<a id="method-capi_e33ca8d1e706e454"></a>
## `sg_uninit_shader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_shader ( sg_shader shd )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_uninit_shader`](../image.lm2#L61378):**

```lm2
image\gpu\sokol\sg_uninit_shader(input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29173)

Источник: [sokol_gfx.h:6412](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6412)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_uninit_shader](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6412)


<a id="method-capi_b2fa4220d459b45c"></a>
## `sg_uninit_view`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

```c
SOKOL_GFX_API_DECL void sg_uninit_view ( sg_view view )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_uninit_view`](../image.lm2#L61566):**

```lm2
image\gpu\sokol\sg_uninit_view(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29201)

Источник: [sokol_gfx.h:6414](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6414)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_uninit_view](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6414)


<a id="method-capi_522afd885b313bbe"></a>
## `sg_wgpu_command_encoder`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_command_encoder ( void )
```

WebGPU: вернуть WGPUCommandEncoder этого frame

**Нативный результат:** `const void *`.

**Форма вызова [`sg_wgpu_command_encoder`](../image.lm2#L58864):**

```lm2
image\gpu\sokol\sg_wgpu_command_encoder()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30826)

Источник: [sokol_gfx.h:6586](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6586) · [sokol_gfx.h:6587](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6587)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_wgpu_command_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6587)


<a id="method-capi_b441dc324649bf94"></a>
## `sg_wgpu_compute_pass_encoder`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_compute_pass_encoder ( void )
```

WebGPU: возвращает WGPUComputePassEncoder текущего прохода (возвращает 0 при внешнем проходе или в проходе рендеринга)

**Нативный результат:** `const void *`.

**Форма вызова [`sg_wgpu_compute_pass_encoder`](../image.lm2#L58870):**

```lm2
image\gpu\sokol\sg_wgpu_compute_pass_encoder()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30842)

Источник: [sokol_gfx.h:6590](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6590) · [sokol_gfx.h:6591](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6591)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_wgpu_compute_pass_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6591)


<a id="method-capi_02db78be69e2179a"></a>
## `sg_wgpu_device`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_device ( void )
```

WebGPU: вернуть object WGPUDevice

**Нативный результат:** `const void *`.

**Форма вызова [`sg_wgpu_device`](../image.lm2#L58876):**

```lm2
image\gpu\sokol\sg_wgpu_device()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30810)

Источник: [sokol_gfx.h:6582](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6582) · [sokol_gfx.h:6583](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6583)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_wgpu_device](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6583)


<a id="method-capi_18305fb882b7ad49"></a>
## `sg_wgpu_query_buffer_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_wgpu_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_buffer_info sg_wgpu_query_buffer_info ( sg_buffer buf )
```

WebGPU: получить object ресурсов внутреннего buffer

**Нативный результат:** `sg_wgpu_buffer_info`.

**Форма вызова [`sg_wgpu_query_buffer_info`](../image.lm2#L60485):**

```lm2
image\gpu\sokol\sg_wgpu_query_buffer_info(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30850)

Источник: [sokol_gfx.h:6592](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6592) · [sokol_gfx.h:6593](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6593)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_wgpu_query_buffer_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6593)


<a id="method-capi_4b55d9ca865250f0"></a>
## `sg_wgpu_query_image_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_wgpu_image_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_image_info sg_wgpu_query_image_info ( sg_image img )
```

WebGPU: получить внутренние object ресурсов изображения

**Нативный результат:** `sg_wgpu_image_info`.

**Форма вызова [`sg_wgpu_query_image_info`](../image.lm2#L60862):**

```lm2
image\gpu\sokol\sg_wgpu_query_image_info(input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30864)

Источник: [sokol_gfx.h:6594](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6594) · [sokol_gfx.h:6595](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6595)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_wgpu_query_image_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6595)


<a id="method-capi_c0878d80c07b28f0"></a>
## `sg_wgpu_query_pipeline_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

**Тип результата LMX:** `sg_wgpu_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_pipeline_info sg_wgpu_query_pipeline_info ( sg_pipeline pip )
```

WebGPU: получение object ресурсов внутреннего конвейера

**Нативный результат:** `sg_wgpu_pipeline_info`.

**Форма вызова [`sg_wgpu_query_pipeline_info`](../image.lm2#L61068):**

```lm2
image\gpu\sokol\sg_wgpu_query_pipeline_info(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30908)

Источник: [sokol_gfx.h:6600](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6600) · [sokol_gfx.h:6601](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6601)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_wgpu_query_pipeline_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6601)


<a id="method-capi_3943318bf9880b17"></a>
## `sg_wgpu_query_sampler_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

**Тип результата LMX:** `sg_wgpu_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_sampler_info sg_wgpu_query_sampler_info ( sg_sampler smp )
```

WebGPU: получить внутренние object ресурсов сэмплера

**Нативный результат:** `sg_wgpu_sampler_info`.

**Форма вызова [`sg_wgpu_query_sampler_info`](../image.lm2#L61234):**

```lm2
image\gpu\sokol\sg_wgpu_query_sampler_info(input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30878)

Источник: [sokol_gfx.h:6596](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6596) · [sokol_gfx.h:6597](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6597)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_wgpu_query_sampler_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6597)


<a id="method-capi_40f5fd03c87f1157"></a>
## `sg_wgpu_query_shader_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

**Тип результата LMX:** `sg_wgpu_shader_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_shader_info sg_wgpu_query_shader_info ( sg_shader shd )
```

WebGPU: получить внутренние object ресурсов shader

**Нативный результат:** `sg_wgpu_shader_info`.

**Форма вызова [`sg_wgpu_query_shader_info`](../image.lm2#L61355):**

```lm2
image\gpu\sokol\sg_wgpu_query_shader_info(input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30892)

Источник: [sokol_gfx.h:6598](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6598) · [sokol_gfx.h:6599](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6599)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_wgpu_query_shader_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6599)


<a id="method-capi_f0a3959dd25d13c2"></a>
## `sg_wgpu_query_view_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_wgpu_view_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_view_info sg_wgpu_query_view_info ( sg_view view )
```

WebGPU: получить object ресурсов внутреннего представления

**Нативный результат:** `sg_wgpu_view_info`.

**Форма вызова [`sg_wgpu_query_view_info`](../image.lm2#L61543):**

```lm2
image\gpu\sokol\sg_wgpu_query_view_info(input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:30923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30923)

Источник: [sokol_gfx.h:6602](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6602) · [sokol_gfx.h:6603](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6603)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_wgpu_query_view_info](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6603)


<a id="method-capi_c0bac260a452ffbb"></a>
## `sg_wgpu_queue`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_queue ( void )
```

WebGPU: вернуть object WGPUQueue

**Нативный результат:** `const void *`.

**Форма вызова [`sg_wgpu_queue`](../image.lm2#L58882):**

```lm2
image\gpu\sokol\sg_wgpu_queue()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30818)

Источник: [sokol_gfx.h:6584](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6584) · [sokol_gfx.h:6585](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6585)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_wgpu_queue](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6585)


<a id="method-capi_a400a586145299da"></a>
## `sg_wgpu_render_pass_encoder`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_void_ptr`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_render_pass_encoder ( void )
```

WebGPU: возвращает WGPURenderPassEncoder текущего прохода (возвращает 0 при внешнем проходе или в вычислительном проходе)

**Нативный результат:** `const void *`.

**Форма вызова [`sg_wgpu_render_pass_encoder`](../image.lm2#L58888):**

```lm2
image\gpu\sokol\sg_wgpu_render_pass_encoder()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gfx.h:30834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30834)

Источник: [sokol_gfx.h:6588](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6588) · [sokol_gfx.h:6589](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6589)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_wgpu_render_pass_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6589)


<a id="method-capi_e4308525245de0b6"></a>
## `sg_write_buffer_transient`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_write_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_write_buffer_transient ( const sg_write_buffer_desc * desc )
```

function обновления ресурсов (wip new resource update api)

**Нативный результат:** `void`.

**Форма вызова [`sg_write_buffer_transient`](../image.lm2#L59920):**

```lm2
image\gpu\sokol\sg_write_buffer_transient(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29874)

Источник: [sokol_gfx.h:6327](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6327) · [sokol_gfx.h:6328](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6328)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_write_buffer_transient](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6328)


<a id="method-capi_912dd8f212ea1ae3"></a>
## `sg_write_buffer_unsealed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_write_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_write_buffer_unsealed ( const sg_write_buffer_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_write_buffer_unsealed`](../image.lm2#L59925):**

```lm2
image\gpu\sokol\sg_write_buffer_unsealed(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29932)

Источник: [sokol_gfx.h:6330](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6330)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_write_buffer_unsealed](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6330)


<a id="method-capi_3697aeb466c2e525"></a>
## `sg_write_image_transient`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_write_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_write_image_transient ( const sg_write_image_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_write_image_transient`](../image.lm2#L59934):**

```lm2
image\gpu\sokol\sg_write_image_transient(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29903)

Источник: [sokol_gfx.h:6329](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6329)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_write_image_transient](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6329)


<a id="method-capi_5682a9234617a733"></a>
## `sg_write_image_unsealed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_write_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_write_image_unsealed ( const sg_write_image_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_write_image_unsealed`](../image.lm2#L59939):**

```lm2
image\gpu\sokol\sg_write_image_unsealed(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gfx.h:29952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29952)

Источник: [sokol_gfx.h:6331](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6331)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sg_write_image_unsealed](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6331)


<a id="method-capi_fb695e57fb81b6d4"></a>
## `sgl_begin_line_strip`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_line_strip ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_line_strip`](../image.lm2#L59473):**

```lm2
image\gpu\sokol\sgl_begin_line_strip()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4006)

Источник: [sokol_gl.h:909](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L909)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_begin_line_strip](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L909)


<a id="method-capi_98db00389677cf27"></a>
## `sgl_begin_lines`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_lines ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_lines`](../image.lm2#L59478):**

```lm2
image\gpu\sokol\sgl_begin_lines()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3996)

Источник: [sokol_gl.h:908](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L908)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_begin_lines](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L908)


<a id="method-capi_204c33df1aeea532"></a>
## `sgl_begin_points`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_points ( void )
```

определить примитивы, каждое начало/конец — это одна команда рисования

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_points`](../image.lm2#L59484):**

```lm2
image\gpu\sokol\sgl_begin_points()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3986)

Источник: [sokol_gl.h:906](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L906) · [sokol_gl.h:907](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L907)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_begin_points](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L907)


<a id="method-capi_14de6b79ade390bd"></a>
## `sgl_begin_quads`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_quads ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_quads`](../image.lm2#L59489):**

```lm2
image\gpu\sokol\sgl_begin_quads()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4036)

Источник: [sokol_gl.h:912](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L912)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_begin_quads](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L912)


<a id="method-capi_6a7e834834804c21"></a>
## `sgl_begin_triangle_strip`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_triangle_strip ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_triangle_strip`](../image.lm2#L59494):**

```lm2
image\gpu\sokol\sgl_begin_triangle_strip()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4026)

Источник: [sokol_gl.h:911](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L911)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_begin_triangle_strip](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L911)


<a id="method-capi_4677b5059928f731"></a>
## `sgl_begin_triangles`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_triangles ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_triangles`](../image.lm2#L59499):**

```lm2
image\gpu\sokol\sgl_begin_triangles()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4016)

Источник: [sokol_gl.h:910](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L910)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_begin_triangles](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L910)


<a id="method-capi_f47f52aeae8533b4"></a>
## `sgl_c1i`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rgba` | `uint32_t` | Упакованный цвет RGBA текущей или создаваемой вершины. † |

```c
SOKOL_GL_API_DECL void sgl_c1i ( uint32_t rgba )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_c1i`](../image.lm2#L61811):**

```lm2
image\gpu\sokol\sgl_c1i(input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4153)

Источник: [sokol_gl.h:903](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L903) · [sokol_gl.h:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L903)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_c1i](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L903)


<a id="method-capi_62abe40058fd790c"></a>
## `sgl_c3b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_c3b ( uint8_t r , uint8_t g , uint8_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_c3b`](../image.lm2#L61899):**

```lm2
image\gpu\sokol\sgl_c3b(input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4139)

Источник: [sokol_gl.h:901](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L901)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_c3b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L901)


<a id="method-capi_7f47b2c9c7242c45"></a>
## `sgl_c3f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_c3f ( float r , float g , float b )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_c3f`](../image.lm2#L57318):**

```lm2
image\gpu\sokol\sgl_c3f(input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4125)

Источник: [sokol_gl.h:899](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L899)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_c3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L899)


<a id="method-capi_be05953a21f7e275"></a>
## `sgl_c4b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_c4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_c4b`](../image.lm2#L61959):**

```lm2
image\gpu\sokol\sgl_c4b(input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4146)

Источник: [sokol_gl.h:902](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L902)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_c4b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L902)


<a id="method-capi_8118c21883364acc"></a>
## `sgl_c4f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_c4f ( float r , float g , float b , float a )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_c4f`](../image.lm2#L57356):**

```lm2
image\gpu\sokol\sgl_c4f(input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4132)

Источник: [sokol_gl.h:900](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L900)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_c4f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L900)


<a id="method-capi_049504034cdcbdf7"></a>
## `sgl_context_draw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Графический контекст непосредственного режима и накопленное состояние рисования. † |

```c
SOKOL_GL_API_DECL void sgl_context_draw ( sgl_context ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_context_draw`](../image.lm2#L61684):**

```lm2
image\gpu\sokol\sgl_context_draw(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4526)

Источник: [sokol_gl.h:852](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L852)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_context_draw](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L852)


<a id="method-capi_6c02092d90a094f4"></a>
## `sgl_context_draw_layer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Графический контекст непосредственного режима и накопленное состояние рисования. † |
| `layer_id` | `int` | Идентификатор слоя рисования для выбора или визуализации. † |

```c
SOKOL_GL_API_DECL void sgl_context_draw_layer ( sgl_context ctx , int layer_id )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_context_draw_layer`](../image.lm2#L58638):**

```lm2
image\gpu\sokol\sgl_context_draw_layer(input_ctx input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4534)

Источник: [sokol_gl.h:854](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L854) · [sokol_gl.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L854)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_context_draw_layer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L854)


<a id="method-capi_e63e39ccee0d5ee3"></a>
## `sgl_context_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Графический контекст непосредственного режима и накопленное состояние рисования. † |

**Тип результата LMX:** `sgl_error_t`.

```c
SOKOL_GL_API_DECL sgl_error_t sgl_context_error ( sgl_context ctx )
```

**Нативный результат:** `sgl_error_t`.

**Форма вызова [`sgl_context_error`](../image.lm2#L61676):**

```lm2
image\gpu\sokol\sgl_context_error(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3719)

Источник: [sokol_gl.h:837](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L837)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_context_error](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L837)


<a id="method-capi_25fb5c8f94cf28c3"></a>
## `sgl_context_make_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Графический контекст непосредственного режима и накопленное состояние рисования. † |
| `desc` | `@const_sg_pipeline_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sgl_pipeline`.

```c
SOKOL_GL_API_DECL sgl_pipeline sgl_context_make_pipeline ( sgl_context ctx , const sg_pipeline_desc * desc )
```

**Нативный результат:** `sgl_pipeline`.

**Форма вызова [`sgl_context_make_pipeline`](../image.lm2#L58650):**

```lm2
image\gpu\sokol\sgl_context_make_pipeline(input_ctx input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3806)

Источник: [sokol_gl.h:858](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L858)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_context_make_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L858)


<a id="method-capi_1df259ab971c3aaa"></a>
## `sgl_default_context`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_default_context ( void )
```

**Нативный результат:** `sgl_context`.

**Форма вызова [`sgl_default_context`](../image.lm2#L59313):**

```lm2
image\gpu\sokol\sgl_default_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3772)

Источник: [sokol_gl.h:844](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L844)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_default_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L844)


<a id="method-capi_ff35791416f95e1d"></a>
## `sgl_defaults`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_defaults ( void )
```

рендеринг function состояния

**Нативный результат:** `void`.

**Форма вызова [`sgl_defaults`](../image.lm2#L59505):**

```lm2
image\gpu\sokol\sgl_defaults()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3870)

Источник: [sokol_gl.h:861](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L861) · [sokol_gl.h:862](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L862)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_defaults](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L862)


<a id="method-capi_1b1e43f67d853d6d"></a>
## `sgl_deg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rad` | `float` | Угол в радианах для преобразования в градусы. † |

**Тип результата LMX:** `float`.

```c
SOKOL_GL_API_DECL float sgl_deg ( float rad )
```

**Нативный результат:** `float`.

**Форма вызова [`sgl_deg`](../image.lm2#L57286):**

```lm2
image\gpu\sokol\sgl_deg(input_rad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3735)

Источник: [sokol_gl.h:835](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L835) · [sokol_gl.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L835)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_deg](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L835)


<a id="method-capi_1b036cec16ffaf27"></a>
## `sgl_destroy_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Графический контекст непосредственного режима и накопленное состояние рисования. † |

```c
SOKOL_GL_API_DECL void sgl_destroy_context ( sgl_context ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_destroy_context`](../image.lm2#L61689):**

```lm2
image\gpu\sokol\sgl_destroy_context(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3744)

Источник: [sokol_gl.h:841](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L841)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_destroy_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L841)


<a id="method-capi_38ca8a850fa82d96"></a>
## `sgl_destroy_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sgl_pipeline` | Дескриптор конвейера рисования непосредственного режима. † |

```c
SOKOL_GL_API_DECL void sgl_destroy_pipeline ( sgl_pipeline pip )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_destroy_pipeline`](../image.lm2#L61723):**

```lm2
image\gpu\sokol\sgl_destroy_pipeline(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3816)

Источник: [sokol_gl.h:859](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L859) · [sokol_gl.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L859)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_destroy_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L859)


<a id="method-capi_79db40655edb8ff9"></a>
## `sgl_disable_texture`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_disable_texture ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_disable_texture`](../image.lm2#L59510):**

```lm2
image\gpu\sokol\sgl_disable_texture()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3957)

Источник: [sokol_gl.h:868](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L868)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_disable_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L868)


<a id="method-capi_5048fe8a00160d67"></a>
## `sgl_draw`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_draw ( void )
```

рисовать записанные команды (вызов внутри прохода рендеринга sokol-gfx)

**Нативный результат:** `void`.

**Форма вызова [`sgl_draw`](../image.lm2#L59516):**

```lm2
image\gpu\sokol\sgl_draw()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4510)

Источник: [sokol_gl.h:850](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L850) · [sokol_gl.h:851](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L851)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_draw](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L851)


<a id="method-capi_1a739532b9e0943e"></a>
## `sgl_draw_layer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer_id` | `int` | Идентификатор слоя рисования для выбора или визуализации. † |

```c
SOKOL_GL_API_DECL void sgl_draw_layer ( int layer_id )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_draw_layer`](../image.lm2#L57731):**

```lm2
image\gpu\sokol\sgl_draw_layer(input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4518)

Источник: [sokol_gl.h:853](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L853) · [sokol_gl.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L853)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_draw_layer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L853)


<a id="method-capi_4c60d2dc2d5237eb"></a>
## `sgl_enable_texture`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_enable_texture ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_enable_texture`](../image.lm2#L59521):**

```lm2
image\gpu\sokol\sgl_enable_texture()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3947)

Источник: [sokol_gl.h:867](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L867)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_enable_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L867)


<a id="method-capi_ede828c53c755b2d"></a>
## `sgl_end`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_end ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_end`](../image.lm2#L59526):**

```lm2
image\gpu\sokol\sgl_end()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4046)

Источник: [sokol_gl.h:937](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L937)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_end](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L937)


<a id="method-capi_3153398117d01318"></a>
## `sgl_error`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sgl_error_t`.

```c
SOKOL_GL_API_DECL sgl_error_t sgl_error ( void )
```

**Нативный результат:** `sgl_error_t`.

**Форма вызова [`sgl_error`](../image.lm2#L59326):**

```lm2
image\gpu\sokol\sgl_error()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3707)

Источник: [sokol_gl.h:836](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L836)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_error](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L836)


<a id="method-capi_6e054836e5104b3c"></a>
## `sgl_frustum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `float` | Левая граница отсечения объёма проекции. † |
| `r` | `float` | Правая граница отсечения объёма проекции. † |
| `b` | `float` | Нижняя граница отсечения объёма проекции. † |
| `t` | `float` | Верхняя граница отсечения объёма проекции. † |
| `n` | `float` | Ближняя граница отсечения объёма проекции. † |
| `f` | `float` | Дальняя граница отсечения объёма проекции. † |

```c
SOKOL_GL_API_DECL void sgl_frustum ( float l , float r , float b , float t , float n , float f )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_frustum`](../image.lm2#L57267):**

```lm2
image\gpu\sokol\sgl_frustum(input_l input_r input_b input_t input_n input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4435)

Источник: [sokol_gl.h:890](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L890)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_frustum](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L890)


<a id="method-capi_959fe8d6c4661cbd"></a>
## `sgl_get_context`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_get_context ( void )
```

**Нативный результат:** `sgl_context`.

**Форма вызова [`sgl_get_context`](../image.lm2#L59318):**

```lm2
image\gpu\sokol\sgl_get_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3767)

Источник: [sokol_gl.h:843](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L843)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_get_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L843)


<a id="method-capi_e7867dcf1ed726f9"></a>
## `sgl_layer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer_id` | `int` | Идентификатор слоя рисования для выбора или визуализации. † |

```c
SOKOL_GL_API_DECL void sgl_layer ( int layer_id )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_layer`](../image.lm2#L57736):**

```lm2
image\gpu\sokol\sgl_layer(input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3891)

Источник: [sokol_gl.h:870](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L870) · [sokol_gl.h:870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L870)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_layer](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L870)


<a id="method-capi_42c7fa91916ee927"></a>
## `sgl_load_default_pipeline`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_load_default_pipeline ( void )
```

function stack конвейера

**Нативный результат:** `void`.

**Форма вызова [`sgl_load_default_pipeline`](../image.lm2#L59532):**

```lm2
image\gpu\sokol\sgl_load_default_pipeline()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3831)

Источник: [sokol_gl.h:872](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L872) · [sokol_gl.h:873](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L873)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_load_default_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L873)


<a id="method-capi_e6ea5810975c532d"></a>
## `sgl_load_identity`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_load_identity ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_load_identity`](../image.lm2#L59537):**

```lm2
image\gpu\sokol\sgl_load_identity()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4352)

Источник: [sokol_gl.h:882](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L882)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_load_identity](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L882)


<a id="method-capi_114204db07b44085"></a>
## `sgl_load_matrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Матрица преобразования графических координат. † |

```c
SOKOL_GL_API_DECL void sgl_load_matrix ( const float m [ 16 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_load_matrix`](../image.lm2#L56716):**

```lm2
image\gpu\sokol\sgl_load_matrix(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4362)

Источник: [sokol_gl.h:883](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L883)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_load_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L883)


<a id="method-capi_bfa25dc48b097ed2"></a>
## `sgl_load_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sgl_pipeline` | Дескриптор конвейера рисования непосредственного режима. † |

```c
SOKOL_GL_API_DECL void sgl_load_pipeline ( sgl_pipeline pip )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_load_pipeline`](../image.lm2#L61728):**

```lm2
image\gpu\sokol\sgl_load_pipeline(input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3821)

Источник: [sokol_gl.h:874](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L874) · [sokol_gl.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L874)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_load_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L874)


<a id="method-capi_52ab74fe47b08481"></a>
## `sgl_load_transpose_matrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Матрица преобразования графических координат. † |

```c
SOKOL_GL_API_DECL void sgl_load_transpose_matrix ( const float m [ 16 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_load_transpose_matrix`](../image.lm2#L56721):**

```lm2
image\gpu\sokol\sgl_load_transpose_matrix(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4372)

Источник: [sokol_gl.h:884](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L884)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_load_transpose_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L884)


<a id="method-capi_60f40314cb1fe33a"></a>
## `sgl_lookat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `eye_x` | `float` | Компонента x положения камеры. † |
| `eye_y` | `float` | Компонента y положения камеры. † |
| `eye_z` | `float` | Компонента z положения камеры. † |
| `center_x` | `float` | Компонента x целевой точки наблюдения. † |
| `center_y` | `float` | Компонента y целевой точки наблюдения. † |
| `center_z` | `float` | Компонента z целевой точки наблюдения. † |
| `up_x` | `float` | Компонента x верхнего вектора камеры. † |
| `up_y` | `float` | Компонента y верхнего вектора камеры. † |
| `up_z` | `float` | Компонента z верхнего вектора камеры. † |

```c
SOKOL_GL_API_DECL void sgl_lookat ( float eye_x , float eye_y , float eye_z , float center_x , float center_y , float center_z , float up_x , float up_y , float up_z )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_lookat`](../image.lm2#L57235):**

```lm2
image\gpu\sokol\sgl_lookat(input_eye_x input_eye_y input_eye_z input_center_x input_center_y input_center_z input_up_x input_up_y input_up_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4465)

Источник: [sokol_gl.h:893](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L893) · [sokol_gl.h:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L893)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_lookat](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L893)


<a id="method-capi_2424232952d893dd"></a>
## `sgl_make_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sgl_context_desc_t` | Настройки контекста непосредственного рисования: вместимость команд и вершин, форматы буфера кадра. † |

**Тип результата LMX:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_make_context ( const sgl_context_desc_t * desc )
```

контекстные function

**Нативный результат:** `sgl_context`.

**Форма вызова [`sgl_make_context`](../image.lm2#L59950):**

```lm2
image\gpu\sokol\sgl_make_context(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3739)

Источник: [sokol_gl.h:839](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L839) · [sokol_gl.h:840](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L840) · [sokol_gl.h:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L840)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_make_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L840)


<a id="method-capi_4e0c25d81ab4eef2"></a>
## `sgl_make_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sg_pipeline_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sgl_pipeline`.

```c
SOKOL_GL_API_DECL sgl_pipeline sgl_make_pipeline ( const sg_pipeline_desc * desc )
```

создавать и уничтожать object конвейера

**Нативный результат:** `sgl_pipeline`.

**Форма вызова [`sgl_make_pipeline`](../image.lm2#L59843):**

```lm2
image\gpu\sokol\sgl_make_pipeline(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3796)

Источник: [sokol_gl.h:856](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L856) · [sokol_gl.h:857](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L857)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_make_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L857)


<a id="method-capi_f2c03cdfe2596e14"></a>
## `sgl_matrix_mode_modelview`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_modelview ( void )
```

function матричного stack

**Нативный результат:** `void`.

**Форма вызова [`sgl_matrix_mode_modelview`](../image.lm2#L59543):**

```lm2
image\gpu\sokol\sgl_matrix_mode_modelview()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4328)

Источник: [sokol_gl.h:878](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L878) · [sokol_gl.h:879](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L879)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_matrix_mode_modelview](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L879)


<a id="method-capi_80f250092446b22c"></a>
## `sgl_matrix_mode_projection`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_projection ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_matrix_mode_projection`](../image.lm2#L59548):**

```lm2
image\gpu\sokol\sgl_matrix_mode_projection()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4336)

Источник: [sokol_gl.h:880](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L880)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_matrix_mode_projection](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L880)


<a id="method-capi_fe1209c2f68adfdf"></a>
## `sgl_matrix_mode_texture`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_texture ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_matrix_mode_texture`](../image.lm2#L59553):**

```lm2
image\gpu\sokol\sgl_matrix_mode_texture()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4344)

Источник: [sokol_gl.h:881](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L881)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_matrix_mode_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L881)


<a id="method-capi_1390ad21c9340cb8"></a>
## `sgl_mult_matrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Матрица преобразования графических координат. † |

```c
SOKOL_GL_API_DECL void sgl_mult_matrix ( const float m [ 16 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_mult_matrix`](../image.lm2#L56726):**

```lm2
image\gpu\sokol\sgl_mult_matrix(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4382)

Источник: [sokol_gl.h:885](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L885)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_mult_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L885)


<a id="method-capi_e4783de7923e0a49"></a>
## `sgl_mult_transpose_matrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Матрица преобразования графических координат. † |

```c
SOKOL_GL_API_DECL void sgl_mult_transpose_matrix ( const float m [ 16 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_mult_transpose_matrix`](../image.lm2#L56731):**

```lm2
image\gpu\sokol\sgl_mult_transpose_matrix(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4393)

Источник: [sokol_gl.h:886](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L886)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_mult_transpose_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L886)


<a id="method-capi_a6dc6bb289b51c75"></a>
## `sgl_num_commands`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_GL_API_DECL int sgl_num_commands ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sgl_num_commands`](../image.lm2#L58986):**

```lm2
image\gpu\sokol\sgl_num_commands()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3786)

Источник: [sokol_gl.h:848](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L848)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_num_commands](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L848)


<a id="method-capi_1f329286b6de9c34"></a>
## `sgl_num_vertices`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_GL_API_DECL int sgl_num_vertices ( void )
```

получить информацию о записанных vertex и командах в текущем context

**Нативный результат:** `int`.

**Форма вызова [`sgl_num_vertices`](../image.lm2#L58992):**

```lm2
image\gpu\sokol\sgl_num_vertices()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3776)

Источник: [sokol_gl.h:846](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L846) · [sokol_gl.h:847](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L847)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_num_vertices](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L847)


<a id="method-capi_051856950e7a1a62"></a>
## `sgl_ortho`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `float` | Левая граница отсечения объёма проекции. † |
| `r` | `float` | Правая граница отсечения объёма проекции. † |
| `b` | `float` | Нижняя граница отсечения объёма проекции. † |
| `t` | `float` | Верхняя граница отсечения объёма проекции. † |
| `n` | `float` | Ближняя граница отсечения объёма проекции. † |
| `f` | `float` | Дальняя граница отсечения объёма проекции. † |

```c
SOKOL_GL_API_DECL void sgl_ortho ( float l , float r , float b , float t , float n , float f )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_ortho`](../image.lm2#L57277):**

```lm2
image\gpu\sokol\sgl_ortho(input_l input_r input_b input_t input_n input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4445)

Источник: [sokol_gl.h:891](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L891)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_ortho](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L891)


<a id="method-capi_c46cb4ddf352ce7a"></a>
## `sgl_perspective`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fov_y` | `float` | Вертикальный угол поля зрения перспективной проекции. † |
| `aspect` | `float` | Отношение ширины к высоте проекции. † |
| `z_near` | `float` | Расстояние до ближней плоскости отсечения. † |
| `z_far` | `float` | Расстояние до дальней плоскости отсечения. † |

```c
SOKOL_GL_API_DECL void sgl_perspective ( float fov_y , float aspect , float z_near , float z_far )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_perspective`](../image.lm2#L57249):**

```lm2
image\gpu\sokol\sgl_perspective(input_fov_y input_aspect input_z_near input_z_far)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4455)

Источник: [sokol_gl.h:892](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L892) · [sokol_gl.h:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L892)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_perspective](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L892)


<a id="method-capi_ef167be65ddc6c34"></a>
## `sgl_point_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `float` | Размер точек при растеризации точечных примитивов. † |

```c
SOKOL_GL_API_DECL void sgl_point_size ( float s )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_point_size`](../image.lm2#L57364):**

```lm2
image\gpu\sokol\sgl_point_size(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4110)

Источник: [sokol_gl.h:904](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L904) · [sokol_gl.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L904)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_point_size](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L904)


<a id="method-capi_ab7cd9c4a2056b1a"></a>
## `sgl_pop_matrix`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_pop_matrix ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_pop_matrix`](../image.lm2#L59558):**

```lm2
image\gpu\sokol\sgl_pop_matrix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4494)

Источник: [sokol_gl.h:895](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L895)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_pop_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L895)


<a id="method-capi_8529810bf5c52993"></a>
## `sgl_pop_pipeline`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_pop_pipeline ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_pop_pipeline`](../image.lm2#L59563):**

```lm2
image\gpu\sokol\sgl_pop_pipeline()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3856)

Источник: [sokol_gl.h:876](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L876)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_pop_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L876)


<a id="method-capi_5107f3af15bbc6e2"></a>
## `sgl_push_matrix`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_push_matrix ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_push_matrix`](../image.lm2#L59568):**

```lm2
image\gpu\sokol\sgl_push_matrix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:4475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4475)

Источник: [sokol_gl.h:894](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L894)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_push_matrix](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L894)


<a id="method-capi_008136473ccbe664"></a>
## `sgl_push_pipeline`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_push_pipeline ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_push_pipeline`](../image.lm2#L59573):**

```lm2
image\gpu\sokol\sgl_push_pipeline()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3841)

Источник: [sokol_gl.h:875](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L875)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_push_pipeline](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L875)


<a id="method-capi_4faca2e3f5517be9"></a>
## `sgl_rad`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `deg` | `float` | Угол в градусах для преобразования в радианы. † |

**Тип результата LMX:** `float`.

```c
SOKOL_GL_API_DECL float sgl_rad ( float deg )
```

**Нативный результат:** `float`.

**Форма вызова [`sgl_rad`](../image.lm2#L57185):**

```lm2
image\gpu\sokol\sgl_rad(input_deg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3731)

Источник: [sokol_gl.h:834](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L834) · [sokol_gl.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L834)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_rad](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L834)


<a id="method-capi_b373d66068341da0"></a>
## `sgl_rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `angle_rad` | `float` | Угол вращения в радианах. † |
| `x` | `float` | Компонента x оси вращения. † |
| `y` | `float` | Компонента y оси вращения. † |
| `z` | `float` | Компонента z оси вращения. † |

```c
SOKOL_GL_API_DECL void sgl_rotate ( float angle_rad , float x , float y , float z )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_rotate`](../image.lm2#L57176):**

```lm2
image\gpu\sokol\sgl_rotate(input_angle_rad input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4405)

Источник: [sokol_gl.h:887](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L887) · [sokol_gl.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L887)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_rotate](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L887)


<a id="method-capi_f57fcb274e8f8044"></a>
## `sgl_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Коэффициент масштаба по оси x. † |
| `y` | `float` | Коэффициент масштаба по оси y. † |
| `z` | `float` | Коэффициент масштаба по оси z. † |

```c
SOKOL_GL_API_DECL void sgl_scale ( float x , float y , float z )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_scale`](../image.lm2#L57520):**

```lm2
image\gpu\sokol\sgl_scale(input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4415)

Источник: [sokol_gl.h:888](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L888) · [sokol_gl.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L888)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_scale](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L888)


<a id="method-capi_b35f951c7a46b327"></a>
## `sgl_scissor_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `w` | `int` | Ширина прямоугольной области рисования. † |
| `h` | `int` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_GL_API_DECL void sgl_scissor_rect ( int x , int y , int w , int h , bool origin_top_left )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_scissor_rect`](../image.lm2#L58107):**

```lm2
image\gpu\sokol\sgl_scissor_rect(input_x input_y input_w input_h input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3924)

Источник: [sokol_gl.h:865](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L865)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_scissor_rect](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L865)


<a id="method-capi_46622a81d022613b"></a>
## `sgl_scissor_rectf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `w` | `float` | Ширина прямоугольной области рисования. † |
| `h` | `float` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_GL_API_DECL void sgl_scissor_rectf ( float x , float y , float w , float h , bool origin_top_left )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_scissor_rectf`](../image.lm2#L57878):**

```lm2
image\gpu\sokol\sgl_scissor_rectf(input_x input_y input_w input_h input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3943)

Источник: [sokol_gl.h:866](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L866)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_scissor_rectf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L866)


<a id="method-capi_44240057f52ebd0d"></a>
## `sgl_set_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Графический контекст непосредственного режима и накопленное состояние рисования. † |

```c
SOKOL_GL_API_DECL void sgl_set_context ( sgl_context ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_set_context`](../image.lm2#L61694):**

```lm2
image\gpu\sokol\sgl_set_context(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3756)

Источник: [sokol_gl.h:842](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L842)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_set_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L842)


<a id="method-capi_a220f83c6ade6f9e"></a>
## `sgl_setup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `@const_sgl_desc_t` | Настройки непосредственного рисования и ограничения исходного контекста. † |

```c
SOKOL_GL_API_DECL void sgl_setup ( const sgl_desc_t * desc )
```

настройка/выключение/разное

**Нативный результат:** `void`.

**Форма вызова [`sgl_setup`](../image.lm2#L59960):**

```lm2
image\gpu\sokol\sgl_setup(input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3676)

Источник: [sokol_gl.h:831](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L831) · [sokol_gl.h:832](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L832) · [sokol_gl.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L832)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_setup](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L832)


<a id="method-capi_92e388445e1634fc"></a>
## `sgl_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_shutdown ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_shutdown`](../image.lm2#L59578):**

```lm2
image\gpu\sokol\sgl_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_gl.h:3690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3690)

Источник: [sokol_gl.h:833](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L833)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_shutdown](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L833)


<a id="method-capi_73998d482e47d47d"></a>
## `sgl_t2f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента или вектор текстурных координат. † |

```c
SOKOL_GL_API_DECL void sgl_t2f ( float u , float v )
```

эти function устанавливают только внутренний «текущий texcoord/цвет/размер точки» (действителен внутри или снаружи начала/конца)

**Нативный результат:** `void`.

**Форма вызова [`sgl_t2f`](../image.lm2#L57376):**

```lm2
image\gpu\sokol\sgl_t2f(input_u input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4117)

Источник: [sokol_gl.h:897](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L897) · [sokol_gl.h:898](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L898)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_t2f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L898)


<a id="method-capi_63736a25f4896659"></a>
## `sgl_texture`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tex_view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

```c
SOKOL_GL_API_DECL void sgl_texture ( sg_view tex_view , sg_sampler smp )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_texture`](../image.lm2#L58627):**

```lm2
image\gpu\sokol\sgl_texture(input_tex_view input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3967)

Источник: [sokol_gl.h:869](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L869)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L869)


<a id="method-capi_76b55558e06d95e2"></a>
## `sgl_translate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Смещение вдоль оси x. † |
| `y` | `float` | Смещение вдоль оси y. † |
| `z` | `float` | Смещение вдоль оси z. † |

```c
SOKOL_GL_API_DECL void sgl_translate ( float x , float y , float z )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_translate`](../image.lm2#L57527):**

```lm2
image\gpu\sokol\sgl_translate(input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4425)

Источник: [sokol_gl.h:889](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L889) · [sokol_gl.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L889)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_translate](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L889)


<a id="method-capi_ee0973f9dfade5ca"></a>
## `sgl_v2f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |

```c
SOKOL_GL_API_DECL void sgl_v2f ( float x , float y )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f`](../image.lm2#L57418):**

```lm2
image\gpu\sokol\sgl_v2f(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4160)

Источник: [sokol_gl.h:913](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L913) · [sokol_gl.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L913)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L913)


<a id="method-capi_ee9cf01bcb40fc07"></a>
## `sgl_v2f_c1i`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `rgba` | `uint32_t` | Упакованный цвет RGBA текущей или создаваемой вершины. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_c1i ( float x , float y , uint32_t rgba )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f_c1i`](../image.lm2#L58041):**

```lm2
image\gpu\sokol\sgl_v2f_c1i(input_x input_y input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4216)

Источник: [sokol_gl.h:921](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L921) · [sokol_gl.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L921)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f_c1i](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L921)


<a id="method-capi_7b3d96c9ab68e995"></a>
## `sgl_v2f_c3b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_c3b ( float x , float y , uint8_t r , uint8_t g , uint8_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f_c3b`](../image.lm2#L58058):**

```lm2
image\gpu\sokol\sgl_v2f_c3b(input_x input_y input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4195)

Источник: [sokol_gl.h:918](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L918) · [sokol_gl.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L918)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f_c3b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L918)


<a id="method-capi_8d045a13c4692322"></a>
## `sgl_v2f_c3f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_c3f ( float x , float y , float r , float g , float b )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f_c3f`](../image.lm2#L57434):**

```lm2
image\gpu\sokol\sgl_v2f_c3f(input_x input_y input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4188)

Источник: [sokol_gl.h:917](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L917) · [sokol_gl.h:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L917)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f_c3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L917)


<a id="method-capi_ab8d458d16e9d1bc"></a>
## `sgl_v2f_c4b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_c4b ( float x , float y , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f_c4b`](../image.lm2#L58077):**

```lm2
image\gpu\sokol\sgl_v2f_c4b(input_x input_y input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4209)

Источник: [sokol_gl.h:920](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L920) · [sokol_gl.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L920)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f_c4b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L920)


<a id="method-capi_abea34de80cda221"></a>
## `sgl_v2f_c4f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_c4f ( float x , float y , float r , float g , float b , float a )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f_c4f`](../image.lm2#L57452):**

```lm2
image\gpu\sokol\sgl_v2f_c4f(input_x input_y input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4202)

Источник: [sokol_gl.h:919](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L919) · [sokol_gl.h:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L919)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f_c4f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L919)


<a id="method-capi_b479e1e61293f51f"></a>
## `sgl_v2f_t2f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента или вектор текстурных координат. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f ( float x , float y , float u , float v )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f_t2f`](../image.lm2#L57466):**

```lm2
image\gpu\sokol\sgl_v2f_t2f(input_x input_y input_u input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4174)

Источник: [sokol_gl.h:915](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L915) · [sokol_gl.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L915)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f_t2f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L915)


<a id="method-capi_11d2ce12ede08557"></a>
## `sgl_v2f_t2f_c1i`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента или вектор текстурных координат. † |
| `rgba` | `uint32_t` | Упакованный цвет RGBA текущей или создаваемой вершины. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c1i ( float x , float y , float u , float v , uint32_t rgba )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f_t2f_c1i`](../image.lm2#L57929):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c1i(input_x input_y input_u input_v input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4286)

Источник: [sokol_gl.h:931](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L931) · [sokol_gl.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L931)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f_t2f_c1i](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L931)


<a id="method-capi_2fbd110cbb945a0b"></a>
## `sgl_v2f_t2f_c3b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c3b ( float x , float y , float u , float v , uint8_t r , uint8_t g , uint8_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f_t2f_c3b`](../image.lm2#L57950):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c3b(input_x input_y input_u input_v input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4265)

Источник: [sokol_gl.h:928](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L928) · [sokol_gl.h:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L928)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f_t2f_c3b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L928)


<a id="method-capi_583e272cf9f70dba"></a>
## `sgl_v2f_t2f_c3f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c3f ( float x , float y , float u , float v , float r , float g , float b )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f_t2f_c3f`](../image.lm2#L57486):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c3f(input_x input_y input_u input_v input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4258)

Источник: [sokol_gl.h:927](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L927) · [sokol_gl.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L927)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f_t2f_c3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L927)


<a id="method-capi_78cb902f46d32a3c"></a>
## `sgl_v2f_t2f_c4b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c4b ( float x , float y , float u , float v , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f_t2f_c4b`](../image.lm2#L57973):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c4b(input_x input_y input_u input_v input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4279)

Источник: [sokol_gl.h:930](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L930) · [sokol_gl.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L930)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f_t2f_c4b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L930)


<a id="method-capi_d331c9a0e1f74b92"></a>
## `sgl_v2f_t2f_c4f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c4f ( float x , float y , float u , float v , float r , float g , float b , float a )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v2f_t2f_c4f`](../image.lm2#L57508):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c4f(input_x input_y input_u input_v input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4272)

Источник: [sokol_gl.h:929](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L929) · [sokol_gl.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L929)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v2f_t2f_c4f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L929)


<a id="method-capi_df8294107bc0a349"></a>
## `sgl_v3f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |

```c
SOKOL_GL_API_DECL void sgl_v3f ( float x , float y , float z )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f`](../image.lm2#L57534):**

```lm2
image\gpu\sokol\sgl_v3f(input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4167)

Источник: [sokol_gl.h:914](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L914) · [sokol_gl.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L914)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L914)


<a id="method-capi_7c328b4e009137b6"></a>
## `sgl_v3f_c1i`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |
| `rgba` | `uint32_t` | Упакованный цвет RGBA текущей или создаваемой вершины. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_c1i ( float x , float y , float z , uint32_t rgba )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f_c1i`](../image.lm2#L57988):**

```lm2
image\gpu\sokol\sgl_v3f_c1i(input_x input_y input_z input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4251)

Источник: [sokol_gl.h:926](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L926) · [sokol_gl.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L926)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f_c1i](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L926)


<a id="method-capi_9151ab5016ca9ec6"></a>
## `sgl_v3f_c3b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_c3b ( float x , float y , float z , uint8_t r , uint8_t g , uint8_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f_c3b`](../image.lm2#L58007):**

```lm2
image\gpu\sokol\sgl_v3f_c3b(input_x input_y input_z input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4230)

Источник: [sokol_gl.h:923](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L923) · [sokol_gl.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L923)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f_c3b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L923)


<a id="method-capi_e23b7a6f6bb414dc"></a>
## `sgl_v3f_c3f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_c3f ( float x , float y , float z , float r , float g , float b )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f_c3f`](../image.lm2#L57552):**

```lm2
image\gpu\sokol\sgl_v3f_c3f(input_x input_y input_z input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4223)

Источник: [sokol_gl.h:922](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L922) · [sokol_gl.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L922)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f_c3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L922)


<a id="method-capi_4502c67976148b31"></a>
## `sgl_v3f_c4b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_c4b ( float x , float y , float z , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f_c4b`](../image.lm2#L58028):**

```lm2
image\gpu\sokol\sgl_v3f_c4b(input_x input_y input_z input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4244)

Источник: [sokol_gl.h:925](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L925) · [sokol_gl.h:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L925)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f_c4b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L925)


<a id="method-capi_83a049ad7a835517"></a>
## `sgl_v3f_c4f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_c4f ( float x , float y , float z , float r , float g , float b , float a )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f_c4f`](../image.lm2#L57572):**

```lm2
image\gpu\sokol\sgl_v3f_c4f(input_x input_y input_z input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4237)

Источник: [sokol_gl.h:924](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L924) · [sokol_gl.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L924)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f_c4f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L924)


<a id="method-capi_afb5342e99a5276d"></a>
## `sgl_v3f_t2f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента или вектор текстурных координат. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f ( float x , float y , float z , float u , float v )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f_t2f`](../image.lm2#L57588):**

```lm2
image\gpu\sokol\sgl_v3f_t2f(input_x input_y input_z input_u input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4181)

Источник: [sokol_gl.h:916](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L916) · [sokol_gl.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L916)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f_t2f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L916)


<a id="method-capi_a56160733d4fb787"></a>
## `sgl_v3f_t2f_c1i`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента или вектор текстурных координат. † |
| `rgba` | `uint32_t` | Упакованный цвет RGBA текущей или создаваемой вершины. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c1i ( float x , float y , float z , float u , float v , uint32_t rgba )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f_t2f_c1i`](../image.lm2#L57813):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c1i(input_x input_y input_z input_u input_v input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4321)

Источник: [sokol_gl.h:936](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L936) · [sokol_gl.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L936)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f_t2f_c1i](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L936)


<a id="method-capi_a103bb96d11440e5"></a>
## `sgl_v3f_t2f_c3b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c3b ( float x , float y , float z , float u , float v , uint8_t r , uint8_t g , uint8_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f_t2f_c3b`](../image.lm2#L57836):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c3b(input_x input_y input_z input_u input_v input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4300)

Источник: [sokol_gl.h:933](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L933) · [sokol_gl.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L933)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f_t2f_c3b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L933)


<a id="method-capi_91a8ec0d9f572b51"></a>
## `sgl_v3f_t2f_c3f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c3f ( float x , float y , float z , float u , float v , float r , float g , float b )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f_t2f_c3f`](../image.lm2#L57610):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c3f(input_x input_y input_z input_u input_v input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4293)

Источник: [sokol_gl.h:932](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L932) · [sokol_gl.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L932)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f_t2f_c3f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L932)


<a id="method-capi_d101696a3288d0a9"></a>
## `sgl_v3f_t2f_c4b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c4b ( float x , float y , float z , float u , float v , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f_t2f_c4b`](../image.lm2#L57861):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c4b(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4314)

Источник: [sokol_gl.h:935](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L935) · [sokol_gl.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L935)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f_t2f_c4b](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L935)


<a id="method-capi_d6c4bdebb1fcffcc"></a>
## `sgl_v3f_t2f_c4f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Координата вершины по оси x. † |
| `y` | `float` | Координата вершины по оси y. † |
| `z` | `float` | Координата вершины по оси z. † |
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c4f ( float x , float y , float z , float u , float v , float r , float g , float b , float a )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_v3f_t2f_c4f`](../image.lm2#L57634):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c4f(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:4307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4307)

Источник: [sokol_gl.h:934](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L934) · [sokol_gl.h:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L934)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_v3f_t2f_c4f](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L934)


<a id="method-capi_6d7c8c06e2cf9134"></a>
## `sgl_viewport`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `int` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `w` | `int` | Ширина прямоугольной области рисования. † |
| `h` | `int` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_GL_API_DECL void sgl_viewport ( int x , int y , int w , int h , bool origin_top_left )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_viewport`](../image.lm2#L58116):**

```lm2
image\gpu\sokol\sgl_viewport(input_x input_y input_w input_h input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3901)

Источник: [sokol_gl.h:863](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L863)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_viewport](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L863)


<a id="method-capi_ca2b1b2fbbae3085"></a>
## `sgl_viewportf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `w` | `float` | Ширина прямоугольной области рисования. † |
| `h` | `float` | Высота прямоугольной области рисования. † |
| `origin_top_left` | `native_bool` | Указывает, находится ли начало координат области вывода или отсечения в левом верхнем углу. † |

```c
SOKOL_GL_API_DECL void sgl_viewportf ( float x , float y , float w , float h , bool origin_top_left )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_viewportf`](../image.lm2#L57887):**

```lm2
image\gpu\sokol\sgl_viewportf(input_x input_y input_w input_h input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_gl.h:3920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3920)

Источник: [sokol_gl.h:864](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L864)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sgl_viewportf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L864)


<a id="method-capi_9220661c6864dfa0"></a>
## `sglue_environment`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_environment`.

```c
SOKOL_GLUE_API_DECL sg_environment sglue_environment ( void )
```

**Нативный результат:** `sg_environment`.

**Форма вызова [`sglue_environment`](../image.lm2#L59225):**

```lm2
image\gpu\sokol\sglue_environment()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_glue.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-159)

Источник: [sokol_glue.h:106](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_glue.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_fb0c132190f9fbc9"></a>
## `sglue_swapchain`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_swapchain`.

```c
SOKOL_GLUE_API_DECL sg_swapchain sglue_swapchain ( void )
```

**Нативный результат:** `sg_swapchain`.

**Форма вызова [`sglue_swapchain`](../image.lm2#L59297):**

```lm2
image\gpu\sokol\sglue_swapchain()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_glue.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-178)

Источник: [sokol_glue.h:107](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_glue.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ae8f8b92a0a336f2"></a>
## `slbx_letterbox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `int` | Доступная целевая ширина для содержимого с полями. † |
| `height` | `int` | Доступная целевая высота для содержимого с полями. † |
| `desc` | `@const_slbx_letterbox_desc` | Правила размещения с полями: пропорции содержимого, привязки, безопасные границы и масштабирование. † |

**Тип результата LMX:** `slbx_viewport`.

```c
SOKOL_LETTERBOX_API_DECL slbx_viewport slbx_letterbox ( int width , int height , const slbx_letterbox_desc * desc )
```

вычислить viewport для содержимого с фиксированным соотношением сторон 'letterboxing' во фреймбуфере с переменным соотношением сторон

**Нативный результат:** `slbx_viewport`.

**Форма вызова [`slbx_letterbox`](../image.lm2#L58156):**

```lm2
image\gpu\sokol\slbx_letterbox(input_width input_height input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_letterbox.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=ru#line-198)

Источник: [sokol_letterbox.h:173](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_letterbox.h#L173) · [sokol_letterbox.h:174](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_letterbox.h#L174) · [sokol_letterbox.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_letterbox.h#L174)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ccf8395681f46c77"></a>
## `slog_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `const_char_ptr` | Метка подсистемы сообщения журнала. † |
| `log_level` | `uint32_t` | Уровень серьёзности сообщения журнала. † |
| `log_item` | `uint32_t` | Идентификатор записи журнала, специфичный для подсистемы. † |
| `message` | `const_char_ptr` | Текст сообщения журнала. † |
| `line_nr` | `uint32_t` | Номер строки исходного кода, связанной с событием журнала. † |
| `filename` | `const_char_ptr` | Имя исходного файла, связанное с диагностическим сообщением журнала. † |
| `user_data` | `@` | Место пользовательского контекста, сохранённое в сигнатуре обработчика и не используемое этим журналом. † |

```c
SOKOL_LOG_API_DECL void slog_func ( const char * tag , uint32_t log_level , uint32_t log_item , const char * message , uint32_t line_nr , const char * filename , void * user_data )
```

Подключите эту function к элементу структуры logger.func при инициализации любого из заголовков sokol. Например, для sokol_audio.h это будет выглядеть так:

saudio_setup(&(saudio_desc){ .logger = { .func = slog_func } });

**Нативный результат:** `void`.

**Форма вызова [`slog_func`](../image.lm2#L57782):**

```lm2
image\gpu\sokol\slog_func(input_tag input_log_level input_log_item input_message input_line_nr input_filename input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_log.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=ru#line-252)

Источник: [sokol_log.h:124](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_log.h#L124) · [sokol_log.h:134](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_log.h#L134) · [sokol_log.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_log.h#L134) · [sokol_log.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_log.h#L252)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f062eb4c8d5d54b8"></a>
## `smemtrack_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Количество байтов, запрошенных у учитывающего выделения аллокатора. † |
| `user_data` | `@` | Место пользовательского контекста, сохранённое в сигнатуре обработчика и не используемое этой реализацией. † |

**Тип результата LMX:** `@`.

```c
SOKOL_MEMTRACK_API_DECL void * smemtrack_alloc ( size_t size , void * user_data )
```

**Нативный результат:** `void *`.

**Форма вызова [`smemtrack_alloc`](../image.lm2#L58662):**

```lm2
image\gpu\sokol\smemtrack_alloc(input_size input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_memtrack.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-136)

Источник: [sokol_memtrack.h:99](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_memtrack.h#L99) · [sokol_memtrack.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_memtrack.h#L99) · [sokol_memtrack.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_memtrack.h#L136)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bd3f3e121ed5bef6"></a>
## `smemtrack_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Освобождаемая память, ранее возвращённая учитывающим выделения аллокатором. † |
| `user_data` | `@` | Место пользовательского контекста, сохранённое в сигнатуре обработчика и не используемое этой реализацией. † |

```c
SOKOL_MEMTRACK_API_DECL void smemtrack_free ( void * ptr , void * user_data )
```

**Нативный результат:** `void`.

**Форма вызова [`smemtrack_free`](../image.lm2#L59594):**

```lm2
image\gpu\sokol\smemtrack_free(input_ptr input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_memtrack.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-152)

Источник: [sokol_memtrack.h:100](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_memtrack.h#L100) · [sokol_memtrack.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_memtrack.h#L100) · [sokol_memtrack.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_memtrack.h#L136)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_10e912279224607b"></a>
## `smemtrack_info`

### Аргументы

Без аргументов.

**Тип результата LMX:** `smemtrack_info_t`.

```c
SOKOL_MEMTRACK_API_DECL smemtrack_info_t smemtrack_info ( void )
```

**Нативный результат:** `smemtrack_info_t`.

**Форма вызова [`smemtrack_info`](../image.lm2#L59334):**

```lm2
image\gpu\sokol\smemtrack_info()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_memtrack.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-163)

Источник: [sokol_memtrack.h:98](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_memtrack.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_88f4db49a709e7eb"></a>
## `sokol_main`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `argc` | `int` | Количество аргументов командной строки приложения. † |
| `argv` | `char_ptr_array_parameter` | Массив строк аргументов командной строки приложения. † |

**Тип результата LMX:** `sapp_desc`.

```c
extern sapp_desc sokol_main ( int argc , char * argv [ ] )
```

это всего лишь заглушка, поэтому linker не жалуется

**Нативный результат:** `sapp_desc`.

**Форма вызова [`sokol_main`](../image.lm2#L58090):**

```lm2
image\gpu\sokol\sokol_main(input_argc input_argv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_app.h:14566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14566)

Источник: [sokol_app.h:14565](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L14565) · [sokol_app.h:2196](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2196) · [sokol_app.h:2196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_app.h#L2196)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol: sokol_main](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2196)


<a id="method-capi_b90bcb20ce8f55e8"></a>
## `sshape_box_sizes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tiles` | `uint32_t` | Количество разбиений вдоль плоскости или грани параллелепипеда. † |
| `vertex_size` | `size_t` | Размер одной выходной записи вершины в байтах. † |

**Тип результата LMX:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_box_sizes ( uint32_t tiles , size_t vertex_size )
```

**Нативный результат:** `sshape_sizes_t`.

**Форма вызова [`sshape_box_sizes`](../image.lm2#L58674):**

```lm2
image\gpu\sokol\sshape_box_sizes(input_tiles input_vertex_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-961)

Источник: [sokol_shape.h:541](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L541) · [sokol_shape.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L541)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bb138bfb06eac307"></a>
## `sshape_build_box`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |
| `params` | `@const_sshape_box_t` | Настройки фигуры, задающие размеры и разбиение параллелепипеда, цвета и преобразование. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_box ( sshape_state_t * state , const sshape_box_t * params )
```

**Нативный результат:** `void`.

**Форма вызова [`sshape_build_box`](../image.lm2#L58211):**

```lm2
image\gpu\sokol\sshape_build_box(input_state input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1068)

Источник: [sokol_shape.h:531](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L531) · [sokol_shape.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L531)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2f3dfa252e28cfa1"></a>
## `sshape_build_cylinder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |
| `params` | `@const_sshape_cylinder_t` | Настройки фигуры, задающие радиус, высоту и разбиение цилиндра, цвета и преобразование. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_cylinder ( sshape_state_t * state , const sshape_cylinder_t * params )
```

**Нативный результат:** `void`.

**Форма вызова [`sshape_build_cylinder`](../image.lm2#L58222):**

```lm2
image\gpu\sokol\sshape_build_cylinder(input_state input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1297)

Источник: [sokol_shape.h:533](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L533) · [sokol_shape.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L533)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_88f769846cb783ff"></a>
## `sshape_build_plane`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |
| `params` | `@const_sshape_plane_t` | Настройки фигуры, задающие размеры и разбиение плоскости, цвета и преобразование. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_plane ( sshape_state_t * state , const sshape_plane_t * params )
```

function построения фигур

**Нативный результат:** `void`.

**Форма вызова [`sshape_build_plane`](../image.lm2#L58234):**

```lm2
image\gpu\sokol\sshape_build_plane(input_state input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1021)

Источник: [sokol_shape.h:529](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L529) · [sokol_shape.h:530](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L530) · [sokol_shape.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L530)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d7ef51bc1e0c4333"></a>
## `sshape_build_sphere`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |
| `params` | `@const_sshape_sphere_t` | Настройки фигуры, задающие радиус и разбиение сферы, цвета и преобразование. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_sphere ( sshape_state_t * state , const sshape_sphere_t * params )
```

**Нативный результат:** `void`.

**Форма вызова [`sshape_build_sphere`](../image.lm2#L58245):**

```lm2
image\gpu\sokol\sshape_build_sphere(input_state input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1182)

Источник: [sokol_shape.h:532](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L532) · [sokol_shape.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L532)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b5ece30fe812487b"></a>
## `sshape_build_torus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |
| `params` | `@const_sshape_torus_t` | Настройки фигуры, задающие радиусы и разбиение тора, цвета и преобразование. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_torus ( sshape_state_t * state , const sshape_torus_t * params )
```

**Нативный результат:** `void`.

**Форма вызова [`sshape_build_torus`](../image.lm2#L58256):**

```lm2
image\gpu\sokol\sshape_build_torus(input_state input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1388)

Источник: [sokol_shape.h:534](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L534) · [sokol_shape.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L534)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b86514e8d10be983"></a>
## `sshape_color_3b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

**Тип результата LMX:** `uint32_t`.

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_3b ( uint8_t r , uint8_t g , uint8_t b )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`sshape_color_3b`](../image.lm2#L61879):**

```lm2
image\gpu\sokol\sshape_color_3b(input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-925)

Источник: [sokol_shape.h:560](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L560)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2ae104dc3333aff7"></a>
## `sshape_color_3f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

**Тип результата LMX:** `uint32_t`.

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_3f ( float r , float g , float b )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`sshape_color_3f`](../image.lm2#L57299):**

```lm2
image\gpu\sokol\sshape_color_3f(input_r input_g input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-917)

Источник: [sokol_shape.h:558](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L558)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_cc5b69f5e5efd334"></a>
## `sshape_color_4b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

**Тип результата LMX:** `uint32_t`.

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`sshape_color_4b`](../image.lm2#L61937):**

```lm2
image\gpu\sokol\sshape_color_4b(input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-921)

Источник: [sokol_shape.h:559](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L559)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e44a5a10b236f44b"></a>
## `sshape_color_4f`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |
| `a` | `float` | Компонента цвета или упакованное значение цвета для рисования. † |

**Тип результата LMX:** `uint32_t`.

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_4f ( float r , float g , float b , float a )
```

вспомогательные function для создания упакованного значения цвета из чисел с плавающей запятой или byte

**Нативный результат:** `uint32_t`.

**Форма вызова [`sshape_color_4f`](../image.lm2#L57334):**

```lm2
image\gpu\sokol\sshape_color_4f(input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-913)

Источник: [sokol_shape.h:556](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L556) · [sokol_shape.h:557](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_20d4510bb5648212"></a>
## `sshape_color_vertex_attr_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_color_vertex_attr_state ( const sshape_state_t * state )
```

**Нативный результат:** `sg_vertex_attr_state`.

**Форма вызова [`sshape_color_vertex_attr_state`](../image.lm2#L59995):**

```lm2
image\gpu\sokol\sshape_color_vertex_attr_state(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1520)

Источник: [sokol_shape.h:554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L554)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_57840825797312bf"></a>
## `sshape_cylinder_sizes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `slices` | `uint32_t` | Количество угловых разбиений вокруг фигуры. † |
| `stacks` | `uint32_t` | Количество разбиений по высоте или широте фигуры. † |
| `vertex_size` | `size_t` | Размер одной выходной записи вершины в байтах. † |

**Тип результата LMX:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_cylinder_sizes ( uint32_t slices , uint32_t stacks , size_t vertex_size )
```

**Нативный результат:** `sshape_sizes_t`.

**Форма вызова [`sshape_cylinder_sizes`](../image.lm2#L58708):**

```lm2
image\gpu\sokol\sshape_cylinder_sizes(input_slices input_stacks input_vertex_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-983)

Источник: [sokol_shape.h:543](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L543) · [sokol_shape.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L543)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e8fe70b4048cad60"></a>
## `sshape_element_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sshape_element_range_t`.

```c
SOKOL_SHAPE_API_DECL sshape_element_range_t sshape_element_range ( const sshape_state_t * state )
```

извлечь структуры desc sokol-gfx и диапазоны примитивов из состояния сборки

**Нативный результат:** `sshape_element_range_t`.

**Форма вызова [`sshape_element_range`](../image.lm2#L60029):**

```lm2
image\gpu\sokol\sshape_element_range(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1472)

Источник: [sokol_shape.h:546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L546) · [sokol_shape.h:547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L547)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_10ddf5641d41d16f"></a>
## `sshape_index_buffer_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_buffer_desc`.

```c
SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_index_buffer_desc ( const sshape_state_t * state )
```

**Нативный результат:** `sg_buffer_desc`.

**Форма вызова [`sshape_index_buffer_desc`](../image.lm2#L59981):**

```lm2
image\gpu\sokol\sshape_index_buffer_desc(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1461)

Источник: [sokol_shape.h:549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L549)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_33b57831e88b8c83"></a>
## `sshape_mat4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Шестнадцать элементов матрицы, преобразуемых в матричное представление библиотеки фигур. † |

**Тип результата LMX:** `sshape_mat4_t`.

```c
SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4 ( const float m [ 16 ] )
```

function адаптера для заполнения матричной структуры из универсального float[16] array

**Нативный результат:** `sshape_mat4_t`.

**Форма вызова [`sshape_mat4`](../image.lm2#L56703):**

```lm2
image\gpu\sokol\sshape_mat4(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-929)

Источник: [sokol_shape.h:562](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L562) · [sokol_shape.h:563](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L563) · [sokol_shape.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L563)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_06a982e736453aa7"></a>
## `sshape_mat4_transpose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const_float_array_16_parameter` | Шестнадцать элементов матрицы, преобразуемых в матричное представление библиотеки фигур. † |

**Тип результата LMX:** `sshape_mat4_t`.

```c
SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4_transpose ( const float m [ 16 ] )
```

**Нативный результат:** `sshape_mat4_t`.

**Форма вызова [`sshape_mat4_transpose`](../image.lm2#L56708):**

```lm2
image\gpu\sokol\sshape_mat4_transpose(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-935)

Источник: [sokol_shape.h:564](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L564) · [sokol_shape.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L564)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_407b8db760dc964e"></a>
## `sshape_normal_vertex_attr_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_normal_vertex_attr_state ( const sshape_state_t * state )
```

**Нативный результат:** `sg_vertex_attr_state`.

**Форма вызова [`sshape_normal_vertex_attr_state`](../image.lm2#L60000):**

```lm2
image\gpu\sokol\sshape_normal_vertex_attr_state(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1500)

Источник: [sokol_shape.h:552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L552)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_54817bff2d3a6f29"></a>
## `sshape_plane_sizes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tiles` | `uint32_t` | Количество разбиений вдоль плоскости или грани параллелепипеда. † |
| `vertex_size` | `size_t` | Размер одной выходной записи вершины в байтах. † |

**Тип результата LMX:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_plane_sizes ( uint32_t tiles , size_t vertex_size )
```

запросить требуемые размеры buffer vertex и index в byte

**Нативный результат:** `sshape_sizes_t`.

**Форма вызова [`sshape_plane_sizes`](../image.lm2#L58681):**

```lm2
image\gpu\sokol\sshape_plane_sizes(input_tiles input_vertex_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-950)

Источник: [sokol_shape.h:539](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L539) · [sokol_shape.h:540](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L540) · [sokol_shape.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L540)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_861820bd17512a5b"></a>
## `sshape_position_vertex_attr_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_position_vertex_attr_state ( const sshape_state_t * state )
```

**Нативный результат:** `sg_vertex_attr_state`.

**Форма вызова [`sshape_position_vertex_attr_state`](../image.lm2#L60005):**

```lm2
image\gpu\sokol\sshape_position_vertex_attr_state(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1492)

Источник: [sokol_shape.h:551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L551)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e2a9c9a18b8afa52"></a>
## `sshape_sphere_sizes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `slices` | `uint32_t` | Количество угловых разбиений вокруг фигуры. † |
| `stacks` | `uint32_t` | Количество разбиений по высоте или широте фигуры. † |
| `vertex_size` | `size_t` | Размер одной выходной записи вершины в байтах. † |

**Тип результата LMX:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_sphere_sizes ( uint32_t slices , uint32_t stacks , size_t vertex_size )
```

**Нативный результат:** `sshape_sizes_t`.

**Форма вызова [`sshape_sphere_sizes`](../image.lm2#L58715):**

```lm2
image\gpu\sokol\sshape_sphere_sizes(input_slices input_stacks input_vertex_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-972)

Источник: [sokol_shape.h:542](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L542) · [sokol_shape.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L542)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_02bef11f0222fa28"></a>
## `sshape_texcoord_vertex_attr_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_texcoord_vertex_attr_state ( const sshape_state_t * state )
```

**Нативный результат:** `sg_vertex_attr_state`.

**Форма вызова [`sshape_texcoord_vertex_attr_state`](../image.lm2#L60010):**

```lm2
image\gpu\sokol\sshape_texcoord_vertex_attr_state(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1510)

Источник: [sokol_shape.h:553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L553)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5499efa6c64e373b"></a>
## `sshape_torus_sizes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sides` | `uint32_t` | Количество разбиений вокруг трубки тора. † |
| `rings` | `uint32_t` | Количество разбиений вокруг центрального кольца тора. † |
| `vertex_size` | `size_t` | Размер одной выходной записи вершины в байтах. † |

**Тип результата LMX:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_torus_sizes ( uint32_t sides , uint32_t rings , size_t vertex_size )
```

**Нативный результат:** `sshape_sizes_t`.

**Форма вызова [`sshape_torus_sizes`](../image.lm2#L58695):**

```lm2
image\gpu\sokol\sshape_torus_sizes(input_sides input_rings input_vertex_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-994)

Источник: [sokol_shape.h:544](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L544) · [sokol_shape.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L544)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a106733f86649417"></a>
## `sshape_vertex_buffer_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_buffer_desc`.

```c
SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_vertex_buffer_desc ( const sshape_state_t * state )
```

**Нативный результат:** `sg_buffer_desc`.

**Форма вызова [`sshape_vertex_buffer_desc`](../image.lm2#L59986):**

```lm2
image\gpu\sokol\sshape_vertex_buffer_desc(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1450)

Источник: [sokol_shape.h:548](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L548)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_021e4618d078fe8c"></a>
## `sshape_vertex_buffer_layout_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@const_sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_vertex_buffer_layout_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_buffer_layout_state sshape_vertex_buffer_layout_state ( const sshape_state_t * state )
```

**Нативный результат:** `sg_vertex_buffer_layout_state`.

**Форма вызова [`sshape_vertex_buffer_layout_state`](../image.lm2#L60019):**

```lm2
image\gpu\sokol\sshape_vertex_buffer_layout_state(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1485)

Источник: [sokol_shape.h:550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L550)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a85b158b48f1748e"></a>
## `sshape_vertex_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `components` | `@const_sshape_optional_components_t` | Необязательные компоненты, включаемые в каждую создаваемую запись вершины. † |

**Тип результата LMX:** `size_t`.

```c
SOKOL_SHAPE_API_DECL size_t sshape_vertex_size ( const sshape_optional_components_t * components )
```

вычислить размер vertex с учетом необязательных компонентов

**Нативный результат:** `size_t`.

**Форма вызова [`sshape_vertex_size`](../image.lm2#L59971):**

```lm2
image\gpu\sokol\sshape_vertex_size(input_components)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_shape.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-945)

Источник: [sokol_shape.h:536](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L536) · [sokol_shape.h:537](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L537) · [sokol_shape.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L537)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_92a4a1aa930f5163"></a>
## `stm_diff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_ticks` | `uint64_t` | Более поздняя временная отметка в тактах часов. † |
| `old_ticks` | `uint64_t` | Более ранняя временная отметка в тактах часов. † |

**Тип результата LMX:** `uint64_t`.

```c
SOKOL_TIME_API_DECL uint64_t stm_diff ( uint64_t new_ticks , uint64_t old_ticks )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`stm_diff`](../image.lm2#L61832):**

```lm2
image\gpu\sokol\stm_diff(input_new_ticks input_old_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_time.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-250)

Источник: [sokol_time.h:130](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L130) · [sokol_time.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L130)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_766ba63b960c2ded"></a>
## `stm_laptime`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `last_time` | `@uint64_t` | Предыдущая временная отметка, обновляемая текущей после измерения интервала. † |

**Тип результата LMX:** `uint64_t`.

```c
SOKOL_TIME_API_DECL uint64_t stm_laptime ( uint64_t * last_time )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`stm_laptime`](../image.lm2#L60039):**

```lm2
image\gpu\sokol\stm_laptime(input_last_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_time.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-263)

Источник: [sokol_time.h:132](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L132) · [sokol_time.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L132)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_eccd8e7cba61f777"></a>
## `stm_ms`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ticks` | `uint64_t` | Прошедшие такты часов для преобразования в запрошенные единицы времени. † |

**Тип результата LMX:** `double`.

```c
SOKOL_TIME_API_DECL double stm_ms ( uint64_t ticks )
```

**Нативный результат:** `double`.

**Форма вызова [`stm_ms`](../image.lm2#L61850):**

```lm2
image\gpu\sokol\stm_ms(input_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_time.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-307)

Источник: [sokol_time.h:135](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L135) · [sokol_time.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L135)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_c8173e9ca0ee1262"></a>
## `stm_now`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint64_t`.

```c
SOKOL_TIME_API_DECL uint64_t stm_now ( void )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`stm_now`](../image.lm2#L59348):**

```lm2
image\gpu\sokol\stm_now()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_time.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-229)

Источник: [sokol_time.h:129](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9a4884222a1a3e19"></a>
## `stm_ns`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ticks` | `uint64_t` | Прошедшие такты часов для преобразования в запрошенные единицы времени. † |

**Тип результата LMX:** `double`.

```c
SOKOL_TIME_API_DECL double stm_ns ( uint64_t ticks )
```

**Нативный результат:** `double`.

**Форма вызова [`stm_ns`](../image.lm2#L61855):**

```lm2
image\gpu\sokol\stm_ns(input_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_time.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-315)

Источник: [sokol_time.h:137](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L137) · [sokol_time.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L137)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9f09852af8c33a50"></a>
## `stm_round_to_common_refresh_rate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `frame_ticks` | `uint64_t` | Длительность кадра в тактах для округления к распространённому интервалу обновления экрана. † |

**Тип результата LMX:** `uint64_t`.

```c
SOKOL_TIME_API_DECL uint64_t stm_round_to_common_refresh_rate ( uint64_t frame_ticks )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`stm_round_to_common_refresh_rate`](../image.lm2#L61821):**

```lm2
image\gpu\sokol\stm_round_to_common_refresh_rate(input_frame_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_time.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-289)

Источник: [sokol_time.h:133](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L133) · [sokol_time.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_73339a629a394836"></a>
## `stm_sec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ticks` | `uint64_t` | Прошедшие такты часов для преобразования в запрошенные единицы времени. † |

**Тип результата LMX:** `double`.

```c
SOKOL_TIME_API_DECL double stm_sec ( uint64_t ticks )
```

**Нативный результат:** `double`.

**Форма вызова [`stm_sec`](../image.lm2#L61860):**

```lm2
image\gpu\sokol\stm_sec(input_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_time.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-303)

Источник: [sokol_time.h:134](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L134) · [sokol_time.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L134)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b78c514d2e08d6aa"></a>
## `stm_setup`

### Аргументы

Без аргументов.

```c
SOKOL_TIME_API_DECL void stm_setup ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`stm_setup`](../image.lm2#L59583):**

```lm2
image\gpu\sokol\stm_setup()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [sokol_time.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-211)

Источник: [sokol_time.h:128](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_aa3bf4e26801c1a4"></a>
## `stm_since`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start_ticks` | `uint64_t` | Начальная временная отметка в тактах часов для измерения прошедшего времени. † |

**Тип результата LMX:** `uint64_t`.

```c
SOKOL_TIME_API_DECL uint64_t stm_since ( uint64_t start_ticks )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`stm_since`](../image.lm2#L61841):**

```lm2
image\gpu\sokol\stm_since(input_start_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_time.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-259)

Источник: [sokol_time.h:131](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L131) · [sokol_time.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L131)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e89aa00c0473c88d"></a>
## `stm_us`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ticks` | `uint64_t` | Прошедшие такты часов для преобразования в запрошенные единицы времени. † |

**Тип результата LMX:** `double`.

```c
SOKOL_TIME_API_DECL double stm_us ( uint64_t ticks )
```

**Нативный результат:** `double`.

**Форма вызова [`stm_us`](../image.lm2#L61865):**

```lm2
image\gpu\sokol\stm_us(input_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sokol_time.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-311)

Источник: [sokol_time.h:136](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L136) · [sokol_time.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L136)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)
