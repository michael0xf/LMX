# graphics:sokol — справка по методам

Закреплённая версия исходников: `09558a100857`. Лицензия: zlib.

<a id="example"></a>
## Пример на LMX · `sargs_num_args`

Настроим разбор командной строки Sokol для программы с двумя параметрами `alpha=1` и `beta=2`.

```lm2
OptionCount:
    return: int
    run:
        return: image\gpu\sokol\sargs_num_args()
```

Получим 2. Имя самой программы в число параметров не входит.

[`sargs_num_args`](#method-capi_e48bd3f1f2923583)

## Практические примеры

- [Разобрать параметры запуска без графического окна](#scenario-more_systems_sokol_arguments)

## Примеры вызовов

[`sapp_frame_duration`](#worked-capi_a6411ebad487be8d) · [`sapp_gl_is_gles`](#worked-capi_e07b2847eda459da) · [`sapp_heightf`](#worked-capi_92c9b5f64733519e) · [`sapp_html5_get_dropped_file_size`](#worked-capi_083771a9cc950cc0)

[`sapp_show_mouse`](#worked-capi_84398679bc19841f) · [`sapp_widthf`](#worked-capi_f96bdd372983d3d9) · [`sapp_win32_get_hwnd`](#worked-capi_25d842952495a37f) · [`sapp_x11_get_window`](#worked-capi_e2b0c3a3732168e4)

[`sargs_isvalid`](#worked-capi_222b6bf6e6ff7fc2) · [`scb_reset`](#worked-capi_f70805c15cb5d53d) · [`scb_submit`](#worked-capi_9473501d55c3ffb2) · [`sdtx_get_cleared_fmt_buffer`](#worked-capi_f5daf4dc9ed8cedf)

[`sfb_make_framebuffer`](#worked-capi_4bb429fb25b09e58) · [`sfb_resize`](#worked-capi_52e8da7ad0fd667e) · [`sfetch_handle_valid`](#worked-capi_a423a31cacd78c04) · [`sg_add_commit_listener`](#worked-capi_b1cea3acbd560b9f)

[`sg_dispatch_indirect`](#worked-capi_a79e48141c6eb60e) · [`sg_draw_indirect`](#worked-capi_9224b9376933d079) · [`sg_install_trace_hooks`](#worked-capi_fc707a7d40365aa3) · [`sg_isvalid`](#worked-capi_5ba9f62d7d2ec7ef)

[`sg_make_color_1i`](#worked-capi_847faeaf4c70010c) · [`sg_make_image`](#worked-capi_cce7d56c35ad349b) · [`sg_make_shader`](#worked-capi_85ba67e1db2b469a) · [`sg_query_buffer_size`](#worked-capi_5c8f02a8b41b6479)

[`sg_remove_commit_listener`](#worked-capi_31aaf36b0a60203d) · [`sg_seal_image`](#worked-capi_1f2fd7aa907fe1c5) · [`sg_stats_enabled`](#worked-capi_51fd64087da44d49) · [`sg_wgpu_queue`](#worked-capi_c0bac260a452ffbb)

[`sg_write_buffer_transient`](#worked-capi_e4308525245de0b6) · [`sgl_c1i`](#worked-capi_f47f52aeae8533b4) · [`sgl_deg`](#worked-capi_1b1e43f67d853d6d) · [`sgl_make_context`](#worked-capi_2424232952d893dd)

[`sgl_make_pipeline`](#worked-capi_4e0c25d81ab4eef2) · [`sgl_matrix_mode_texture`](#worked-capi_fe1209c2f68adfdf) · [`sgl_num_vertices`](#worked-capi_1f329286b6de9c34) · [`sgl_point_size`](#worked-capi_ef167be65ddc6c34)

[`sgl_t2f`](#worked-capi_73998d482e47d47d) · [`sgl_texture`](#worked-capi_63736a25f4896659) · [`sgl_v2f`](#worked-capi_ee0973f9dfade5ca) · [`smemtrack_info`](#worked-capi_10e912279224607b)

[`sokol_main`](#worked-capi_88f4db49a709e7eb) · [`sshape_vertex_size`](#worked-capi_a85b158b48f1748e) · [`stm_round_to_common_refresh_rate`](#worked-capi_9f09852af8c33a50)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_d8a3397a06caea26"></a>
## `lmx_sokol_compiled_backend`

Скомпилированный API, доступный для запроса до того, как хост создаст context/устройство. Вместо этого восходящий sg_query_backend() описывает инициализированное состояние sg_setup.

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_backend`.

```c
sg_backend lmx_sokol_compiled_backend ( void )
```

**Нативный результат:** `sg_backend`.

**Форма вызова [`lmx_sokol_compiled_backend`](../image.lm2#L58400):**

```lm2
image\gpu\sokol\lmx_sokol_compiled_backend()
```

**Реализация C:** [sokol_renderer.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Fsrc%2Fsokol_renderer.c&lang=ru#line-9)

Источник: [lmx_sokol_backend.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=ru#line-7) · [Адаптер LMX: image.lm2:58393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58393) · [lmx_sokol_backend.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=ru#line-9) · [Адаптер LMX: image.lm2:58393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58393)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ea5fcb05c0ab645d"></a>
## `sapp_acquire_swapchain`

получить информацию о цепочке обмена для следующего прохода рендеринга цепочки обмена, вызывать ровно один раз за frame

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_swapchain`.

```c
SOKOL_APP_API_DECL sapp_swapchain sapp_acquire_swapchain ( void )
```

**Нативный результат:** `sapp_swapchain`.

**Форма вызова [`sapp_acquire_swapchain`](../image.lm2#L58325):**

```lm2
image\gpu\sokol\sapp_acquire_swapchain()
```

**Реализация в заголовке:** [sokol_app.h:15066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15066) · [Адаптер LMX: image.lm2:58319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58319)

Источник: [sokol_app.h:2200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2200) · [Адаптер LMX: image.lm2:58319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58319) · [sokol_app.h:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2201) · [Адаптер LMX: image.lm2:58319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58319)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2201 (sokol: sapp_acquire_swapchain)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2201) · [Адаптер LMX: image.lm2:58319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58319)


<a id="method-capi_0dc38fbfb164aaeb"></a>
## `sapp_android_get_native_activity`

Android: получить собственный handle активности

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_android_get_native_activity ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_android_get_native_activity`](../image.lm2#L57974):**

```lm2
image\gpu\sokol\sapp_android_get_native_activity()
```

**Реализация в заголовке:** [sokol_app.h:15221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15221) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_app.h:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2316) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2317) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2317 (sokol: sapp_android_get_native_activity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2317) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_1caa34253c77e7de"></a>
## `sapp_android_get_native_window`

Android: получить собственный window handle

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_android_get_native_window ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_android_get_native_window`](../image.lm2#L57980):**

```lm2
image\gpu\sokol\sapp_android_get_native_window()
```

**Реализация в заголовке:** [sokol_app.h:15231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15231) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_app.h:2318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2318) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2319) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2319 (sokol: sapp_android_get_native_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2319) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_4280226fe6e1f2d1"></a>
## `sapp_bind_mouse_cursor_image`

свяжите собственное изображение курсора мыши с записью перечисления sapp_mouse_cursor

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Слот курсора мыши, выбранный значением sapp_mouse_cursor. † |
| `desc` | `const: @sapp_image_desc` | Размеры изображения, данные пикселей и активная точка пользовательского курсора. † |

**Тип результата LMX:** `sapp_mouse_cursor`.

```c
SOKOL_APP_API_DECL sapp_mouse_cursor sapp_bind_mouse_cursor_image ( sapp_mouse_cursor cursor , const sapp_image_desc * desc )
```

**Нативный результат:** `sapp_mouse_cursor`.

**Форма вызова [`sapp_bind_mouse_cursor_image`](../image.lm2#L57474):**

```lm2
image\gpu\sokol\sapp_bind_mouse_cursor_image(input_cursor input_desc)
```

**Реализация в заголовке:** [sokol_app.h:14823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14823) · [Адаптер LMX: image.lm2:57466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57466)

Источник: [sokol_app.h:2243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2243) · [Адаптер LMX: image.lm2:57466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57466) · [sokol_app.h:2244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2244) · [Адаптер LMX: image.lm2:57466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57466) · [sokol_app.h:2244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2244) · [Адаптер LMX: image.lm2:57466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57466)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2244 (sokol: sapp_bind_mouse_cursor_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2244) · [Адаптер LMX: image.lm2:57466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57466)


<a id="method-capi_20d3718a1efdda46"></a>
## `sapp_cancel_quit`

отменить ожидающий выход (когда получен SAPP_EVENTTYPE_QUIT_REQUESTED)

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_cancel_quit ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_cancel_quit`](../image.lm2#L58562):**

```lm2
image\gpu\sokol\sapp_cancel_quit()
```

**Реализация в заголовке:** [sokol_app.h:14882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14882) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_app.h:2253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2253) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_app.h:2254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2254) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2254 (sokol: sapp_cancel_quit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2254) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_c82c74ae38032841"></a>
## `sapp_color_format`

получить format пикселей цветового framebuffer по умолчанию

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_pixel_format`.

```c
SOKOL_APP_API_DECL sapp_pixel_format sapp_color_format ( void )
```

**Нативный результат:** `sapp_pixel_format`.

**Форма вызова [`sapp_color_format`](../image.lm2#L58310):**

```lm2
image\gpu\sokol\sapp_color_format()
```

**Реализация в заголовке:** [sokol_app.h:14632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14632) · [Адаптер LMX: image.lm2:58304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58304)

Источник: [sokol_app.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2213) · [Адаптер LMX: image.lm2:58304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58304) · [sokol_app.h:2214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2214) · [Адаптер LMX: image.lm2:58304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58304)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2214 (sokol: sapp_color_format)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2214) · [Адаптер LMX: image.lm2:58304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58304)


<a id="method-capi_80674dcc4a1400e8"></a>
## `sapp_consume_event`

вызвать callback внутреннего события, чтобы использовать текущее событие (не пересылать на платформу)

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_consume_event ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_consume_event`](../image.lm2#L58568):**

```lm2
image\gpu\sokol\sapp_consume_event()
```

**Реализация в заголовке:** [sokol_app.h:14890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14890) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_app.h:2257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2257) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_app.h:2258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2258) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2258 (sokol: sapp_consume_event)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2258) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_56db0f47188acfa0"></a>
## `sapp_d3d11_get_swap_chain`

D3D11: получить pointer на object IDXGISwapChain.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_d3d11_get_swap_chain ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_d3d11_get_swap_chain`](../image.lm2#L57986):**

```lm2
image\gpu\sokol\sapp_d3d11_get_swap_chain()
```

**Реализация в заголовке:** [sokol_app.h:15161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15161) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_app.h:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2298) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2299) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2299 (sokol: sapp_d3d11_get_swap_chain)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2299) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_fa045acd9bd93e4f"></a>
## `sapp_depth_format`

получить format пикселей глубины framebuffer по умолчанию

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_pixel_format`.

```c
SOKOL_APP_API_DECL sapp_pixel_format sapp_depth_format ( void )
```

**Нативный результат:** `sapp_pixel_format`.

**Форма вызова [`sapp_depth_format`](../image.lm2#L58316):**

```lm2
image\gpu\sokol\sapp_depth_format()
```

**Реализация в заголовке:** [sokol_app.h:14701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14701) · [Адаптер LMX: image.lm2:58304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58304)

Источник: [sokol_app.h:2215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2215) · [Адаптер LMX: image.lm2:58304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58304) · [sokol_app.h:2216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2216) · [Адаптер LMX: image.lm2:58304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58304)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2216 (sokol: sapp_depth_format)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2216) · [Адаптер LMX: image.lm2:58304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58304)


<a id="method-capi_9080c6cabed50b03"></a>
## `sapp_dpi_scale`

возвращает коэффициент масштабирования dpi (пиксели окна в пиксели framebuffer)

### Аргументы

Без аргументов.

**Тип результата LMX:** `float`.

```c
SOKOL_APP_API_DECL float sapp_dpi_scale ( void )
```

**Нативный результат:** `float`.

**Форма вызова [`sapp_dpi_scale`](../image.lm2#L58118):**

```lm2
image\gpu\sokol\sapp_dpi_scale()
```

**Реализация в заголовке:** [sokol_app.h:14713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14713) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)

Источник: [sokol_app.h:2221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2221) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112) · [sokol_app.h:2222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2222) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2222 (sokol: sapp_dpi_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2222) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)


<a id="method-capi_88a795716111079c"></a>
## `sapp_egl_get_context`

EGL: получить object EGLContext

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_egl_get_context ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_egl_get_context`](../image.lm2#L57992):**

```lm2
image\gpu\sokol\sapp_egl_get_context()
```

**Реализация в заголовке:** [sokol_app.h:14728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14728) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_app.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2283) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2284) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2284 (sokol: sapp_egl_get_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2284) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_2e1b6fe12d0bd646"></a>
## `sapp_egl_get_display`

EGL: получить object EGLDisplay

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_egl_get_display ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_egl_get_display`](../image.lm2#L57998):**

```lm2
image\gpu\sokol\sapp_egl_get_display()
```

**Реализация в заголовке:** [sokol_app.h:14717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14717) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_app.h:2281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2281) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2282) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2282 (sokol: sapp_egl_get_display)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2282) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_8f6d09523ef35872"></a>
## `sapp_frame_count`

получить текущий счетчик frame (для сравнения с sapp_event.frame_count)

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint64_t`.

```c
SOKOL_APP_API_DECL uint64_t sapp_frame_count ( void )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`sapp_frame_count`](../image.lm2#L58549):**

```lm2
image\gpu\sokol\sapp_frame_count()
```

**Реализация в заголовке:** [sokol_app.h:14591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14591) · [Адаптер LMX: image.lm2:58543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58543)

Источник: [sokol_app.h:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2259) · [Адаптер LMX: image.lm2:58543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58543) · [sokol_app.h:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2260) · [Адаптер LMX: image.lm2:58543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58543)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2260 (sokol: sapp_frame_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2260) · [Адаптер LMX: image.lm2:58543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58543)


<a id="method-capi_a6411ebad487be8d"></a>
## `sapp_frame_duration`

получить усредненную/сглаженную длительность frame в секундах

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
SOKOL_APP_API_DECL double sapp_frame_duration ( void )
```

**Нативный результат:** `double`.

**Форма вызова [`sapp_frame_duration`](../image.lm2#L58103):**

```lm2
image\gpu\sokol\sapp_frame_duration()
```

<a id="worked-capi_a6411ebad487be8d"></a>
**Пример на LMX · `sapp_frame_duration`**

Переведём среднюю длительность кадра из секунд в миллисекунды.

```lm2
double: seconds := image\gpu\sokol\sapp_frame_duration()
double: milliseconds := seconds * 1000.0
```

При частоте 60 кадров в секунду кадр длится около 16,67 мс.

**Реализация в заголовке:** [sokol_app.h:14595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14595) · [Адаптер LMX: image.lm2:58097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58097)

Источник: [sokol_app.h:2261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2261) · [Адаптер LMX: image.lm2:58097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58097) · [sokol_app.h:2262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2262) · [Адаптер LMX: image.lm2:58097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58097)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2262 (sokol: sapp_frame_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2262) · [Адаптер LMX: image.lm2:58097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58097)


<a id="method-capi_27d99a95fa7349c7"></a>
## `sapp_frame_duration_unfiltered`

получить 'raw' длительность нефильтрованного frame в секундах

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
SOKOL_APP_API_DECL double sapp_frame_duration_unfiltered ( void )
```

**Нативный результат:** `double`.

**Форма вызова [`sapp_frame_duration_unfiltered`](../image.lm2#L58109):**

```lm2
image\gpu\sokol\sapp_frame_duration_unfiltered()
```

**Реализация в заголовке:** [sokol_app.h:14612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14612) · [Адаптер LMX: image.lm2:58097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58097)

Источник: [sokol_app.h:2263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2263) · [Адаптер LMX: image.lm2:58097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58097) · [sokol_app.h:2264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2264) · [Адаптер LMX: image.lm2:58097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58097)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2264 (sokol: sapp_frame_duration_unfiltered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2264) · [Адаптер LMX: image.lm2:58097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58097)


<a id="method-capi_f719405f94d55f13"></a>
## `sapp_get_clipboard_string`

прочитать string из буфера обмена (обычно во время SAPP_EVENTTYPE_CLIPBOARD_PASTED)

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
SOKOL_APP_API_DECL const char * sapp_get_clipboard_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`sapp_get_clipboard_string`](../image.lm2#L57965):**

```lm2
image\gpu\sokol\sapp_get_clipboard_string()
```

**Реализация в заголовке:** [sokol_app.h:14914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14914) · [Адаптер LMX: image.lm2:57959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57959)

Источник: [sokol_app.h:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2267) · [Адаптер LMX: image.lm2:57959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57959) · [sokol_app.h:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2268) · [Адаптер LMX: image.lm2:57959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57959)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2268 (sokol: sapp_get_clipboard_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2268) · [Адаптер LMX: image.lm2:57959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57959)


<a id="method-capi_f67e8a425105e334"></a>
## `sapp_get_dropped_file_path`

получает пути к удаленным файлам

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `index` | `int` | Индекс файла в последнем событии перетаскивания файлов. † |

**Тип результата LMX:** `const: @char`.

```c
SOKOL_APP_API_DECL const char * sapp_get_dropped_file_path ( int index )
```

**Нативный результат:** `const char *`.

**Форма вызова [`sapp_get_dropped_file_path`](../image.lm2#L56889):**

```lm2
image\gpu\sokol\sapp_get_dropped_file_path(input_index)
```

**Реализация в заголовке:** [sokol_app.h:14979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14979) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883)

Источник: [sokol_app.h:2275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2275) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883) · [sokol_app.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2276) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883) · [sokol_app.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2276) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2276 (sokol: sapp_get_dropped_file_path)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2276) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883)


<a id="method-capi_7fd7ba67608b0f7f"></a>
## `sapp_get_environment`

получить информацию о среде выполнения

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_environment`.

```c
SOKOL_APP_API_DECL sapp_environment sapp_get_environment ( void )
```

**Нативный результат:** `sapp_environment`.

**Форма вызова [`sapp_get_environment`](../image.lm2#L58292):**

```lm2
image\gpu\sokol\sapp_get_environment()
```

**Реализация в заголовке:** [sokol_app.h:15040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15040) · [Адаптер LMX: image.lm2:58286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58286)

Источник: [sokol_app.h:2198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2198) · [Адаптер LMX: image.lm2:58286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58286) · [sokol_app.h:2199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2199) · [Адаптер LMX: image.lm2:58286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58286)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2199 (sokol: sapp_get_environment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2199) · [Адаптер LMX: image.lm2:58286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58286)


<a id="method-capi_37d26a94174446af"></a>
## `sapp_get_mouse_cursor`

получить текущий type курсора мыши

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_mouse_cursor`.

```c
SOKOL_APP_API_DECL sapp_mouse_cursor sapp_get_mouse_cursor ( void )
```

**Нативный результат:** `sapp_mouse_cursor`.

**Форма вызова [`sapp_get_mouse_cursor`](../image.lm2#L58301):**

```lm2
image\gpu\sokol\sapp_get_mouse_cursor()
```

**Реализация в заголовке:** [sokol_app.h:14819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14819) · [Адаптер LMX: image.lm2:58295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58295)

Источник: [sokol_app.h:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2241) · [Адаптер LMX: image.lm2:58295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58295) · [sokol_app.h:2242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2242) · [Адаптер LMX: image.lm2:58295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58295)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2242 (sokol: sapp_get_mouse_cursor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2242) · [Адаптер LMX: image.lm2:58295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58295)


<a id="method-capi_4a53f0adacf3d09f"></a>
## `sapp_get_num_dropped_files`

получает общее количество удаленных файлов (после события SAPP_EVENTTYPE_FILES_DROPPED)

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_get_num_dropped_files ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sapp_get_num_dropped_files`](../image.lm2#L58139):**

```lm2
image\gpu\sokol\sapp_get_num_dropped_files()
```

**Реализация в заголовке:** [sokol_app.h:14972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14972) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

Источник: [sokol_app.h:2273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2273) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133) · [sokol_app.h:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2274) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2274 (sokol: sapp_get_num_dropped_files)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2274) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)


<a id="method-capi_c4b7cf648a223473"></a>
## `sapp_gl_get_major_version`

GL: получить основную версию

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_gl_get_major_version ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sapp_gl_get_major_version`](../image.lm2#L58145):**

```lm2
image\gpu\sokol\sapp_gl_get_major_version()
```

**Реализация в заголовке:** [sokol_app.h:15179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15179) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

Источник: [sokol_app.h:2304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2304) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133) · [sokol_app.h:2305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2305) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2305 (sokol: sapp_gl_get_major_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2305) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)


<a id="method-capi_5f5665eced2a0e2a"></a>
## `sapp_gl_get_minor_version`

GL: получить минорную версию

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_gl_get_minor_version ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sapp_gl_get_minor_version`](../image.lm2#L58151):**

```lm2
image\gpu\sokol\sapp_gl_get_minor_version()
```

**Реализация в заголовке:** [sokol_app.h:15188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15188) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

Источник: [sokol_app.h:2306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2306) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133) · [sokol_app.h:2307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2307) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2307 (sokol: sapp_gl_get_minor_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2307) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)


<a id="method-capi_e07b2847eda459da"></a>
## `sapp_gl_is_gles`

GL: возвращает true, если context GLES.

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_gl_is_gles ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sapp_gl_is_gles`](../image.lm2#L58207):**

```lm2
image\gpu\sokol\sapp_gl_is_gles()
```

<a id="worked-capi_e07b2847eda459da"></a>
**Пример на LMX · `sapp_gl_is_gles`**

Сохраним ответ `sapp_gl_is_gles` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sapp_gl_is_gles()
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [sokol_app.h:15197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15197) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

Источник: [sokol_app.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2308) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201) · [sokol_app.h:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2309) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2309 (sokol: sapp_gl_is_gles)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2309) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)


<a id="method-capi_49df59d9cce996ad"></a>
## `sapp_height`

возвращает текущую высоту фреймбуфера в пикселях

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_height ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sapp_height`](../image.lm2#L58157):**

```lm2
image\gpu\sokol\sapp_height()
```

**Реализация в заголовке:** [sokol_app.h:14624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14624) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

Источник: [sokol_app.h:2209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2209) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133) · [sokol_app.h:2210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2210) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2210 (sokol: sapp_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2210) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)


<a id="method-capi_92c9b5f64733519e"></a>
## `sapp_heightf`

то же, что sapp_height(), но возвращает float

### Аргументы

Без аргументов.

**Тип результата LMX:** `float`.

```c
SOKOL_APP_API_DECL float sapp_heightf ( void )
```

**Нативный результат:** `float`.

**Форма вызова [`sapp_heightf`](../image.lm2#L58124):**

```lm2
image\gpu\sokol\sapp_heightf()
```

<a id="worked-capi_92c9b5f64733519e"></a>
**Пример на LMX · `sapp_heightf`**

Разделим экран горизонтально между двумя игроками.

```lm2
float: height := image\gpu\sokol\sapp_heightf()
float: halfHeight := height / 2.0
```

При высоте 1080 пикселей каждый вид получит по 540.

**Реализация в заголовке:** [sokol_app.h:14628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14628) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)

Источник: [sokol_app.h:2211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2211) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112) · [sokol_app.h:2212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2212) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2212 (sokol: sapp_heightf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2212) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)


<a id="method-capi_61014fbc9ed4db07"></a>
## `sapp_high_dpi`

возвращает true, когда high_dpi был запрошен и фактически выполняется в сценарии с высоким разрешением

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_high_dpi ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sapp_high_dpi`](../image.lm2#L58213):**

```lm2
image\gpu\sokol\sapp_high_dpi()
```

**Реализация в заголовке:** [sokol_app.h:14709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14709) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

Источник: [sokol_app.h:2219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2219) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201) · [sokol_app.h:2220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2220) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2220 (sokol: sapp_high_dpi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2220) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)


<a id="method-capi_115d6c5f6c6f923e"></a>
## `sapp_html5_ask_leave_site`

HTML5: включить или отключить аппаратное диалоговое окно "Leave Site?".

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ask` | `native_bool` | Признак запроса браузером подтверждения ухода со страницы. † |

```c
SOKOL_APP_API_DECL void sapp_html5_ask_leave_site ( bool ask )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_html5_ask_leave_site`](../image.lm2#L57931):**

```lm2
image\gpu\sokol\sapp_html5_ask_leave_site(input_ask)
```

**Реализация в заголовке:** [sokol_app.h:15239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15239) · [Адаптер LMX: image.lm2:57926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57926)

Источник: [sokol_app.h:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2286) · [Адаптер LMX: image.lm2:57926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57926) · [sokol_app.h:2287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2287) · [Адаптер LMX: image.lm2:57926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57926) · [sokol_app.h:2287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2287) · [Адаптер LMX: image.lm2:57926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57926)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2287 (sokol: sapp_html5_ask_leave_site)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2287) · [Адаптер LMX: image.lm2:57926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57926)


<a id="method-capi_f9c702824701754a"></a>
## `sapp_html5_fetch_dropped_file`

HTML5: асинхронно загружать содержимое переброшенного файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `request` | `const: @sapp_html5_fetch_request` | Запрос загрузки перетащенного файла, задающий файл, целевой буфер и функцию завершения. † |

```c
SOKOL_APP_API_DECL void sapp_html5_fetch_dropped_file ( const sapp_html5_fetch_request * request )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_html5_fetch_dropped_file`](../image.lm2#L58821):**

```lm2
image\gpu\sokol\sapp_html5_fetch_dropped_file(input_request)
```

**Реализация в заголовке:** [sokol_app.h:15004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15004) · [Адаптер LMX: image.lm2:58815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58815)

Источник: [sokol_app.h:2290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2290) · [Адаптер LMX: image.lm2:58815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58815) · [sokol_app.h:2291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2291) · [Адаптер LMX: image.lm2:58815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58815) · [sokol_app.h:2291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2291) · [Адаптер LMX: image.lm2:58815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58815)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2291 (sokol: sapp_html5_fetch_dropped_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2291) · [Адаптер LMX: image.lm2:58815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58815)


<a id="method-capi_083771a9cc950cc0"></a>
## `sapp_html5_get_dropped_file_size`

HTML5: получить размер переброшенного файла в byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `index` | `int` | Индекс файла в последнем событии перетаскивания файлов. † |

**Тип результата LMX:** `uint32_t`.

```c
SOKOL_APP_API_DECL uint32_t sapp_html5_get_dropped_file_size ( int index )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`sapp_html5_get_dropped_file_size`](../image.lm2#L56911):**

```lm2
image\gpu\sokol\sapp_html5_get_dropped_file_size(input_index)
```

<a id="worked-capi_083771a9cc950cc0"></a>
**Пример на LMX · `sapp_html5_get_dropped_file_size`**

Сравним результат `sapp_html5_get_dropped_file_size` с порогом 16, включая саму границу.

```lm2
uint32_t: measured := image\gpu\sokol\sapp_html5_get_dropped_file_size(index)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [sokol_app.h:14991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14991) · [Адаптер LMX: image.lm2:56905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56905)

Источник: [sokol_app.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2288) · [Адаптер LMX: image.lm2:56905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56905) · [sokol_app.h:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2289) · [Адаптер LMX: image.lm2:56905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56905) · [sokol_app.h:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2289) · [Адаптер LMX: image.lm2:56905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56905)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2289 (sokol: sapp_html5_get_dropped_file_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2289) · [Адаптер LMX: image.lm2:56905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56905)


<a id="method-capi_c6812a963cca1085"></a>
## `sapp_ios_get_window`

iOS: получить мостовой pointer на iOS UIWindow.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_ios_get_window ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_ios_get_window`](../image.lm2#L58004):**

```lm2
image\gpu\sokol\sapp_ios_get_window()
```

**Реализация в заголовке:** [sokol_app.h:15151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15151) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_app.h:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2295) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2296) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2296 (sokol: sapp_ios_get_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2296) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_a8952dcd462fe061"></a>
## `sapp_is_fullscreen`

запросить полноэкранный режим

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_is_fullscreen ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sapp_is_fullscreen`](../image.lm2#L58219):**

```lm2
image\gpu\sokol\sapp_is_fullscreen()
```

**Реализация в заголовке:** [sokol_app.h:14753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14753) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

Источник: [sokol_app.h:2227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2227) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201) · [sokol_app.h:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2228) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2228 (sokol: sapp_is_fullscreen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2228) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)


<a id="method-capi_8258145ffae37235"></a>
## `sapp_isvalid`

возвращает true после инициализации приложения sokol

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_isvalid ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sapp_isvalid`](../image.lm2#L58225):**

```lm2
image\gpu\sokol\sapp_isvalid()
```

**Реализация в заголовке:** [sokol_app.h:14579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14579) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

Источник: [sokol_app.h:2203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2203) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201) · [sokol_app.h:2204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2204) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2204 (sokol: sapp_isvalid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2204) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)


<a id="method-capi_09b7d6954ccbf63e"></a>
## `sapp_keyboard_shown`

вернуть true, если в данный момент отображается экранная клавиатура мобильного устройства

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_keyboard_shown ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sapp_keyboard_shown`](../image.lm2#L58231):**

```lm2
image\gpu\sokol\sapp_keyboard_shown()
```

**Реализация в заголовке:** [sokol_app.h:14749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14749) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

Источник: [sokol_app.h:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2225) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201) · [sokol_app.h:2226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2226) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2226 (sokol: sapp_keyboard_shown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2226) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)


<a id="method-capi_ba882ce11468e55a"></a>
## `sapp_lock_mouse`

включить/выключить режим lock pointer мыши

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lock` | `native_bool` | Признак захвата и блокировки курсора мыши. † |

```c
SOKOL_APP_API_DECL void sapp_lock_mouse ( bool lock )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_lock_mouse`](../image.lm2#L57940):**

```lm2
image\gpu\sokol\sapp_lock_mouse(input_lock)
```

**Реализация в заголовке:** [sokol_app.h:14794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14794) · [Адаптер LMX: image.lm2:57935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57935)

Источник: [sokol_app.h:2235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2235) · [Адаптер LMX: image.lm2:57935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57935) · [sokol_app.h:2236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2236) · [Адаптер LMX: image.lm2:57935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57935) · [sokol_app.h:2236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2236) · [Адаптер LMX: image.lm2:57935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57935)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2236 (sokol: sapp_lock_mouse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2236) · [Адаптер LMX: image.lm2:57935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57935)


<a id="method-capi_cb8db6d5b7fc4ce9"></a>
## `sapp_macos_get_window`

macOS: получить мостовой pointer на macOS NSWindow.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_macos_get_window ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_macos_get_window`](../image.lm2#L58010):**

```lm2
image\gpu\sokol\sapp_macos_get_window()
```

**Реализация в заголовке:** [sokol_app.h:15141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15141) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_app.h:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2293) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2294) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2294 (sokol: sapp_macos_get_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2294) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_855b2eeaa5fe6064"></a>
## `sapp_mouse_locked`

возвращает true, если находится в режиме lock pointer мыши (это может переключиться через несколько frame)

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_mouse_locked ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sapp_mouse_locked`](../image.lm2#L58237):**

```lm2
image\gpu\sokol\sapp_mouse_locked()
```

**Реализация в заголовке:** [sokol_app.h:14808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14808) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

Источник: [sokol_app.h:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2237) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201) · [sokol_app.h:2238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2238) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2238 (sokol: sapp_mouse_locked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2238) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)


<a id="method-capi_6c5c5270c1bb6cbc"></a>
## `sapp_mouse_shown`

показать или скрыть курсор мыши

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_APP_API_DECL bool sapp_mouse_shown ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sapp_mouse_shown`](../image.lm2#L58243):**

```lm2
image\gpu\sokol\sapp_mouse_shown()
```

**Реализация в заголовке:** [sokol_app.h:14790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14790) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

Источник: [sokol_app.h:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2233) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201) · [sokol_app.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2234) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2234 (sokol: sapp_mouse_shown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2234) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)


<a id="method-capi_8357d0cbe844e672"></a>
## `sapp_query_desc`

вернуть копию structure sapp_desc

### Аргументы

Без аргументов.

**Тип результата LMX:** `sapp_desc`.

```c
SOKOL_APP_API_DECL sapp_desc sapp_query_desc ( void )
```

**Нативный результат:** `sapp_desc`.

**Форма вызова [`sapp_query_desc`](../image.lm2#L58283):**

```lm2
image\gpu\sokol\sapp_query_desc()
```

**Реализация в заголовке:** [sokol_app.h:14587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14587) · [Адаптер LMX: image.lm2:58277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58277)

Источник: [sokol_app.h:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2249) · [Адаптер LMX: image.lm2:58277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58277) · [sokol_app.h:2250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2250) · [Адаптер LMX: image.lm2:58277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58277)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2250 (sokol: sapp_query_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2250) · [Адаптер LMX: image.lm2:58277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58277)


<a id="method-capi_490a09576b9fb415"></a>
## `sapp_quit`

инициировать "hard quit" (закрыть приложение без отправки SAPP_EVENTTYPE_QUIT_REQUESTED)

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_quit ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_quit`](../image.lm2#L58574):**

```lm2
image\gpu\sokol\sapp_quit()
```

**Реализация в заголовке:** [sokol_app.h:14886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14886) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_app.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2255) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_app.h:2256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2256) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2256 (sokol: sapp_quit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2256) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_da473aa61e98e4e4"></a>
## `sapp_request_quit`

инициировать "soft quit" (отправляет SAPP_EVENTTYPE_QUIT_REQUESTED)

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_request_quit ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_request_quit`](../image.lm2#L58580):**

```lm2
image\gpu\sokol\sapp_request_quit()
```

**Реализация в заголовке:** [sokol_app.h:14878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14878) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_app.h:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2251) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_app.h:2252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2252) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2252 (sokol: sapp_request_quit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2252) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_235e5a78a9c0715a"></a>
## `sapp_run`

специальная function запуска для SOKOL_NO_ENTRY (в стандартном режиме это пустая заглушка)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sapp_desc` | Подготовленные настройки приложения Sokol, передаваемые операции. † |

```c
SOKOL_APP_API_DECL void sapp_run ( const sapp_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_run`](../image.lm2#L58810):**

```lm2
image\gpu\sokol\sapp_run(input_desc)
```

**Реализация в заголовке — варианты исходников:** [sokol_app.h:14548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14548) · [Адаптер LMX: image.lm2:58805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58805) · [sokol_app.h:14574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14574) · [Адаптер LMX: image.lm2:58805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58805)

Источник: [sokol_app.h:2278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2278) · [Адаптер LMX: image.lm2:58805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58805) · [sokol_app.h:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2279) · [Адаптер LMX: image.lm2:58805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58805)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2279 (sokol: sapp_run)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2279) · [Адаптер LMX: image.lm2:58805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58805)


<a id="method-capi_0d9435c8130395e8"></a>
## `sapp_sample_count`

получить количество выборок framebuffer по умолчанию

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_sample_count ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sapp_sample_count`](../image.lm2#L58163):**

```lm2
image\gpu\sokol\sapp_sample_count()
```

**Реализация в заголовке:** [sokol_app.h:14705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14705) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

Источник: [sokol_app.h:2217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2217) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133) · [sokol_app.h:2218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2218) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2218 (sokol: sapp_sample_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2218) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)


<a id="method-capi_8876c61ce2715fb6"></a>
## `sapp_set_clipboard_string`

записать string в буфер обмена

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
SOKOL_APP_API_DECL void sapp_set_clipboard_string ( const char * str )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_set_clipboard_string`](../image.lm2#L56310):**

```lm2
image\gpu\sokol\sapp_set_clipboard_string(input_str)
```

**Реализация в заголовке:** [sokol_app.h:14895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14895) · [Адаптер LMX: image.lm2:56305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305)

Источник: [sokol_app.h:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2265) · [Адаптер LMX: image.lm2:56305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305) · [sokol_app.h:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2266) · [Адаптер LMX: image.lm2:56305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2266 (sokol: sapp_set_clipboard_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2266) · [Адаптер LMX: image.lm2:56305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305)


<a id="method-capi_64fc134a29f79b1f"></a>
## `sapp_set_icon`

установить значок окна (только в Windows и Linux)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `icon_desc` | `const: @sapp_icon_desc` | Изображения значка приложения и данные их пикселей. † |

```c
SOKOL_APP_API_DECL void sapp_set_icon ( const sapp_icon_desc * icon_desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_set_icon`](../image.lm2#L58831):**

```lm2
image\gpu\sokol\sapp_set_icon(input_icon_desc)
```

**Реализация в заголовке:** [sokol_app.h:14944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14944) · [Адаптер LMX: image.lm2:58826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58826)

Источник: [sokol_app.h:2271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2271) · [Адаптер LMX: image.lm2:58826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58826) · [sokol_app.h:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2272) · [Адаптер LMX: image.lm2:58826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58826) · [sokol_app.h:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2272) · [Адаптер LMX: image.lm2:58826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58826)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2272 (sokol: sapp_set_icon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2272) · [Адаптер LMX: image.lm2:58826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58826)


<a id="method-capi_4f9a788a55e2a66d"></a>
## `sapp_set_mouse_cursor`

установить type курсора мыши

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Слот курсора мыши, выбранный значением sapp_mouse_cursor. † |

```c
SOKOL_APP_API_DECL void sapp_set_mouse_cursor ( sapp_mouse_cursor cursor )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_set_mouse_cursor`](../image.lm2#L59326):**

```lm2
image\gpu\sokol\sapp_set_mouse_cursor(input_cursor)
```

**Реализация в заголовке:** [sokol_app.h:14812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14812) · [Адаптер LMX: image.lm2:59321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)

Источник: [sokol_app.h:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2239) · [Адаптер LMX: image.lm2:59321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321) · [sokol_app.h:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2240) · [Адаптер LMX: image.lm2:59321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321) · [sokol_app.h:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2240) · [Адаптер LMX: image.lm2:59321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2240 (sokol: sapp_set_mouse_cursor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2240) · [Адаптер LMX: image.lm2:59321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)


<a id="method-capi_a16182cb1264fa3c"></a>
## `sapp_set_window_title`

установить заголовок окна (только на настольных платформах)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
SOKOL_APP_API_DECL void sapp_set_window_title ( const char * str )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_set_window_title`](../image.lm2#L56316):**

```lm2
image\gpu\sokol\sapp_set_window_title(input_str)
```

**Реализация в заголовке:** [sokol_app.h:14932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14932) · [Адаптер LMX: image.lm2:56305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305)

Источник: [sokol_app.h:2269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2269) · [Адаптер LMX: image.lm2:56305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305) · [sokol_app.h:2270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2270) · [Адаптер LMX: image.lm2:56305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2270 (sokol: sapp_set_window_title)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2270) · [Адаптер LMX: image.lm2:56305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305)


<a id="method-capi_466f09151d4ab72e"></a>
## `sapp_show_keyboard`

показать или скрыть экранную клавиатуру мобильного устройства

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `show` | `native_bool` | Признак видимости экранной клавиатуры. † |

```c
SOKOL_APP_API_DECL void sapp_show_keyboard ( bool show )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_show_keyboard`](../image.lm2#L57949):**

```lm2
image\gpu\sokol\sapp_show_keyboard(input_show)
```

**Реализация в заголовке:** [sokol_app.h:14739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14739) · [Адаптер LMX: image.lm2:57944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)

Источник: [sokol_app.h:2223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2223) · [Адаптер LMX: image.lm2:57944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944) · [sokol_app.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2224) · [Адаптер LMX: image.lm2:57944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944) · [sokol_app.h:2224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2224) · [Адаптер LMX: image.lm2:57944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2224 (sokol: sapp_show_keyboard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2224) · [Адаптер LMX: image.lm2:57944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)


<a id="method-capi_84398679bc19841f"></a>
## `sapp_show_mouse`

показать или скрыть курсор мыши

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `show` | `native_bool` | Признак видимости курсора мыши. † |

```c
SOKOL_APP_API_DECL void sapp_show_mouse ( bool show )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_show_mouse`](../image.lm2#L57955):**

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

**Реализация в заголовке:** [sokol_app.h:14784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14784) · [Адаптер LMX: image.lm2:57944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)

Источник: [sokol_app.h:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2231) · [Адаптер LMX: image.lm2:57944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944) · [sokol_app.h:2232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2232) · [Адаптер LMX: image.lm2:57944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944) · [sokol_app.h:2232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2232) · [Адаптер LMX: image.lm2:57944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2232 (sokol: sapp_show_mouse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2232) · [Адаптер LMX: image.lm2:57944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57944)


<a id="method-capi_5cad4510bc023e6b"></a>
## `sapp_toggle_fullscreen`

переключить полноэкранный режим

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_toggle_fullscreen ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_toggle_fullscreen`](../image.lm2#L58586):**

```lm2
image\gpu\sokol\sapp_toggle_fullscreen()
```

**Реализация в заголовке:** [sokol_app.h:14757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14757) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_app.h:2229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2229) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_app.h:2230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2230) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2230 (sokol: sapp_toggle_fullscreen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2230) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_f22c39375ce23287"></a>
## `sapp_unbind_mouse_cursor_image`

восстановить запись перечисления sapp_mouse_cursor до системного вида по умолчанию

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Слот курсора мыши, выбранный значением sapp_mouse_cursor. † |

```c
SOKOL_APP_API_DECL void sapp_unbind_mouse_cursor_image ( sapp_mouse_cursor cursor )
```

**Нативный результат:** `void`.

**Форма вызова [`sapp_unbind_mouse_cursor_image`](../image.lm2#L59332):**

```lm2
image\gpu\sokol\sapp_unbind_mouse_cursor_image(input_cursor)
```

**Реализация в заголовке:** [sokol_app.h:14856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14856) · [Адаптер LMX: image.lm2:59321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)

Источник: [sokol_app.h:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2245) · [Адаптер LMX: image.lm2:59321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321) · [sokol_app.h:2246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2246) · [Адаптер LMX: image.lm2:59321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321) · [sokol_app.h:2246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2246) · [Адаптер LMX: image.lm2:59321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2246 (sokol: sapp_unbind_mouse_cursor_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2246) · [Адаптер LMX: image.lm2:59321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59321)


<a id="method-capi_57f4d59185203e75"></a>
## `sapp_userdata`

вернуть pointer пользовательских данных, опционально предоставленный в sapp_desc

### Аргументы

Без аргументов.

**Тип результата LMX:** `@`.

```c
SOKOL_APP_API_DECL void * sapp_userdata ( void )
```

**Нативный результат:** `void *`.

**Форма вызова [`sapp_userdata`](../image.lm2#L58274):**

```lm2
image\gpu\sokol\sapp_userdata()
```

**Реализация в заголовке:** [sokol_app.h:14583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14583) · [Адаптер LMX: image.lm2:58268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58268)

Источник: [sokol_app.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2247) · [Адаптер LMX: image.lm2:58268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58268) · [sokol_app.h:2248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2248) · [Адаптер LMX: image.lm2:58268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58268)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2248 (sokol: sapp_userdata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2248) · [Адаптер LMX: image.lm2:58268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58268)


<a id="method-capi_02bac28d5695febe"></a>
## `sapp_width`

возвращает текущую ширину фреймбуфера в пикселях

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_APP_API_DECL int sapp_width ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sapp_width`](../image.lm2#L58169):**

```lm2
image\gpu\sokol\sapp_width()
```

**Реализация в заголовке:** [sokol_app.h:14616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14616) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

Источник: [sokol_app.h:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2205) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133) · [sokol_app.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2206) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2206 (sokol: sapp_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2206) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)


<a id="method-capi_f96bdd372983d3d9"></a>
## `sapp_widthf`

то же, что sapp_width(), но возвращает float

### Аргументы

Без аргументов.

**Тип результата LMX:** `float`.

```c
SOKOL_APP_API_DECL float sapp_widthf ( void )
```

**Нативный результат:** `float`.

**Форма вызова [`sapp_widthf`](../image.lm2#L58130):**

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

**Реализация в заголовке:** [sokol_app.h:14620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14620) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)

Источник: [sokol_app.h:2207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2207) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112) · [sokol_app.h:2208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2208) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2208 (sokol: sapp_widthf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2208) · [Адаптер LMX: image.lm2:58112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58112)


<a id="method-capi_25d842952495a37f"></a>
## `sapp_win32_get_hwnd`

Win32: получите window handle HWND

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_win32_get_hwnd ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_win32_get_hwnd`](../image.lm2#L58016):**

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

**Реализация в заголовке:** [sokol_app.h:15170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15170) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_app.h:2301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2301) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2302) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2302 (sokol: sapp_win32_get_hwnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2302) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_d19225752bc91e1d"></a>
## `sapp_x11_get_display`

X11: получить дисплей

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_x11_get_display ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_x11_get_display`](../image.lm2#L58022):**

```lm2
image\gpu\sokol\sapp_x11_get_display()
```

**Реализация в заголовке:** [sokol_app.h:15213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15213) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_app.h:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2313) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2314) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2314 (sokol: sapp_x11_get_display)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2314) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_e2b0c3a3732168e4"></a>
## `sapp_x11_get_window`

X11: получить окно

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_APP_API_DECL const void * sapp_x11_get_window ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sapp_x11_get_window`](../image.lm2#L58028):**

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

**Реализация в заголовке:** [sokol_app.h:15205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15205) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_app.h:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2311) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_app.h:2312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2312) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2312 (sokol: sapp_x11_get_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2312) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_fe8abf2eb106b130"></a>
## `sargs_boolean`

вернуть true, если значение ключа равно "true", "yes", "on"  или существующий ключ не имеет значения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const: @char` | Имя параметра командной строки для поиска. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_boolean ( const char * key )
```

**Нативный результат:** `bool`.

**Форма вызова [`sargs_boolean`](../image.lm2#L56275):**

```lm2
image\gpu\sokol\sargs_boolean(input_key)
```

**Реализация в заголовке:** [sokol_args.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-842) · [Адаптер LMX: image.lm2:56269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56269)

Источник: [sokol_args.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-350) · [Адаптер LMX: image.lm2:56269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56269) · [sokol_args.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-351) · [Адаптер LMX: image.lm2:56269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56269) · [sokol_args.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-351) · [Адаптер LMX: image.lm2:56269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56269)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_dee5fc551c304078"></a>
## `sargs_equals`

вернуть true, если val arg соответствует значению, связанному с ключом

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const: @char` | Имя параметра командной строки для поиска. † |
| `val` | `const: @char` | Ожидаемое значение для сравнения параметра командной строки. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_equals ( const char * key , const char * val )
```

**Нативный результат:** `bool`.

**Форма вызова [`sargs_equals`](../image.lm2#L56293):**

```lm2
image\gpu\sokol\sargs_equals(input_key input_val)
```

**Реализация в заголовке:** [sokol_args.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-837) · [Адаптер LMX: image.lm2:56285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56285)

Источник: [sokol_args.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-348) · [Адаптер LMX: image.lm2:56285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56285) · [sokol_args.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-349) · [Адаптер LMX: image.lm2:56285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56285) · [sokol_args.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-349) · [Адаптер LMX: image.lm2:56285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56285)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_994190245292b1f9"></a>
## `sargs_exists`

проверить, существует ли argument по имени ключа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const: @char` | Имя параметра командной строки для поиска. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_exists ( const char * key )
```

**Нативный результат:** `bool`.

**Форма вызова [`sargs_exists`](../image.lm2#L56281):**

```lm2
image\gpu\sokol\sargs_exists(input_key)
```

**Реализация в заголовке:** [sokol_args.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-811) · [Адаптер LMX: image.lm2:56269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56269)

Источник: [sokol_args.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-342) · [Адаптер LMX: image.lm2:56269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56269) · [sokol_args.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-343) · [Адаптер LMX: image.lm2:56269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56269) · [sokol_args.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-343) · [Адаптер LMX: image.lm2:56269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56269)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d63dee681f910296"></a>
## `sargs_find`

получить index аргумента по имени ключа, вернуть -1, если он не существует

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const: @char` | Имя параметра командной строки для поиска. † |

**Тип результата LMX:** `int`.

```c
SOKOL_ARGS_API_DECL int sargs_find ( const char * key )
```

**Нативный результат:** `int`.

**Форма вызова [`sargs_find`](../image.lm2#L56265):**

```lm2
image\gpu\sokol\sargs_find(input_key)
```

**Реализация в заголовке:** [sokol_args.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-776) · [Адаптер LMX: image.lm2:56259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56259)

Источник: [sokol_args.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-352) · [Адаптер LMX: image.lm2:56259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56259) · [sokol_args.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-353) · [Адаптер LMX: image.lm2:56259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56259) · [sokol_args.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-353) · [Адаптер LMX: image.lm2:56259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56259)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_222b6bf6e6ff7fc2"></a>
## `sargs_isvalid`

true между sargs_setup() и sargs_shutdown()

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_ARGS_API_DECL bool sargs_isvalid ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sargs_isvalid`](../image.lm2#L58249):**

```lm2
image\gpu\sokol\sargs_isvalid()
```

<a id="worked-capi_222b6bf6e6ff7fc2"></a>
**Пример на LMX · `sargs_isvalid`**

Сохраним ответ `sargs_isvalid` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sargs_isvalid()
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [sokol_args.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-772) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

Источник: [sokol_args.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-340) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201) · [sokol_args.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-341) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7230a82a34f47566"></a>
## `sargs_key_at`

получить ключевое имя argument по index или пустую string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `index` | `int` | Индекс записи разобранных аргументов командной строки. † |

**Тип результата LMX:** `const: @char`.

```c
SOKOL_ARGS_API_DECL const char * sargs_key_at ( int index )
```

**Нативный результат:** `const char *`.

**Форма вызова [`sargs_key_at`](../image.lm2#L56895):**

```lm2
image\gpu\sokol\sargs_key_at(input_index)
```

**Реализация в заголовке:** [sokol_args.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-791) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883)

Источник: [sokol_args.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-356) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883) · [sokol_args.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-357) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883) · [sokol_args.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-357) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e48bd3f1f2923583"></a>
## `sargs_num_args`

получить количество проанализированных argument

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_ARGS_API_DECL int sargs_num_args ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sargs_num_args`](../image.lm2#L58175):**

```lm2
image\gpu\sokol\sargs_num_args()
```

**Реализация в заголовке:** [sokol_args.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-786) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

Источник: [sokol_args.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-354) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133) · [sokol_args.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-355) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2571d1b93ea694fe"></a>
## `sargs_setup`

настройка сокол-args

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sargs_desc` | Настройки разбора командной строки с аргументами и ограничениями памяти разборщика. † |

```c
SOKOL_ARGS_API_DECL void sargs_setup ( const sargs_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sargs_setup`](../image.lm2#L58841):**

```lm2
image\gpu\sokol\sargs_setup(input_desc)
```

**Реализация в заголовке:** [sokol_args.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-737) · [Адаптер LMX: image.lm2:58836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58836)

Источник: [sokol_args.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-336) · [Адаптер LMX: image.lm2:58836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58836) · [sokol_args.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-337) · [Адаптер LMX: image.lm2:58836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58836) · [sokol_args.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-337) · [Адаптер LMX: image.lm2:58836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58836)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="scenario-more_systems_sokol_arguments"></a>
**Разобрать параметры запуска без графического окна**

Передадим sokol_args параметры width=640 и vsync=true. Этот модуль Sokol разбирает пары ключ=значение независимо от рендерера.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/graphics_sokol.lm2"

MoreSystemsSokolArguments:
    return: int
    run:
        []char: program := "viewer"
        []char: width := "width=640"
        []char: sync := "vsync=true"
        []@char: args := [@program[0] @width[0] @sync[0]]
        SokolNative\Arguments: config
        Standard\memset(@config 0 sizeof(config))
        config\argc := 3
        config\argv := @args[0]
        image\gpu\sokol\sargs_setup(@config)
        Standard\assert(image\gpu\sokol\sargs_isvalid())
        Standard\assert(Standard\strcmp(image\gpu\sokol\sargs_value("width") "640") = 0)
        Standard\assert(image\gpu\sokol\sargs_boolean("vsync"))
        Standard\assert(Standard\strcmp(image\gpu\sokol\sargs_value_def("title" "Preview") "Preview") = 0)
        Standard\assert(image\gpu\sokol\sargs_exists("title") = 0)
        image\gpu\sokol\sargs_shutdown()
        Standard\puts("Sokol args: width=640; vsync=true; title=Preview")
        return: 0
```

Ширина прочитана как строка «640», вертикальная синхронизация включена, а отсутствующий title получает заданное значение по умолчанию.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sokol_arguments.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sokol_arguments.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_bbb9f8b48e5a2bb7"></a>
## `sargs_shutdown`

завершение работы sokol-args

### Аргументы

Без аргументов.

```c
SOKOL_ARGS_API_DECL void sargs_shutdown ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sargs_shutdown`](../image.lm2#L58592):**

```lm2
image\gpu\sokol\sargs_shutdown()
```

**Реализация в заголовке:** [sokol_args.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-759) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_args.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-338) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_args.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-339) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b586ff9c91aedc3c"></a>
## `sargs_value`

получить значение по имени ключа, вернуть пустую string, если ключ не существует или существующий ключ не имеет значения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const: @char` | Имя параметра командной строки для поиска. † |

**Тип результата LMX:** `const: @char`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value ( const char * key )
```

**Нативный результат:** `const char *`.

**Форма вызова [`sargs_value`](../image.lm2#L56243):**

```lm2
image\gpu\sokol\sargs_value(input_key)
```

**Реализация в заголовке:** [sokol_args.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-816) · [Адаптер LMX: image.lm2:56237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56237)

Источник: [sokol_args.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-344) · [Адаптер LMX: image.lm2:56237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56237) · [sokol_args.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-345) · [Адаптер LMX: image.lm2:56237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56237) · [sokol_args.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-345) · [Адаптер LMX: image.lm2:56237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56237)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bd98e08bf3880ac4"></a>
## `sargs_value_at`

получить string значения argument по index или пустую string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `index` | `int` | Индекс записи разобранных аргументов командной строки. † |

**Тип результата LMX:** `const: @char`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value_at ( int index )
```

**Нативный результат:** `const char *`.

**Форма вызова [`sargs_value_at`](../image.lm2#L56901):**

```lm2
image\gpu\sokol\sargs_value_at(input_index)
```

**Реализация в заголовке:** [sokol_args.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-801) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883)

Источник: [sokol_args.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-358) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883) · [sokol_args.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-359) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883) · [sokol_args.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-359) · [Адаптер LMX: image.lm2:56883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56883)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f89beab4a60f10ac"></a>
## `sargs_value_def`

получить значение по имени ключа, вернуть значение по умолчанию, если ключ не существует или не имеет значения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const: @char` | Имя параметра командной строки для поиска. † |
| `def` | `const: @char` | Значение по умолчанию при отсутствии параметра. † |

**Тип результата LMX:** `const: @char`.

```c
SOKOL_ARGS_API_DECL const char * sargs_value_def ( const char * key , const char * def )
```

**Нативный результат:** `const char *`.

**Форма вызова [`sargs_value_def`](../image.lm2#L56255):**

```lm2
image\gpu\sokol\sargs_value_def(input_key input_def)
```

**Реализация в заголовке:** [sokol_args.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-821) · [Адаптер LMX: image.lm2:56247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56247)

Источник: [sokol_args.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-346) · [Адаптер LMX: image.lm2:56247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56247) · [sokol_args.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-347) · [Адаптер LMX: image.lm2:56247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56247) · [sokol_args.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-347) · [Адаптер LMX: image.lm2:56247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56247)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_00feed6ad57d195a"></a>
## `scb_apply_bindings`

записать команду применения привязок

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `bindings` | `const: @sg_bindings` | Графические привязки буферов вершин и индексов, изображений и сэмплеров. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_bindings ( scb_cmdbuf cb , const sg_bindings * bindings )
```

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_bindings`](../image.lm2#L57613):**

```lm2
image\gpu\sokol\scb_apply_bindings(input_cb input_bindings)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1373) · [Адаптер LMX: image.lm2:57606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57606)

Источник: [sokol_cmdbuf.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-427) · [Адаптер LMX: image.lm2:57606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57606) · [sokol_cmdbuf.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-428) · [Адаптер LMX: image.lm2:57606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57606)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ea490dac4c73e808"></a>
## `scb_apply_pipeline`

записать команду применить конвейер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_pipeline ( scb_cmdbuf cb , sg_pipeline pip )
```

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_pipeline`](../image.lm2#L57647):**

```lm2
image\gpu\sokol\scb_apply_pipeline(input_cb input_pip)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1363) · [Адаптер LMX: image.lm2:57640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57640)

Источник: [sokol_cmdbuf.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-425) · [Адаптер LMX: image.lm2:57640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57640) · [sokol_cmdbuf.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-426) · [Адаптер LMX: image.lm2:57640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57640)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e42221d3c491d903"></a>
## `scb_apply_scissor_rect`

записать команду apply-scissor-rect (integer вариант)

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

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_scissor_rect`](../image.lm2#L57576):**

```lm2
image\gpu\sokol\scb_apply_scissor_rect(input_cb input_x input_y input_width input_height input_origin_top_left)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1342) · [Адаптер LMX: image.lm2:57561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57561)

Источник: [sokol_cmdbuf.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-421) · [Адаптер LMX: image.lm2:57561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57561) · [sokol_cmdbuf.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-422) · [Адаптер LMX: image.lm2:57561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57561)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9bf32404a33fb0b5"></a>
## `scb_apply_scissor_rectf`

записать команду apply-scissor-rect (вариант float)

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

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_scissor_rectf`](../image.lm2#L57494):**

```lm2
image\gpu\sokol\scb_apply_scissor_rectf(input_cb input_x input_y input_width input_height input_origin_top_left)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1352) · [Адаптер LMX: image.lm2:57479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57479)

Источник: [sokol_cmdbuf.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-423) · [Адаптер LMX: image.lm2:57479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57479) · [sokol_cmdbuf.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-424) · [Адаптер LMX: image.lm2:57479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57479)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0b23ca2b2e7d7f79"></a>
## `scb_apply_uniforms`

записать команду применения униформы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `ub_slot` | `int` | Слот блока uniform-параметров шейдера для передаваемых данных. † |
| `data` | `const: @sg_range` | Описание области памяти с адресом и размером. † |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_uniforms ( scb_cmdbuf cb , int ub_slot , const sg_range * data )
```

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_uniforms`](../image.lm2#L57601):**

```lm2
image\gpu\sokol\scb_apply_uniforms(input_cb input_ub_slot input_data)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1384) · [Адаптер LMX: image.lm2:57592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57592)

Источник: [sokol_cmdbuf.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-429) · [Адаптер LMX: image.lm2:57592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57592) · [sokol_cmdbuf.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-430) · [Адаптер LMX: image.lm2:57592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57592) · [sokol_cmdbuf.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-430) · [Адаптер LMX: image.lm2:57592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57592)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5d0e3812176532b4"></a>
## `scb_apply_viewport`

записать команду apply-viewport (integer вариант)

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

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_viewport`](../image.lm2#L57587):**

```lm2
image\gpu\sokol\scb_apply_viewport(input_cb input_x input_y input_width input_height input_origin_top_left)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1321) · [Адаптер LMX: image.lm2:57561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57561)

Источник: [sokol_cmdbuf.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-417) · [Адаптер LMX: image.lm2:57561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57561) · [sokol_cmdbuf.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-418) · [Адаптер LMX: image.lm2:57561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57561)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_8f6b065fa88c7568"></a>
## `scb_apply_viewportf`

записать команду apply-viewport (вариант float)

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

**Нативный результат:** `void`.

**Форма вызова [`scb_apply_viewportf`](../image.lm2#L57505):**

```lm2
image\gpu\sokol\scb_apply_viewportf(input_cb input_x input_y input_width input_height input_origin_top_left)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1331) · [Адаптер LMX: image.lm2:57479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57479)

Источник: [sokol_cmdbuf.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-419) · [Адаптер LMX: image.lm2:57479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57479) · [sokol_cmdbuf.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-420) · [Адаптер LMX: image.lm2:57479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57479)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_62571f3d562178bd"></a>
## `scb_destroy_cmdbuf`

уничтожить object cmdbuf

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |

```c
SOKOL_CMDBUF_API_DECL void scb_destroy_cmdbuf ( scb_cmdbuf cb )
```

**Нативный результат:** `void`.

**Форма вызова [`scb_destroy_cmdbuf`](../image.lm2#L59402):**

```lm2
image\gpu\sokol\scb_destroy_cmdbuf(input_cb)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1284) · [Адаптер LMX: image.lm2:59397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59397)

Источник: [sokol_cmdbuf.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-410) · [Адаптер LMX: image.lm2:59397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59397) · [sokol_cmdbuf.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-411) · [Адаптер LMX: image.lm2:59397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59397)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_5829eee1bfbab247"></a>
## `scb_dispatch`

записать команду отправки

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

**Нативный результат:** `void`.

**Форма вызова [`scb_dispatch`](../image.lm2#L57536):**

```lm2
image\gpu\sokol\scb_dispatch(input_cb input_num_groups_x input_num_groups_y input_num_groups_z)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1425) · [Адаптер LMX: image.lm2:57525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57525)

Источник: [sokol_cmdbuf.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-437) · [Адаптер LMX: image.lm2:57525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57525) · [sokol_cmdbuf.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-438) · [Адаптер LMX: image.lm2:57525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57525) · [sokol_cmdbuf.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-438) · [Адаптер LMX: image.lm2:57525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57525)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_861e61afa6a4304e"></a>
## `scb_dispatch_indirect`

record косвенной команды отправки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |
| `offset` | `int` | Смещение параметров команды в байтах внутри буфера косвенных команд. † |

```c
SOKOL_CMDBUF_API_DECL void scb_dispatch_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )
```

**Нативный результат:** `void`.

**Форма вызова [`scb_dispatch_indirect`](../image.lm2#L57627):**

```lm2
image\gpu\sokol\scb_dispatch_indirect(input_cb input_buf input_offset)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1435) · [Адаптер LMX: image.lm2:57618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57618)

Источник: [sokol_cmdbuf.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-439) · [Адаптер LMX: image.lm2:57618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57618) · [sokol_cmdbuf.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:57618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57618) · [sokol_cmdbuf.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:57618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57618)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f90d8b9bff619402"></a>
## `scb_draw`

команда рисования record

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

**Нативный результат:** `void`.

**Форма вызова [`scb_draw`](../image.lm2#L57521):**

```lm2
image\gpu\sokol\scb_draw(input_cb input_base_element input_num_elements input_num_instances)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1395) · [Адаптер LMX: image.lm2:57510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57510)

Источник: [sokol_cmdbuf.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-431) · [Адаптер LMX: image.lm2:57510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57510) · [sokol_cmdbuf.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-432) · [Адаптер LMX: image.lm2:57510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57510)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a199630b026537eb"></a>
## `scb_draw_ex`

записать команду draw-ex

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

**Нативный результат:** `void`.

**Форма вызова [`scb_draw_ex`](../image.lm2#L57556):**

```lm2
image\gpu\sokol\scb_draw_ex(input_cb input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1405) · [Адаптер LMX: image.lm2:57541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57541)

Источник: [sokol_cmdbuf.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-433) · [Адаптер LMX: image.lm2:57541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57541) · [sokol_cmdbuf.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-434) · [Адаптер LMX: image.lm2:57541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57541) · [sokol_cmdbuf.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-434) · [Адаптер LMX: image.lm2:57541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57541)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f369882713cd681c"></a>
## `scb_draw_indirect`

record косвенной команды рисования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |
| `offset` | `int` | Смещение параметров команды в байтах внутри буфера косвенных команд. † |

```c
SOKOL_CMDBUF_API_DECL void scb_draw_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )
```

**Нативный результат:** `void`.

**Форма вызова [`scb_draw_indirect`](../image.lm2#L57635):**

```lm2
image\gpu\sokol\scb_draw_indirect(input_cb input_buf input_offset)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1415) · [Адаптер LMX: image.lm2:57618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57618)

Источник: [sokol_cmdbuf.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-435) · [Адаптер LMX: image.lm2:57618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57618) · [sokol_cmdbuf.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-436) · [Адаптер LMX: image.lm2:57618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57618) · [sokol_cmdbuf.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-436) · [Адаптер LMX: image.lm2:57618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57618)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6dbac76ff62de967"></a>
## `scb_make_cmdbuf`

создать object cmdbuf

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @scb_cmdbuf_desc` | Описание буфера команд, задающее память и записываемые команды. † |

**Тип результата LMX:** `scb_cmdbuf`.

```c
SOKOL_CMDBUF_API_DECL scb_cmdbuf scb_make_cmdbuf ( const scb_cmdbuf_desc * desc )
```

**Нативный результат:** `scb_cmdbuf`.

**Форма вызова [`scb_make_cmdbuf`](../image.lm2#L58852):**

```lm2
image\gpu\sokol\scb_make_cmdbuf(input_desc)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1270) · [Адаптер LMX: image.lm2:58846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58846)

Источник: [sokol_cmdbuf.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-408) · [Адаптер LMX: image.lm2:58846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58846) · [sokol_cmdbuf.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-409) · [Адаптер LMX: image.lm2:58846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58846) · [sokol_cmdbuf.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-409) · [Адаптер LMX: image.lm2:58846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58846)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_838140879eaa6e1a"></a>
## `scb_query_cmdbuf_info`

запросить свойства текущего командного buffer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |

**Тип результата LMX:** `scb_cmdbuf_info`.

```c
SOKOL_CMDBUF_API_DECL scb_cmdbuf_info scb_query_cmdbuf_info ( scb_cmdbuf cb )
```

**Нативный результат:** `scb_cmdbuf_info`.

**Форма вызова [`scb_query_cmdbuf_info`](../image.lm2#L59383):**

```lm2
image\gpu\sokol\scb_query_cmdbuf_info(input_cb)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1305) · [Адаптер LMX: image.lm2:59377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59377)

Источник: [sokol_cmdbuf.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-444) · [Адаптер LMX: image.lm2:59377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59377) · [sokol_cmdbuf.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-445) · [Адаптер LMX: image.lm2:59377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59377)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7ecd18d74d578286"></a>
## `scb_query_cmdbuf_state`

состояние ресурса command buffer запроса (действительно, неудачно, недействительно)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |

**Тип результата LMX:** `scb_resource_state`.

```c
SOKOL_CMDBUF_API_DECL scb_resource_state scb_query_cmdbuf_state ( scb_cmdbuf cb )
```

**Нативный результат:** `scb_resource_state`.

**Форма вызова [`scb_query_cmdbuf_state`](../image.lm2#L59393):**

```lm2
image\gpu\sokol\scb_query_cmdbuf_state(input_cb)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1299) · [Адаптер LMX: image.lm2:59387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59387)

Источник: [sokol_cmdbuf.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-442) · [Адаптер LMX: image.lm2:59387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59387) · [sokol_cmdbuf.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:59387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59387)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f70805c15cb5d53d"></a>
## `scb_reset`

сбросить записанный command buffer, отбросив его содержимое

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |

```c
SOKOL_CMDBUF_API_DECL void scb_reset ( scb_cmdbuf cb )
```

**Нативный результат:** `void`.

**Форма вызова [`scb_reset`](../image.lm2#L59408):**

```lm2
image\gpu\sokol\scb_reset(input_cb)
```

<a id="worked-capi_f70805c15cb5d53d"></a>
**Пример на LMX · `scb_reset`**

Вызовем `scb_reset` только при изменении настроек.

```lm2
if: settingsChanged
    image\gpu\sokol\scb_reset(cb)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация в заголовке:** [sokol_cmdbuf.h:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1512) · [Адаптер LMX: image.lm2:59397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59397)

Источник: [sokol_cmdbuf.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-414) · [Адаптер LMX: image.lm2:59397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59397) · [sokol_cmdbuf.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-415) · [Адаптер LMX: image.lm2:59397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59397)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f2d045ae349cc935"></a>
## `scb_setup`

настройка sokol-cmdbuf

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @scb_desc` | Настройки подсистемы буферов команд, выделения памяти и журналирования. † |

```c
SOKOL_CMDBUF_API_DECL void scb_setup ( const scb_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`scb_setup`](../image.lm2#L58862):**

```lm2
image\gpu\sokol\scb_setup(input_desc)
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1254) · [Адаптер LMX: image.lm2:58857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58857)

Источник: [sokol_cmdbuf.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-403) · [Адаптер LMX: image.lm2:58857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58857) · [sokol_cmdbuf.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-404) · [Адаптер LMX: image.lm2:58857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58857) · [sokol_cmdbuf.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-404) · [Адаптер LMX: image.lm2:58857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58857)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2688487161835955"></a>
## `scb_shutdown`

завершение работы sokol-cmdbuf

### Аргументы

Без аргументов.

```c
SOKOL_CMDBUF_API_DECL void scb_shutdown ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`scb_shutdown`](../image.lm2#L58598):**

```lm2
image\gpu\sokol\scb_shutdown()
```

**Реализация в заголовке:** [sokol_cmdbuf.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1263) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_cmdbuf.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-405) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_cmdbuf.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-406) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_9473501d55c3ffb2"></a>
## `scb_submit`

отправить командный buffer в sokol-gfx и перемотать командный buffer (вызов внутри прохода sokol-gfx)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Буфер записанных графических команд и состояний рисования. † |

```c
SOKOL_CMDBUF_API_DECL void scb_submit ( scb_cmdbuf cb )
```

**Нативный результат:** `void`.

**Форма вызова [`scb_submit`](../image.lm2#L59414):**

```lm2
image\gpu\sokol\scb_submit(input_cb)
```

<a id="worked-capi_9473501d55c3ffb2"></a>
**Пример на LMX · `scb_submit`**

Посчитаем вызовы `scb_submit` при обработке очередного элемента.

```lm2
if: hasItem
    image\gpu\sokol\scb_submit(cb)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [sokol_cmdbuf.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1445) · [Адаптер LMX: image.lm2:59397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59397)

Источник: [sokol_cmdbuf.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-412) · [Адаптер LMX: image.lm2:59397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59397) · [sokol_cmdbuf.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-413) · [Адаптер LMX: image.lm2:59397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59397)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1b243b73f44475aa"></a>
## `sdtx_canvas`

установить новый размер виртуального холста в пикселях экрана

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `w` | `float` | Ширина прямоугольной области рисования. † |
| `h` | `float` | Высота прямоугольной области рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_canvas ( float w , float h )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_canvas`](../image.lm2#L56586):**

```lm2
image\gpu\sokol\sdtx_canvas(input_w input_h)
```

**Реализация в заголовке:** [sokol_debugtext.h:4522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4522) · [Адаптер LMX: image.lm2:56579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56579)

Источник: [sokol_debugtext.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-727) · [Адаптер LMX: image.lm2:56579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56579) · [sokol_debugtext.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-728) · [Адаптер LMX: image.lm2:56579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56579)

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

**Форма вызова [`sdtx_color1i`](../image.lm2#L61323):**

```lm2
image\gpu\sokol\sdtx_color1i(input_rgba)
```

**Реализация в заголовке:** [sokol_debugtext.h:4649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4649) · [Адаптер LMX: image.lm2:61319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61319)

Источник: [sokol_debugtext.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-748) · [Адаптер LMX: image.lm2:61319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61319)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6bec9442227d3dbe"></a>
## `sdtx_color3b`

установить текущий цвет текста

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `g` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |
| `b` | `uint8_t` | Компонента цвета или упакованное значение цвета для рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color3b ( uint8_t r , uint8_t g , uint8_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_color3b`](../image.lm2#L61409):**

```lm2
image\gpu\sokol\sdtx_color3b(input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_debugtext.h:4617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4617) · [Адаптер LMX: image.lm2:61400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61400)

Источник: [sokol_debugtext.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-743) · [Адаптер LMX: image.lm2:61400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61400) · [sokol_debugtext.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-744) · [Адаптер LMX: image.lm2:61400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61400)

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

**Форма вызова [`sdtx_color3f`](../image.lm2#L56510):**

```lm2
image\gpu\sokol\sdtx_color3f(input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_debugtext.h:4625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4625) · [Адаптер LMX: image.lm2:56502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56502)

Источник: [sokol_debugtext.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-745) · [Адаптер LMX: image.lm2:56502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56502)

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

**Форма вызова [`sdtx_color4b`](../image.lm2#L61468):**

```lm2
image\gpu\sokol\sdtx_color4b(input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_debugtext.h:4633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4633) · [Адаптер LMX: image.lm2:61458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61458)

Источник: [sokol_debugtext.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-746) · [Адаптер LMX: image.lm2:61458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61458)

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

**Форма вызова [`sdtx_color4f`](../image.lm2#L56547):**

```lm2
image\gpu\sokol\sdtx_color4f(input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_debugtext.h:4641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4641) · [Адаптер LMX: image.lm2:56537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56537)

Источник: [sokol_debugtext.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-747) · [Адаптер LMX: image.lm2:56537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56537)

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

**Форма вызова [`sdtx_context_draw`](../image.lm2#L59473):**

```lm2
image\gpu\sokol\sdtx_context_draw(input_ctx)
```

**Реализация в заголовке:** [sokol_debugtext.h:4731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4731) · [Адаптер LMX: image.lm2:59469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59469)

Источник: [sokol_debugtext.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-717) · [Адаптер LMX: image.lm2:59469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59469)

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

**Форма вызова [`sdtx_context_draw_layer`](../image.lm2#L57658):**

```lm2
image\gpu\sokol\sdtx_context_draw_layer(input_ctx input_layer_id)
```

**Реализация в заголовке:** [sokol_debugtext.h:4747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4747) · [Адаптер LMX: image.lm2:57652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57652)

Источник: [sokol_debugtext.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-719) · [Адаптер LMX: image.lm2:57652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57652) · [sokol_debugtext.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-719) · [Адаптер LMX: image.lm2:57652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57652)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_dc4c2b0a6d97fb84"></a>
## `sdtx_crlf`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_crlf ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_crlf`](../image.lm2#L58603):**

```lm2
image\gpu\sokol\sdtx_crlf()
```

**Реализация в заголовке:** [sokol_debugtext.h:4608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4608) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_debugtext.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-741) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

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

**Форма вызова [`sdtx_default_context`](../image.lm2#L58333):**

```lm2
image\gpu\sokol\sdtx_default_context()
```

**Реализация в заголовке:** [sokol_debugtext.h:4501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4501) · [Адаптер LMX: image.lm2:58328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58328)

Источник: [sokol_debugtext.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-713) · [Адаптер LMX: image.lm2:58328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58328)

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

**Форма вызова [`sdtx_destroy_context`](../image.lm2#L59478):**

```lm2
image\gpu\sokol\sdtx_destroy_context(input_ctx)
```

**Реализация в заголовке:** [sokol_debugtext.h:4473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4473) · [Адаптер LMX: image.lm2:59469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59469)

Источник: [sokol_debugtext.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-710) · [Адаптер LMX: image.lm2:59469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59469)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_c338f542c7e21e39"></a>
## `sdtx_draw`

function рисования (вызов внутри прохода рендеринга sokol-gfx)

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_draw ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_draw`](../image.lm2#L58609):**

```lm2
image\gpu\sokol\sdtx_draw()
```

**Реализация в заголовке:** [sokol_debugtext.h:4723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4723) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_debugtext.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-715) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_debugtext.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-716) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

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

**Форма вызова [`sdtx_draw_layer`](../image.lm2#L56919):**

```lm2
image\gpu\sokol\sdtx_draw_layer(input_layer_id)
```

**Реализация в заголовке:** [sokol_debugtext.h:4739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4739) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)

Источник: [sokol_debugtext.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-718) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915) · [sokol_debugtext.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-718) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ef0e67f19d58f34e"></a>
## `sdtx_font`

переключиться на другой шрифт

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font_index` | `int` | Индекс настроенного шрифта отладочного текста. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_font ( int font_index )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_font`](../image.lm2#L56879):**

```lm2
image\gpu\sokol\sdtx_font(input_font_index)
```

**Реализация в заголовке:** [sokol_debugtext.h:4513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4513) · [Адаптер LMX: image.lm2:56874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56874)

Источник: [sokol_debugtext.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-724) · [Адаптер LMX: image.lm2:56874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56874) · [sokol_debugtext.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-725) · [Адаптер LMX: image.lm2:56874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56874) · [sokol_debugtext.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-725) · [Адаптер LMX: image.lm2:56874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56874)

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

**Форма вызова [`sdtx_font_c64`](../image.lm2#L58346):**

```lm2
image\gpu\sokol\sdtx_font_c64()
```

**Реализация в заголовке:** [sokol_debugtext.h:4451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4451) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

Источник: [sokol_debugtext.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-705) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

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

**Форма вызова [`sdtx_font_cpc`](../image.lm2#L58351):**

```lm2
image\gpu\sokol\sdtx_font_cpc()
```

**Реализация в заголовке:** [sokol_debugtext.h:4446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4446) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

Источник: [sokol_debugtext.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-704) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1c124ff15efc715e"></a>
## `sdtx_font_kc853`

встроенные данные шрифта (используйте для заполнения sdtx_desc.font[])

### Аргументы

Без аргументов.

**Тип результата LMX:** `sdtx_font_desc_t`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_kc853 ( void )
```

**Нативный результат:** `sdtx_font_desc_t`.

**Форма вызова [`sdtx_font_kc853`](../image.lm2#L58357):**

```lm2
image\gpu\sokol\sdtx_font_kc853()
```

**Реализация в заголовке:** [sokol_debugtext.h:4431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4431) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

Источник: [sokol_debugtext.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-700) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341) · [sokol_debugtext.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-701) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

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

**Форма вызова [`sdtx_font_kc854`](../image.lm2#L58362):**

```lm2
image\gpu\sokol\sdtx_font_kc854()
```

**Реализация в заголовке:** [sokol_debugtext.h:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4436) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

Источник: [sokol_debugtext.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-702) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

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

**Форма вызова [`sdtx_font_oric`](../image.lm2#L58367):**

```lm2
image\gpu\sokol\sdtx_font_oric()
```

**Реализация в заголовке:** [sokol_debugtext.h:4456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4456) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

Источник: [sokol_debugtext.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-706) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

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

**Форма вызова [`sdtx_font_z1013`](../image.lm2#L58372):**

```lm2
image\gpu\sokol\sdtx_font_z1013()
```

**Реализация в заголовке:** [sokol_debugtext.h:4441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4441) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

Источник: [sokol_debugtext.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-703) · [Адаптер LMX: image.lm2:58341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58341)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_f5daf4dc9ed8cedf"></a>
## `sdtx_get_cleared_fmt_buffer`

Помощник по binding языка: получить внутренний buffer format printf

### Аргументы

Без аргументов.

**Тип результата LMX:** `sdtx_range`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_range sdtx_get_cleared_fmt_buffer ( void )
```

**Нативный результат:** `sdtx_range`.

**Форма вызова [`sdtx_get_cleared_fmt_buffer`](../image.lm2#L58381):**

```lm2
image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
```

<a id="worked-capi_f5daf4dc9ed8cedf"></a>
**Пример на LMX · `sdtx_get_cleared_fmt_buffer`**

Соберём входные данные для `sdtx_get_cleared_fmt_buffer` в одном описании метода.

```lm2
ReadSdtxGetClearedFmtBuffer:
    return: image\gpu\sokol\sdtx_range
    run:
        return: image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
```

При вызове `run` получим значение типа `sdtx_range`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [sokol_debugtext.h:4713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4713) · [Адаптер LMX: image.lm2:58375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58375)

Источник: [sokol_debugtext.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-757) · [Адаптер LMX: image.lm2:58375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58375) · [sokol_debugtext.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-758) · [Адаптер LMX: image.lm2:58375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58375)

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

**Форма вызова [`sdtx_get_context`](../image.lm2#L58338):**

```lm2
image\gpu\sokol\sdtx_get_context()
```

**Реализация в заголовке:** [sokol_debugtext.h:4496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4496) · [Адаптер LMX: image.lm2:58328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58328)

Источник: [sokol_debugtext.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-712) · [Адаптер LMX: image.lm2:58328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58328)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_093d3a6c6fa8a54a"></a>
## `sdtx_home`

function перемещения курсора (относительно начала координат в символьной сетке)

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_home ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_home`](../image.lm2#L58615):**

```lm2
image\gpu\sokol\sdtx_home()
```

**Реализация в заголовке:** [sokol_debugtext.h:4549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4549) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_debugtext.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-733) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_debugtext.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-734) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a201bc2aea883220"></a>
## `sdtx_layer`

переключить слой рендеринга

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `layer_id` | `int` | Слой отладочного текста для выбора или рисования. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_layer ( int layer_id )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_layer`](../image.lm2#L56925):**

```lm2
image\gpu\sokol\sdtx_layer(input_layer_id)
```

**Реализация в заголовке:** [sokol_debugtext.h:4505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4505) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)

Источник: [sokol_debugtext.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-721) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915) · [sokol_debugtext.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-722) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915) · [sokol_debugtext.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-722) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_61786012798584d1"></a>
## `sdtx_make_context`

контекстные function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sdtx_context_desc_t` | Настройки текстового контекста: вместимость текста, размеры холста и форматы целей рисования. † |

**Тип результата LMX:** `sdtx_context`.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_make_context ( const sdtx_context_desc_t * desc )
```

**Нативный результат:** `sdtx_context`.

**Форма вызова [`sdtx_make_context`](../image.lm2#L58874):**

```lm2
image\gpu\sokol\sdtx_make_context(input_desc)
```

**Реализация в заголовке:** [sokol_debugtext.h:4461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4461) · [Адаптер LMX: image.lm2:58867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58867)

Источник: [sokol_debugtext.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-708) · [Адаптер LMX: image.lm2:58867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58867) · [sokol_debugtext.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-709) · [Адаптер LMX: image.lm2:58867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58867) · [sokol_debugtext.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-709) · [Адаптер LMX: image.lm2:58867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58867)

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

**Форма вызова [`sdtx_move`](../image.lm2#L56394):**

```lm2
image\gpu\sokol\sdtx_move(input_dx input_dy)
```

**Реализация в заголовке:** [sokol_debugtext.h:4583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4583) · [Адаптер LMX: image.lm2:56388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56388)

Источник: [sokol_debugtext.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-738) · [Адаптер LMX: image.lm2:56388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56388) · [sokol_debugtext.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-738) · [Адаптер LMX: image.lm2:56388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56388)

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

**Форма вызова [`sdtx_move_x`](../image.lm2#L56402):**

```lm2
image\gpu\sokol\sdtx_move_x(input_dx)
```

**Реализация в заголовке:** [sokol_debugtext.h:4592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4592) · [Адаптер LMX: image.lm2:56398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56398)

Источник: [sokol_debugtext.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-739) · [Адаптер LMX: image.lm2:56398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56398) · [sokol_debugtext.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-739) · [Адаптер LMX: image.lm2:56398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56398)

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

**Форма вызова [`sdtx_move_y`](../image.lm2#L56410):**

```lm2
image\gpu\sokol\sdtx_move_y(input_dy)
```

**Реализация в заголовке:** [sokol_debugtext.h:4600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4600) · [Адаптер LMX: image.lm2:56406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56406)

Источник: [sokol_debugtext.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-740) · [Адаптер LMX: image.lm2:56406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56406) · [sokol_debugtext.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-740) · [Адаптер LMX: image.lm2:56406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56406)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_203dc6b697e9ade7"></a>
## `sdtx_origin`

установить новое начало координат в сетке символов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |
| `y` | `float` | Компонента положения области вывода, отсечения или текстового курсора. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_origin ( float x , float y )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_origin`](../image.lm2#L56605):**

```lm2
image\gpu\sokol\sdtx_origin(input_x input_y)
```

**Реализация в заголовке:** [sokol_debugtext.h:4540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4540) · [Адаптер LMX: image.lm2:56598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598)

Источник: [sokol_debugtext.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-730) · [Адаптер LMX: image.lm2:56598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598) · [sokol_debugtext.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-731) · [Адаптер LMX: image.lm2:56598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598)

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

**Форма вызова [`sdtx_pos`](../image.lm2#L56611):**

```lm2
image\gpu\sokol\sdtx_pos(input_x input_y)
```

**Реализация в заголовке:** [sokol_debugtext.h:4558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4558) · [Адаптер LMX: image.lm2:56598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598)

Источник: [sokol_debugtext.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-735) · [Адаптер LMX: image.lm2:56598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598)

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

**Форма вызова [`sdtx_pos_x`](../image.lm2#L56594):**

```lm2
image\gpu\sokol\sdtx_pos_x(input_x)
```

**Реализация в заголовке:** [sokol_debugtext.h:4567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4567) · [Адаптер LMX: image.lm2:56590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56590)

Источник: [sokol_debugtext.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-736) · [Адаптер LMX: image.lm2:56590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56590)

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

**Форма вызова [`sdtx_pos_y`](../image.lm2#L56841):**

```lm2
image\gpu\sokol\sdtx_pos_y(input_y)
```

**Реализация в заголовке:** [sokol_debugtext.h:4575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4575) · [Адаптер LMX: image.lm2:56837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56837)

Источник: [sokol_debugtext.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-737) · [Адаптер LMX: image.lm2:56837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56837)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_3f19a11d23165678"></a>
## `sdtx_printf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
SOKOL_DEBUGTEXT_API_DECL int sdtx_printf ( const char * fmt , ... ) SOKOL_DEBUGTEXT_PRINTF_ATTR
```

**Нативный результат:** `int`.

**Форма вызова `sdtx_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация в заголовке:** [sokol_debugtext.h:4700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4700) · [Описание LMX: graphics_sokol.lmx:2183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_sokol.lmx&lang=ru#line-2183)

Источник: [sokol_debugtext.h:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-754) · [Описание LMX: graphics_sokol.lmx:2183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_sokol.lmx&lang=ru#line-2183)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0636c408909c897a"></a>
## `sdtx_putc`

рендеринг текста

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `char` | Символ для добавления в отладочный текст. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_putc ( char c )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_putc`](../image.lm2#L56232):**

```lm2
image\gpu\sokol\sdtx_putc(input_c)
```

**Реализация в заголовке:** [sokol_debugtext.h:4657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4657) · [Адаптер LMX: image.lm2:56227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56227)

Источник: [sokol_debugtext.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-750) · [Адаптер LMX: image.lm2:56227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56227) · [sokol_debugtext.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-751) · [Адаптер LMX: image.lm2:56227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56227) · [sokol_debugtext.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-751) · [Адаптер LMX: image.lm2:56227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56227)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_96a532c193633905"></a>
## `sdtx_putr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `len` | `int` | Количество символов, добавляемых из текстового диапазона. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_putr ( const char * str , int len )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_putr`](../image.lm2#L56958):**

```lm2
image\gpu\sokol\sdtx_putr(input_str input_len)
```

**Реализация в заголовке:** [sokol_debugtext.h:4676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4676) · [Адаптер LMX: image.lm2:56952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56952)

Источник: [sokol_debugtext.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-753) · [Адаптер LMX: image.lm2:56952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56952) · [sokol_debugtext.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-753) · [Адаптер LMX: image.lm2:56952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56952)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_0649b9dc2dca3ce5"></a>
## `sdtx_puts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_puts ( const char * str )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_puts`](../image.lm2#L56321):**

```lm2
image\gpu\sokol\sdtx_puts(input_str)
```

**Реализация в заголовке:** [sokol_debugtext.h:4665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4665) · [Адаптер LMX: image.lm2:56305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305)

Источник: [sokol_debugtext.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-752) · [Адаптер LMX: image.lm2:56305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56305)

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

**Форма вызова [`sdtx_set_context`](../image.lm2#L59483):**

```lm2
image\gpu\sokol\sdtx_set_context(input_ctx)
```

**Реализация в заголовке:** [sokol_debugtext.h:4485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4485) · [Адаптер LMX: image.lm2:59469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59469)

Источник: [sokol_debugtext.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-711) · [Адаптер LMX: image.lm2:59469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59469)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_3a78e512e288d930"></a>
## `sdtx_setup`

инициализация/выключение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sdtx_desc_t` | Настройки отладочного текста: шрифты, исходный контекст и ресурсы. † |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_setup ( const sdtx_desc_t * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_setup`](../image.lm2#L58884):**

```lm2
image\gpu\sokol\sdtx_setup(input_desc)
```

**Реализация в заголовке:** [sokol_debugtext.h:4408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4408) · [Адаптер LMX: image.lm2:58879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58879)

Источник: [sokol_debugtext.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-696) · [Адаптер LMX: image.lm2:58879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58879) · [sokol_debugtext.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-697) · [Адаптер LMX: image.lm2:58879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58879) · [sokol_debugtext.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-697) · [Адаптер LMX: image.lm2:58879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58879)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_7dd2b9d55b20b83a"></a>
## `sdtx_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_shutdown ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sdtx_shutdown`](../image.lm2#L58620):**

```lm2
image\gpu\sokol\sdtx_shutdown()
```

**Реализация в заголовке:** [sokol_debugtext.h:4420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4420) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_debugtext.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-698) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_fe3196d5d07f52ad"></a>
## `sdtx_vprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `args` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
SOKOL_DEBUGTEXT_API_DECL int sdtx_vprintf ( const char * fmt , va_list args )
```

**Нативный результат:** `int`.

**Форма вызова [`sdtx_vprintf`](../image.lm2#L56993):**

```lm2
image\gpu\sokol\sdtx_vprintf(input_fmt input_args)
```

**Реализация в заголовке:** [sokol_debugtext.h:4690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4690) · [Адаптер LMX: image.lm2:56986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56986)

Источник: [sokol_debugtext.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-755) · [Адаптер LMX: image.lm2:56986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56986)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_14f001ecf379b527"></a>
## `sfb_destroy_framebuffer`

уничтожить object фреймбуфера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_destroy_framebuffer ( sfb_framebuffer fb )
```

**Нативный результат:** `void`.

**Форма вызова [`sfb_destroy_framebuffer`](../image.lm2#L59583):**

```lm2
image\gpu\sokol\sfb_destroy_framebuffer(input_fb)
```

**Реализация в заголовке:** [sokol_framebuffer.h:5539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5539) · [Адаптер LMX: image.lm2:59578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578)

Источник: [sokol_framebuffer.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-538) · [Адаптер LMX: image.lm2:59578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578) · [sokol_framebuffer.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-539) · [Адаптер LMX: image.lm2:59578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4bb429fb25b09e58"></a>
## `sfb_make_framebuffer`

создать object фреймбуфера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sfb_framebuffer_desc` | Размеры буфера кадра, форматы присоединений и параметры выборок. † |

**Тип результата LMX:** `sfb_framebuffer`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer sfb_make_framebuffer ( const sfb_framebuffer_desc * desc )
```

**Нативный результат:** `sfb_framebuffer`.

**Форма вызова [`sfb_make_framebuffer`](../image.lm2#L58905):**

```lm2
image\gpu\sokol\sfb_make_framebuffer(input_desc)
```

<a id="worked-capi_4bb429fb25b09e58"></a>
**Пример на LMX · `sfb_make_framebuffer`**

Соберём входные данные для `sfb_make_framebuffer` в одном описании метода.

```lm2
ReadSfbMakeFramebuffer:
    const: @image\gpu\sokol\sfb_framebuffer_desc: desc
    return: image\gpu\sokol\sfb_framebuffer
    run:
        return: image\gpu\sokol\sfb_make_framebuffer(desc)
```

При вызове `run` получим значение типа `sfb_framebuffer`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [sokol_framebuffer.h:5526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5526) · [Адаптер LMX: image.lm2:58899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58899)

Источник: [sokol_framebuffer.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-536) · [Адаптер LMX: image.lm2:58899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58899) · [sokol_framebuffer.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-537) · [Адаптер LMX: image.lm2:58899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58899) · [sokol_framebuffer.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-537) · [Адаптер LMX: image.lm2:58899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58899)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_46973499858fb29b"></a>
## `sfb_query_framebuffer_desc`

запросить описание framebuffer с исправленными значениями по умолчанию

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |

**Тип результата LMX:** `sfb_framebuffer_desc`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_desc sfb_query_framebuffer_desc ( sfb_framebuffer fb )
```

**Нативный результат:** `sfb_framebuffer_desc`.

**Форма вызова [`sfb_query_framebuffer_desc`](../image.lm2#L59554):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_desc(input_fb)
```

**Реализация в заголовке:** [sokol_framebuffer.h:5594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5594) · [Адаптер LMX: image.lm2:59548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59548)

Источник: [sokol_framebuffer.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-553) · [Адаптер LMX: image.lm2:59548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59548) · [sokol_framebuffer.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-554) · [Адаптер LMX: image.lm2:59548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59548)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a342b8e63fa0d465"></a>
## `sfb_query_framebuffer_info`

запросить текущие свойства фреймбуфера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |

**Тип результата LMX:** `sfb_framebuffer_info`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_info sfb_query_framebuffer_info ( sfb_framebuffer fb )
```

**Нативный результат:** `sfb_framebuffer_info`.

**Форма вызова [`sfb_query_framebuffer_info`](../image.lm2#L59564):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_info(input_fb)
```

**Реализация в заголовке:** [sokol_framebuffer.h:5560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5560) · [Адаптер LMX: image.lm2:59558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59558)

Источник: [sokol_framebuffer.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-551) · [Адаптер LMX: image.lm2:59558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59558) · [sokol_framebuffer.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-552) · [Адаптер LMX: image.lm2:59558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59558)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_037e1ee040cc35cc"></a>
## `sfb_query_framebuffer_state`

запрос состояния ресурса framebuffer (действителен или недействителен)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |

**Тип результата LMX:** `sfb_resource_state`.

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_resource_state sfb_query_framebuffer_state ( sfb_framebuffer fb )
```

**Нативный результат:** `sfb_resource_state`.

**Форма вызова [`sfb_query_framebuffer_state`](../image.lm2#L59574):**

```lm2
image\gpu\sokol\sfb_query_framebuffer_state(input_fb)
```

**Реализация в заголовке:** [sokol_framebuffer.h:5554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5554) · [Адаптер LMX: image.lm2:59568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59568)

Источник: [sokol_framebuffer.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-549) · [Адаптер LMX: image.lm2:59568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59568) · [sokol_framebuffer.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-550) · [Адаптер LMX: image.lm2:59568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59568)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_28e1fb3c968a5a5c"></a>
## `sfb_render`

рисовать содержимое фреймбуфера с помощью shader по умолчанию (должен вызываться внутри прохода рендеринга sokol-gfx)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_render ( sfb_framebuffer fb )
```

**Нативный результат:** `void`.

**Форма вызова [`sfb_render`](../image.lm2#L59589):**

```lm2
image\gpu\sokol\sfb_render(input_fb)
```

**Реализация в заголовке:** [sokol_framebuffer.h:5708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5708) · [Адаптер LMX: image.lm2:59578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578)

Источник: [sokol_framebuffer.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-544) · [Адаптер LMX: image.lm2:59578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578) · [sokol_framebuffer.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-545) · [Адаптер LMX: image.lm2:59578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59578)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bfc15723a39ef88a"></a>
## `sfb_render_ex`

отрисовать содержимое фреймбуфера с помощью внедренного shader (должен вызываться внутри прохода рендеринга sokol-gfx)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |
| `desc` | `const: @sfb_render_desc` | Параметры вывода буфера кадра, включая целевой прямоугольник и состояние рисования. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_render_ex ( sfb_framebuffer fb , const sfb_render_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sfb_render_ex`](../image.lm2#L57671):**

```lm2
image\gpu\sokol\sfb_render_ex(input_fb input_desc)
```

**Реализация в заголовке:** [sokol_framebuffer.h:5714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5714) · [Адаптер LMX: image.lm2:57663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57663)

Источник: [sokol_framebuffer.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-546) · [Адаптер LMX: image.lm2:57663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57663) · [sokol_framebuffer.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-547) · [Адаптер LMX: image.lm2:57663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57663) · [sokol_framebuffer.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-547) · [Адаптер LMX: image.lm2:57663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57663)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_52e8da7ad0fd667e"></a>
## `sfb_resize`

изменить размер внутренних изображений (без операций, если изменение размера не требуется), вернуть true, когда изображения необходимо создать заново

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |
| `desc` | `const: @sfb_resize_desc` | Дескриптор буфера кадра и новые размеры для изменения размера. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_FRAMEBUFFER_API_DECL bool sfb_resize ( sfb_framebuffer fb , const sfb_resize_desc * desc )
```

**Нативный результат:** `bool`.

**Форма вызова [`sfb_resize`](../image.lm2#L57684):**

```lm2
image\gpu\sokol\sfb_resize(input_fb input_desc)
```

<a id="worked-capi_52e8da7ad0fd667e"></a>
**Пример на LMX · `sfb_resize`**

Сохраним ответ `sfb_resize` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sfb_resize(fb desc)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [sokol_framebuffer.h:5612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5612) · [Адаптер LMX: image.lm2:57676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57676)

Источник: [sokol_framebuffer.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-540) · [Адаптер LMX: image.lm2:57676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57676) · [sokol_framebuffer.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-541) · [Адаптер LMX: image.lm2:57676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57676) · [sokol_framebuffer.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-541) · [Адаптер LMX: image.lm2:57676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57676)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_11c4cd32053f073a"></a>
## `sfb_setup`

настройка сокол-фреймбуфера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sfb_desc` | Настройка помощника буфера кадра: пул ресурсов, выделение памяти и журналирование. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_setup ( const sfb_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sfb_setup`](../image.lm2#L58894):**

```lm2
image\gpu\sokol\sfb_setup(input_desc)
```

**Реализация в заголовке:** [sokol_framebuffer.h:5506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5506) · [Адаптер LMX: image.lm2:58889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58889)

Источник: [sokol_framebuffer.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:58889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58889) · [sokol_framebuffer.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:58889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58889) · [sokol_framebuffer.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:58889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58889)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_277e5712b3f60aaa"></a>
## `sfb_shutdown`

выключение sokol-framebuffer

### Аргументы

Без аргументов.

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_shutdown ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sfb_shutdown`](../image.lm2#L58626):**

```lm2
image\gpu\sokol\sfb_shutdown()
```

**Реализация в заголовке:** [sokol_framebuffer.h:5517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5517) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_framebuffer.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_framebuffer.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-534) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_54a5499b232860c8"></a>
## `sfb_update`

обновить содержимое framebuffer и/или цветовой палитры (должен вызываться вне любого прохода sokol-gfx)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Объект кадрового буфера, объединяющий цели рендеринга. † |
| `desc` | `const: @sfb_update_desc` | Дескриптор буфера кадра и данные пикселей для обновления его изображения. † |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_update ( sfb_framebuffer fb , const sfb_update_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sfb_update`](../image.lm2#L57696):**

```lm2
image\gpu\sokol\sfb_update(input_fb input_desc)
```

**Реализация в заголовке:** [sokol_framebuffer.h:5648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5648) · [Адаптер LMX: image.lm2:57689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57689)

Источник: [sokol_framebuffer.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-542) · [Адаптер LMX: image.lm2:57689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57689) · [sokol_framebuffer.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-543) · [Адаптер LMX: image.lm2:57689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57689) · [sokol_framebuffer.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-543) · [Адаптер LMX: image.lm2:57689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57689)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_29e32547e7c87923"></a>
## `sfetch_bind_buffer`

привязать buffer данных к запросу (запрос в настоящее время не должен иметь привязки к buffer, должен вызываться из callback ответа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |
| `buffer` | `sfetch_range_t` | Область памяти для получения загружаемых данных файла. † |

```c
SOKOL_FETCH_API_DECL void sfetch_bind_buffer ( sfetch_handle_t h , sfetch_range_t buffer )
```

**Нативный результат:** `void`.

**Форма вызова [`sfetch_bind_buffer`](../image.lm2#L57709):**

```lm2
image\gpu\sokol\sfetch_bind_buffer(input_h input_buffer)
```

**Реализация в заголовке:** [sokol_fetch.h:2748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2748) · [Адаптер LMX: image.lm2:57701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57701)

Источник: [sokol_fetch.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1105) · [Адаптер LMX: image.lm2:57701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57701) · [sokol_fetch.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1106) · [Адаптер LMX: image.lm2:57701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57701) · [sokol_fetch.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1106) · [Адаптер LMX: image.lm2:57701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57701)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_1d1d0999cd245bf5"></a>
## `sfetch_cancel`

отменить запрос, который находится в стадии выполнения (вызовет callback ответа с помощью .cancelled + .finished)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |

```c
SOKOL_FETCH_API_DECL void sfetch_cancel ( sfetch_handle_t h )
```

**Нативный результат:** `void`.

**Форма вызова [`sfetch_cancel`](../image.lm2#L59700):**

```lm2
image\gpu\sokol\sfetch_cancel(input_h)
```

**Реализация в заголовке:** [sokol_fetch.h:2795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2795) · [Адаптер LMX: image.lm2:59695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59695)

Источник: [sokol_fetch.h:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1109) · [Адаптер LMX: image.lm2:59695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59695) · [sokol_fetch.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1110) · [Адаптер LMX: image.lm2:59695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59695)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d57e6fa33b499ea4"></a>
## `sfetch_continue`

продолжить приостановленный запрос

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |

```c
SOKOL_FETCH_API_DECL void sfetch_continue ( sfetch_handle_t h )
```

**Нативный результат:** `void`.

**Форма вызова [`sfetch_continue`](../image.lm2#L59706):**

```lm2
image\gpu\sokol\sfetch_continue(input_h)
```

**Реализация в заголовке:** [sokol_fetch.h:2785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2785) · [Адаптер LMX: image.lm2:59695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59695)

Источник: [sokol_fetch.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1113) · [Адаптер LMX: image.lm2:59695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59695) · [sokol_fetch.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1114) · [Адаптер LMX: image.lm2:59695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59695)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e030d28b9a93e786"></a>
## `sfetch_desc`

получить структуру desc, переданную в sfetch_setup()

### Аргументы

Без аргументов.

**Тип результата LMX:** `sfetch_desc_t`.

```c
SOKOL_FETCH_API_DECL sfetch_desc_t sfetch_desc ( void )
```

**Нативный результат:** `sfetch_desc_t`.

**Форма вызова [`sfetch_desc`](../image.lm2#L58390):**

```lm2
image\gpu\sokol\sfetch_desc()
```

**Реализация в заголовке:** [sokol_fetch.h:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2679) · [Адаптер LMX: image.lm2:58384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58384)

Источник: [sokol_fetch.h:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1091) · [Адаптер LMX: image.lm2:58384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58384) · [sokol_fetch.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1092) · [Адаптер LMX: image.lm2:58384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58384)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_c816a048b9fc50a1"></a>
## `sfetch_dowork`

выполняет покадровую работу, перемещает запросы в thread IO и из них, а также вызывает callback ответов

### Аргументы

Без аргументов.

```c
SOKOL_FETCH_API_DECL void sfetch_dowork ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sfetch_dowork`](../image.lm2#L58632):**

```lm2
image\gpu\sokol\sfetch_dowork()
```

**Реализация в заголовке:** [sokol_fetch.h:2729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2729) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_fetch.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1102) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_fetch.h:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1103) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a423a31cacd78c04"></a>
## `sfetch_handle_valid`

вернуть true, если handle действителен *и* запрос активен

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |

**Тип результата LMX:** `native_bool`.

```c
SOKOL_FETCH_API_DECL bool sfetch_handle_valid ( sfetch_handle_t h )
```

**Нативный результат:** `bool`.

**Форма вызова [`sfetch_handle_valid`](../image.lm2#L59680):**

```lm2
image\gpu\sokol\sfetch_handle_valid(input_h)
```

<a id="worked-capi_a423a31cacd78c04"></a>
**Пример на LMX · `sfetch_handle_valid`**

Сохраним ответ `sfetch_handle_valid` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sfetch_handle_valid(h)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [sokol_fetch.h:2693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2693) · [Адаптер LMX: image.lm2:59674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59674)

Источник: [sokol_fetch.h:1100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1100) · [Адаптер LMX: image.lm2:59674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59674) · [sokol_fetch.h:1101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1101) · [Адаптер LMX: image.lm2:59674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59674)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_cd4725b56a252026"></a>
## `sfetch_max_path`

вернуть значение значения конфигурации реализации SFETCH_MAX_PATH

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_FETCH_API_DECL int sfetch_max_path ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sfetch_max_path`](../image.lm2#L58181):**

```lm2
image\gpu\sokol\sfetch_max_path()
```

**Реализация в заголовке:** [sokol_fetch.h:2689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2689) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

Источник: [sokol_fetch.h:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1095) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133) · [sokol_fetch.h:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1096) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_335889a590959b85"></a>
## `sfetch_max_userdata_bytes`

вернуть максимальный размер пользовательских данных в byte (SFETCH_MAX_USERDATA_UINT64 * sizeof(uint64_t))

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_FETCH_API_DECL int sfetch_max_userdata_bytes ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sfetch_max_userdata_bytes`](../image.lm2#L58187):**

```lm2
image\gpu\sokol\sfetch_max_userdata_bytes()
```

**Реализация в заголовке:** [sokol_fetch.h:2685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2685) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

Источник: [sokol_fetch.h:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1093) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133) · [sokol_fetch.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1094) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_33535e37564a56ae"></a>
## `sfetch_pause`

приостановить запрос (будет вызывать callback ответа каждый frame с .paused)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |

```c
SOKOL_FETCH_API_DECL void sfetch_pause ( sfetch_handle_t h )
```

**Нативный результат:** `void`.

**Форма вызова [`sfetch_pause`](../image.lm2#L59712):**

```lm2
image\gpu\sokol\sfetch_pause(input_h)
```

**Реализация в заголовке:** [sokol_fetch.h:2775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2775) · [Адаптер LMX: image.lm2:59695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59695)

Источник: [sokol_fetch.h:1111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1111) · [Адаптер LMX: image.lm2:59695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59695) · [sokol_fetch.h:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1112) · [Адаптер LMX: image.lm2:59695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59695)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_284b03b8528bb0ac"></a>
## `sfetch_send`

отправить запрос на выборку, получить handle для обратного запроса

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `request` | `const: @sfetch_request_t` | Асинхронный запрос файла, задающий путь, диапазон, буфер и функцию обратного вызова. † |

**Тип результата LMX:** `sfetch_handle_t`.

```c
SOKOL_FETCH_API_DECL sfetch_handle_t sfetch_send ( const sfetch_request_t * request )
```

**Нативный результат:** `sfetch_handle_t`.

**Форма вызова [`sfetch_send`](../image.lm2#L58927):**

```lm2
image\gpu\sokol\sfetch_send(input_request)
```

**Реализация в заголовке:** [sokol_fetch.h:2703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2703) · [Адаптер LMX: image.lm2:58921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58921)

Источник: [sokol_fetch.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1098) · [Адаптер LMX: image.lm2:58921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58921) · [sokol_fetch.h:1099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1099) · [Адаптер LMX: image.lm2:58921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58921) · [sokol_fetch.h:1099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1099) · [Адаптер LMX: image.lm2:58921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58921)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4d0aa44ade260cb3"></a>
## `sfetch_setup`

настройка sokol-fetch (может вызываться в нескольких thread)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sfetch_desc_t` | Ограничения асинхронной загрузки, число каналов и линий, параметры памяти и журнала. † |

```c
SOKOL_FETCH_API_DECL void sfetch_setup ( const sfetch_desc_t * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sfetch_setup`](../image.lm2#L58916):**

```lm2
image\gpu\sokol\sfetch_setup(input_desc)
```

**Реализация в заголовке:** [sokol_fetch.h:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2630) · [Адаптер LMX: image.lm2:58910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58910)

Источник: [sokol_fetch.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1085) · [Адаптер LMX: image.lm2:58910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58910) · [sokol_fetch.h:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1086) · [Адаптер LMX: image.lm2:58910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58910) · [sokol_fetch.h:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1086) · [Адаптер LMX: image.lm2:58910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58910)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_6ac27dcbe143a197"></a>
## `sfetch_shutdown`

отказаться от context sokol-fetch

### Аргументы

Без аргументов.

```c
SOKOL_FETCH_API_DECL void sfetch_shutdown ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sfetch_shutdown`](../image.lm2#L58638):**

```lm2
image\gpu\sokol\sfetch_shutdown()
```

**Реализация в заголовке:** [sokol_fetch.h:2658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2658) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_fetch.h:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1087) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_fetch.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1088) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a7de266250cd401c"></a>
## `sfetch_unbind_buffer`

очищает «binding buffer» запроса, возвращает pointer предыдущего buffer (может быть 0), должен вызываться из callback ответа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Дескриптор асинхронного запроса загрузки ресурса. † |

**Тип результата LMX:** `@`.

```c
SOKOL_FETCH_API_DECL void * sfetch_unbind_buffer ( sfetch_handle_t h )
```

**Нативный результат:** `void *`.

**Форма вызова [`sfetch_unbind_buffer`](../image.lm2#L59691):**

```lm2
image\gpu\sokol\sfetch_unbind_buffer(input_h)
```

**Реализация в заголовке:** [sokol_fetch.h:2760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2760) · [Адаптер LMX: image.lm2:59684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59684)

Источник: [sokol_fetch.h:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1107) · [Адаптер LMX: image.lm2:59684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59684) · [sokol_fetch.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1108) · [Адаптер LMX: image.lm2:59684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59684)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_4d8a6f54865540f1"></a>
## `sfetch_valid`

вернуть true, если sokol-fetch настроен

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_FETCH_API_DECL bool sfetch_valid ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sfetch_valid`](../image.lm2#L58255):**

```lm2
image\gpu\sokol\sfetch_valid()
```

**Реализация в заголовке:** [sokol_fetch.h:2674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2674) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

Источник: [sokol_fetch.h:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1089) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201) · [sokol_fetch.h:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1090) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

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

**Форма вызова [`sg_add_commit_listener`](../image.lm2#L59940):**

```lm2
image\gpu\sokol\sg_add_commit_listener(input_listener)
```

<a id="worked-capi_b1cea3acbd560b9f"></a>
**Пример на LMX · `sg_add_commit_listener`**

Сохраним ответ `sg_add_commit_listener` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sg_add_commit_listener(listener)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [sokol_gfx.h:30119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30119) · [Адаптер LMX: image.lm2:59935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59935)

Источник: [sokol_gfx.h:6293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6293) · [Адаптер LMX: image.lm2:59935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59935) · [sokol_gfx.h:6293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6293) · [Адаптер LMX: image.lm2:59935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59935)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6293 (sokol: sg_add_commit_listener)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6293) · [Адаптер LMX: image.lm2:59935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59935)


<a id="method-capi_09738acafa7e4d1a"></a>
## `sg_alloc_buffer`

отдельное распределение и инициализация ресурсов (для асинхронной настройки)

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_buffer`.

```c
SOKOL_GFX_API_DECL sg_buffer sg_alloc_buffer ( void )
```

**Нативный результат:** `sg_buffer`.

**Форма вызова [`sg_alloc_buffer`](../image.lm2#L58414):**

```lm2
image\gpu\sokol\sg_alloc_buffer()
```

**Реализация в заголовке:** [sokol_gfx.h:28915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28915) · [Адаптер LMX: image.lm2:58408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58408)

Источник: [sokol_gfx.h:6390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6390) · [Адаптер LMX: image.lm2:58408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58408) · [sokol_gfx.h:6391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6391) · [Адаптер LMX: image.lm2:58408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58408)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6391 (sokol: sg_alloc_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6391) · [Адаптер LMX: image.lm2:58408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58408)


<a id="method-capi_8c88be59670521a9"></a>
## `sg_alloc_image`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_image`.

```c
SOKOL_GFX_API_DECL sg_image sg_alloc_image ( void )
```

**Нативный результат:** `sg_image`.

**Форма вызова [`sg_alloc_image`](../image.lm2#L58447):**

```lm2
image\gpu\sokol\sg_alloc_image()
```

**Реализация в заголовке:** [sokol_gfx.h:28922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28922) · [Адаптер LMX: image.lm2:58442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58442)

Источник: [sokol_gfx.h:6392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6392) · [Адаптер LMX: image.lm2:58442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58442)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6392 (sokol: sg_alloc_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6392) · [Адаптер LMX: image.lm2:58442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58442)


<a id="method-capi_1f290f1c1e6f4239"></a>
## `sg_alloc_pipeline`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_pipeline`.

```c
SOKOL_GFX_API_DECL sg_pipeline sg_alloc_pipeline ( void )
```

**Нативный результат:** `sg_pipeline`.

**Форма вызова [`sg_alloc_pipeline`](../image.lm2#L58471):**

```lm2
image\gpu\sokol\sg_alloc_pipeline()
```

**Реализация в заголовке:** [sokol_gfx.h:28943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28943) · [Адаптер LMX: image.lm2:58466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58466)

Источник: [sokol_gfx.h:6395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6395) · [Адаптер LMX: image.lm2:58466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58466)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6395 (sokol: sg_alloc_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6395) · [Адаптер LMX: image.lm2:58466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58466)


<a id="method-capi_7a597791f21655cb"></a>
## `sg_alloc_sampler`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_sampler`.

```c
SOKOL_GFX_API_DECL sg_sampler sg_alloc_sampler ( void )
```

**Нативный результат:** `sg_sampler`.

**Форма вызова [`sg_alloc_sampler`](../image.lm2#L58479):**

```lm2
image\gpu\sokol\sg_alloc_sampler()
```

**Реализация в заголовке:** [sokol_gfx.h:28929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28929) · [Адаптер LMX: image.lm2:58474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58474)

Источник: [sokol_gfx.h:6393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6393) · [Адаптер LMX: image.lm2:58474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58474)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6393 (sokol: sg_alloc_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6393) · [Адаптер LMX: image.lm2:58474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58474)


<a id="method-capi_7782fbd68a4798e7"></a>
## `sg_alloc_shader`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_shader`.

```c
SOKOL_GFX_API_DECL sg_shader sg_alloc_shader ( void )
```

**Нативный результат:** `sg_shader`.

**Форма вызова [`sg_alloc_shader`](../image.lm2#L58487):**

```lm2
image\gpu\sokol\sg_alloc_shader()
```

**Реализация в заголовке:** [sokol_gfx.h:28936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28936) · [Адаптер LMX: image.lm2:58482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58482)

Источник: [sokol_gfx.h:6394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6394) · [Адаптер LMX: image.lm2:58482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58482)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6394 (sokol: sg_alloc_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6394) · [Адаптер LMX: image.lm2:58482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58482)


<a id="method-capi_20c05f0bb70312b2"></a>
## `sg_alloc_view`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_view`.

```c
SOKOL_GFX_API_DECL sg_view sg_alloc_view ( void )
```

**Нативный результат:** `sg_view`.

**Форма вызова [`sg_alloc_view`](../image.lm2#L58511):**

```lm2
image\gpu\sokol\sg_alloc_view()
```

**Реализация в заголовке:** [sokol_gfx.h:28950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28950) · [Адаптер LMX: image.lm2:58506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58506)

Источник: [sokol_gfx.h:6396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6396) · [Адаптер LMX: image.lm2:58506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58506)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6396 (sokol: sg_alloc_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6396) · [Адаптер LMX: image.lm2:58506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58506)


<a id="method-capi_5ef6423c728e1edd"></a>
## `sg_apply_bindings`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bindings` | `const: @sg_bindings` | Графические привязки буферов вершин и индексов, изображений и сэмплеров. † |

```c
SOKOL_GFX_API_DECL void sg_apply_bindings ( const sg_bindings * bindings )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_apply_bindings`](../image.lm2#L58936):**

```lm2
image\gpu\sokol\sg_apply_bindings(input_bindings)
```

**Реализация в заголовке:** [sokol_gfx.h:29628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29628) · [Адаптер LMX: image.lm2:58932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58932)

Источник: [sokol_gfx.h:6317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6317) · [Адаптер LMX: image.lm2:58932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58932)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6317 (sokol: sg_apply_bindings)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6317) · [Адаптер LMX: image.lm2:58932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58932)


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

**Форма вызова [`sg_apply_pipeline`](../image.lm2#L60473):**

```lm2
image\gpu\sokol\sg_apply_pipeline(input_pip)
```

**Реализация в заголовке:** [sokol_gfx.h:29604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29604) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)

Источник: [sokol_gfx.h:6316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6316) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6316 (sokol: sg_apply_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6316) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)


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

**Форма вызова [`sg_apply_scissor_rect`](../image.lm2#L57331):**

```lm2
image\gpu\sokol\sg_apply_scissor_rect(input_x input_y input_width input_height input_origin_top_left)
```

**Реализация в заголовке:** [sokol_gfx.h:29585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29585) · [Адаптер LMX: image.lm2:57319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57319)

Источник: [sokol_gfx.h:6314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6314) · [Адаптер LMX: image.lm2:57319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57319)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6314 (sokol: sg_apply_scissor_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6314) · [Адаптер LMX: image.lm2:57319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57319)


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

**Форма вызова [`sg_apply_scissor_rectf`](../image.lm2#L57102):**

```lm2
image\gpu\sokol\sg_apply_scissor_rectf(input_x input_y input_width input_height input_origin_top_left)
```

**Реализация в заголовке:** [sokol_gfx.h:29600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29600) · [Адаптер LMX: image.lm2:57090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57090)

Источник: [sokol_gfx.h:6315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6315) · [Адаптер LMX: image.lm2:57090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57090)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6315 (sokol: sg_apply_scissor_rectf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6315) · [Адаптер LMX: image.lm2:57090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57090)


<a id="method-capi_1f513f20dc749dec"></a>
## `sg_apply_uniforms`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ub_slot` | `int` | Слот блока uniform-параметров шейдера для передаваемых данных. † |
| `data` | `const: @sg_range` | Описание области памяти с адресом и размером. † |

```c
SOKOL_GFX_API_DECL void sg_apply_uniforms ( int ub_slot , const sg_range * data )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_apply_uniforms`](../image.lm2#L57367):**

```lm2
image\gpu\sokol\sg_apply_uniforms(input_ub_slot input_data)
```

**Реализация в заголовке:** [sokol_gfx.h:29711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29711) · [Адаптер LMX: image.lm2:57361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57361)

Источник: [sokol_gfx.h:6318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6318) · [Адаптер LMX: image.lm2:57361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57361) · [sokol_gfx.h:6318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6318) · [Адаптер LMX: image.lm2:57361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57361)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6318 (sokol: sg_apply_uniforms)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6318) · [Адаптер LMX: image.lm2:57361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57361)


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

**Форма вызова [`sg_apply_viewport`](../image.lm2#L57340):**

```lm2
image\gpu\sokol\sg_apply_viewport(input_x input_y input_width input_height input_origin_top_left)
```

**Реализация в заголовке:** [sokol_gfx.h:29566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29566) · [Адаптер LMX: image.lm2:57319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57319)

Источник: [sokol_gfx.h:6312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6312) · [Адаптер LMX: image.lm2:57319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57319)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6312 (sokol: sg_apply_viewport)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6312) · [Адаптер LMX: image.lm2:57319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57319)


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

**Форма вызова [`sg_apply_viewportf`](../image.lm2#L57111):**

```lm2
image\gpu\sokol\sg_apply_viewportf(input_x input_y input_width input_height input_origin_top_left)
```

**Реализация в заголовке:** [sokol_gfx.h:29581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29581) · [Адаптер LMX: image.lm2:57090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57090)

Источник: [sokol_gfx.h:6313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6313) · [Адаптер LMX: image.lm2:57090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57090)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6313 (sokol: sg_apply_viewportf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6313) · [Адаптер LMX: image.lm2:57090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57090)


<a id="method-capi_083a7f9f856384e9"></a>
## `sg_begin_pass`

function рендеринга и вычисления

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pass` | `const: @sg_pass` | Присоединения прохода рисования, действия очистки/загрузки и выбор цепочки вывода. † |

```c
SOKOL_GFX_API_DECL void sg_begin_pass ( const sg_pass * pass )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_begin_pass`](../image.lm2#L59027):**

```lm2
image\gpu\sokol\sg_begin_pass(input_pass)
```

**Реализация в заголовке:** [sokol_gfx.h:29521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29521) · [Адаптер LMX: image.lm2:59022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59022)

Источник: [sokol_gfx.h:6310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6310) · [Адаптер LMX: image.lm2:59022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59022) · [sokol_gfx.h:6311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6311) · [Адаптер LMX: image.lm2:59022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59022) · [sokol_gfx.h:6311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6311) · [Адаптер LMX: image.lm2:59022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59022)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6311 (sokol: sg_begin_pass)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6311) · [Адаптер LMX: image.lm2:59022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59022)


<a id="method-capi_f135ca15f0fa0ae5"></a>
## `sg_color_lerp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `color_a` | `const: @sg_color` | Значение цвета RGBA. † |
| `color_b` | `const: @sg_color` | Значение цвета RGBA. † |
| `amount` | `float` | Коэффициент интерполяции между двумя исходными цветами. † |

**Тип результата LMX:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_lerp ( const sg_color * color_a , const sg_color * color_b , float amount )
```

**Нативный результат:** `sg_color`.

**Форма вызова [`sg_color_lerp`](../image.lm2#L57393):**

```lm2
image\gpu\sokol\sg_color_lerp(input_color_a input_color_b input_amount)
```

**Реализация в заголовке:** [sokol_color.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1114) · [Адаптер LMX: image.lm2:57384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384)

Источник: [sokol_color.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-157) · [Адаптер LMX: image.lm2:57384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384) · [sokol_color.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-157) · [Адаптер LMX: image.lm2:57384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_47d704b9cc76d005"></a>
## `sg_color_lerp_precise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `color_a` | `const: @sg_color` | Значение цвета RGBA. † |
| `color_b` | `const: @sg_color` | Значение цвета RGBA. † |
| `amount` | `float` | Коэффициент интерполяции между двумя исходными цветами. † |

**Тип результата LMX:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_lerp_precise ( const sg_color * color_a , const sg_color * color_b , float amount )
```

**Нативный результат:** `sg_color`.

**Форма вызова [`sg_color_lerp_precise`](../image.lm2#L57400):**

```lm2
image\gpu\sokol\sg_color_lerp_precise(input_color_a input_color_b input_amount)
```

**Реализация в заголовке:** [sokol_color.h:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1126) · [Адаптер LMX: image.lm2:57384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384)

Источник: [sokol_color.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:57384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384) · [sokol_color.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:57384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_487ac5882f456983"></a>
## `sg_color_multiply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `color` | `const: @sg_color` | Значение цвета RGBA. † |
| `scale` | `float` | Скалярный множитель компонент исходного цвета. † |

**Тип результата LMX:** `sg_color`.

```c
SOKOL_COLOR_API_DECL sg_color sg_color_multiply ( const sg_color * color , float scale )
```

**Нативный результат:** `sg_color`.

**Форма вызова [`sg_color_multiply`](../image.lm2#L57379):**

```lm2
image\gpu\sokol\sg_color_multiply(input_color input_scale)
```

**Реализация в заголовке:** [sokol_color.h:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1138) · [Адаптер LMX: image.lm2:57372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57372)

Источник: [sokol_color.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-159) · [Адаптер LMX: image.lm2:57372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57372) · [sokol_color.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-159) · [Адаптер LMX: image.lm2:57372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57372)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e1680854d18b5ae7"></a>
## `sg_commit`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_commit ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_commit`](../image.lm2#L58643):**

```lm2
image\gpu\sokol\sg_commit()
```

**Реализация в заголовке:** [sokol_gfx.h:29857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29857) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gfx.h:6325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6325) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6325 (sokol: sg_commit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6325) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_d8914ac9086374e8"></a>
## `sg_copy_buffer_to_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_copy_buffer_to_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_copy_buffer_to_buffer ( const sg_copy_buffer_to_buffer_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_copy_buffer_to_buffer`](../image.lm2#L58967):**

```lm2
image\gpu\sokol\sg_copy_buffer_to_buffer(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:30002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30002) · [Адаптер LMX: image.lm2:58962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58962)

Источник: [sokol_gfx.h:6334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6334) · [Адаптер LMX: image.lm2:58962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58962)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6334 (sokol: sg_copy_buffer_to_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6334) · [Адаптер LMX: image.lm2:58962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58962)


<a id="method-capi_c78ffec26a83a3f8"></a>
## `sg_copy_buffer_to_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_copy_buffer_to_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_copy_buffer_to_image ( const sg_copy_buffer_to_image_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_copy_buffer_to_image`](../image.lm2#L58977):**

```lm2
image\gpu\sokol\sg_copy_buffer_to_image(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:30031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30031) · [Адаптер LMX: image.lm2:58972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58972)

Источник: [sokol_gfx.h:6335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6335) · [Адаптер LMX: image.lm2:58972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58972)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6335 (sokol: sg_copy_buffer_to_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6335) · [Адаптер LMX: image.lm2:58972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58972)


<a id="method-capi_9ae0a1c3111dc8ee"></a>
## `sg_copy_image_to_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_copy_image_to_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_copy_image_to_image ( const sg_copy_image_to_image_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_copy_image_to_image`](../image.lm2#L58987):**

```lm2
image\gpu\sokol\sg_copy_image_to_image(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:30067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30067) · [Адаптер LMX: image.lm2:58982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58982)

Источник: [sokol_gfx.h:6336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6336) · [Адаптер LMX: image.lm2:58982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58982)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6336 (sokol: sg_copy_image_to_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6336) · [Адаптер LMX: image.lm2:58982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58982)


<a id="method-capi_6327a15c0ca548e6"></a>
## `sg_d3d11_device`

D3D11: вернуть ID3D11Device

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_d3d11_device ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sg_d3d11_device`](../image.lm2#L58034):**

```lm2
image\gpu\sokol\sg_d3d11_device()
```

**Реализация в заголовке:** [sokol_gfx.h:30548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30548) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_gfx.h:6546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6546) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6547) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6547 (sokol: sg_d3d11_device)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6547) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_ff2fbfe62da9a483"></a>
## `sg_d3d11_device_context`

D3D11: вернуть ID3D11DeviceContext

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_d3d11_device_context ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sg_d3d11_device_context`](../image.lm2#L58040):**

```lm2
image\gpu\sokol\sg_d3d11_device_context()
```

**Реализация в заголовке:** [sokol_gfx.h:30556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30556) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_gfx.h:6548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6548) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6549) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6549 (sokol: sg_d3d11_device_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6549) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_50a0653fa3bea8e9"></a>
## `sg_d3d11_query_buffer_info`

D3D11: получить object ресурсов внутреннего buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_d3d11_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_buffer_info sg_d3d11_query_buffer_info ( sg_buffer buf )
```

**Нативный результат:** `sg_d3d11_buffer_info`.

**Форма вызова [`sg_d3d11_query_buffer_info`](../image.lm2#L59802):**

```lm2
image\gpu\sokol\sg_d3d11_query_buffer_info(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:30564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30564) · [Адаптер LMX: image.lm2:59796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59796)

Источник: [sokol_gfx.h:6550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6550) · [Адаптер LMX: image.lm2:59796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59796) · [sokol_gfx.h:6551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6551) · [Адаптер LMX: image.lm2:59796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59796)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6551 (sokol: sg_d3d11_query_buffer_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6551) · [Адаптер LMX: image.lm2:59796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59796)


<a id="method-capi_ca06fc0762145145"></a>
## `sg_d3d11_query_image_info`

D3D11: получить внутренние object ресурсов изображения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_d3d11_image_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_image_info sg_d3d11_query_image_info ( sg_image img )
```

**Нативный результат:** `sg_d3d11_image_info`.

**Форма вызова [`sg_d3d11_query_image_info`](../image.lm2#L60165):**

```lm2
image\gpu\sokol\sg_d3d11_query_image_info(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30578) · [Адаптер LMX: image.lm2:60159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60159)

Источник: [sokol_gfx.h:6552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6552) · [Адаптер LMX: image.lm2:60159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60159) · [sokol_gfx.h:6553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6553) · [Адаптер LMX: image.lm2:60159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60159)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6553 (sokol: sg_d3d11_query_image_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6553) · [Адаптер LMX: image.lm2:60159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60159)


<a id="method-capi_fc6dbc9febb90a87"></a>
## `sg_d3d11_query_pipeline_info`

D3D11: получить object ресурсов внутреннего конвейера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

**Тип результата LMX:** `sg_d3d11_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_pipeline_info sg_d3d11_query_pipeline_info ( sg_pipeline pip )
```

**Нативный результат:** `sg_d3d11_pipeline_info`.

**Форма вызова [`sg_d3d11_query_pipeline_info`](../image.lm2#L60418):**

```lm2
image\gpu\sokol\sg_d3d11_query_pipeline_info(input_pip)
```

**Реализация в заголовке:** [sokol_gfx.h:30626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30626) · [Адаптер LMX: image.lm2:60412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60412)

Источник: [sokol_gfx.h:6558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6558) · [Адаптер LMX: image.lm2:60412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60412) · [sokol_gfx.h:6559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6559) · [Адаптер LMX: image.lm2:60412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60412)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6559 (sokol: sg_d3d11_query_pipeline_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6559) · [Адаптер LMX: image.lm2:60412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60412)


<a id="method-capi_afee6860332f9683"></a>
## `sg_d3d11_query_sampler_info`

D3D11: получить внутренние object ресурсов сэмплера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

**Тип результата LMX:** `sg_d3d11_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_sampler_info sg_d3d11_query_sampler_info ( sg_sampler smp )
```

**Нативный результат:** `sg_d3d11_sampler_info`.

**Форма вызова [`sg_d3d11_query_sampler_info`](../image.lm2#L60584):**

```lm2
image\gpu\sokol\sg_d3d11_query_sampler_info(input_smp)
```

**Реализация в заголовке:** [sokol_gfx.h:30594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30594) · [Адаптер LMX: image.lm2:60578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60578)

Источник: [sokol_gfx.h:6554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6554) · [Адаптер LMX: image.lm2:60578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60578) · [sokol_gfx.h:6555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6555) · [Адаптер LMX: image.lm2:60578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60578)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6555 (sokol: sg_d3d11_query_sampler_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6555) · [Адаптер LMX: image.lm2:60578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60578)


<a id="method-capi_fc09662a54efe2c2"></a>
## `sg_d3d11_query_shader_info`

D3D11: получить внутренние object ресурсов shader.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

**Тип результата LMX:** `sg_d3d11_shader_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_shader_info sg_d3d11_query_shader_info ( sg_shader shd )
```

**Нативный результат:** `sg_d3d11_shader_info`.

**Форма вызова [`sg_d3d11_query_shader_info`](../image.lm2#L60705):**

```lm2
image\gpu\sokol\sg_d3d11_query_shader_info(input_shd)
```

**Реализация в заголовке:** [sokol_gfx.h:30608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30608) · [Адаптер LMX: image.lm2:60699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60699)

Источник: [sokol_gfx.h:6556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6556) · [Адаптер LMX: image.lm2:60699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60699) · [sokol_gfx.h:6557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6557) · [Адаптер LMX: image.lm2:60699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60699)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6557 (sokol: sg_d3d11_query_shader_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6557) · [Адаптер LMX: image.lm2:60699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60699)


<a id="method-capi_917a2c5203f338a0"></a>
## `sg_d3d11_query_view_info`

D3D11: получить object ресурсов внутреннего представления.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_d3d11_view_info`.

```c
SOKOL_GFX_API_DECL sg_d3d11_view_info sg_d3d11_query_view_info ( sg_view view )
```

**Нативный результат:** `sg_d3d11_view_info`.

**Форма вызова [`sg_d3d11_query_view_info`](../image.lm2#L60885):**

```lm2
image\gpu\sokol\sg_d3d11_query_view_info(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:30643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30643) · [Адаптер LMX: image.lm2:60879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60879)

Источник: [sokol_gfx.h:6560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6560) · [Адаптер LMX: image.lm2:60879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60879) · [sokol_gfx.h:6561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6561) · [Адаптер LMX: image.lm2:60879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60879)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6561 (sokol: sg_d3d11_query_view_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6561) · [Адаптер LMX: image.lm2:60879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60879)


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

**Форма вызова [`sg_dealloc_buffer`](../image.lm2#L59860):**

```lm2
image\gpu\sokol\sg_dealloc_buffer(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:28957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28957) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)

Источник: [sokol_gfx.h:6397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6397) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6397 (sokol: sg_dealloc_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6397) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)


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

**Форма вызова [`sg_dealloc_image`](../image.lm2#L60257):**

```lm2
image\gpu\sokol\sg_dealloc_image(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:28970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28970) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

Источник: [sokol_gfx.h:6398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6398) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6398 (sokol: sg_dealloc_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6398) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)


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

**Форма вызова [`sg_dealloc_pipeline`](../image.lm2#L60478):**

```lm2
image\gpu\sokol\sg_dealloc_pipeline(input_pip)
```

**Реализация в заголовке:** [sokol_gfx.h:29009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29009) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)

Источник: [sokol_gfx.h:6401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6401) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6401 (sokol: sg_dealloc_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6401) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)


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

**Форма вызова [`sg_dealloc_sampler`](../image.lm2#L60649):**

```lm2
image\gpu\sokol\sg_dealloc_sampler(input_smp)
```

**Реализация в заголовке:** [sokol_gfx.h:28983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28983) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

Источник: [sokol_gfx.h:6399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6399) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6399 (sokol: sg_dealloc_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6399) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)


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

**Форма вызова [`sg_dealloc_shader`](../image.lm2#L60770):**

```lm2
image\gpu\sokol\sg_dealloc_shader(input_shd)
```

**Реализация в заголовке:** [sokol_gfx.h:28996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28996) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)

Источник: [sokol_gfx.h:6400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6400) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6400 (sokol: sg_dealloc_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6400) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)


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

**Форма вызова [`sg_dealloc_view`](../image.lm2#L60958):**

```lm2
image\gpu\sokol\sg_dealloc_view(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:29022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29022) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)

Источник: [sokol_gfx.h:6402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6402) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6402 (sokol: sg_dealloc_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6402) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)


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

**Форма вызова [`sg_destroy_buffer`](../image.lm2#L59865):**

```lm2
image\gpu\sokol\sg_destroy_buffer(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:29425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29425) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)

Источник: [sokol_gfx.h:6303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6303) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6303 (sokol: sg_destroy_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6303) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)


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

**Форма вызова [`sg_destroy_image`](../image.lm2#L60262):**

```lm2
image\gpu\sokol\sg_destroy_image(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:29441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29441) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

Источник: [sokol_gfx.h:6304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6304) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6304 (sokol: sg_destroy_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6304) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)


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

**Форма вызова [`sg_destroy_pipeline`](../image.lm2#L60483):**

```lm2
image\gpu\sokol\sg_destroy_pipeline(input_pip)
```

**Реализация в заголовке:** [sokol_gfx.h:29489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29489) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)

Источник: [sokol_gfx.h:6307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6307) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6307 (sokol: sg_destroy_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6307) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)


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

**Форма вызова [`sg_destroy_sampler`](../image.lm2#L60654):**

```lm2
image\gpu\sokol\sg_destroy_sampler(input_smp)
```

**Реализация в заголовке:** [sokol_gfx.h:29457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29457) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

Источник: [sokol_gfx.h:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6305) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6305 (sokol: sg_destroy_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6305) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)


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

**Форма вызова [`sg_destroy_shader`](../image.lm2#L60775):**

```lm2
image\gpu\sokol\sg_destroy_shader(input_shd)
```

**Реализация в заголовке:** [sokol_gfx.h:29473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29473) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)

Источник: [sokol_gfx.h:6306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6306) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6306 (sokol: sg_destroy_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6306) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)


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

**Форма вызова [`sg_destroy_view`](../image.lm2#L60963):**

```lm2
image\gpu\sokol\sg_destroy_view(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:29505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29505) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)

Источник: [sokol_gfx.h:6308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6308) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6308 (sokol: sg_destroy_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6308) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)


<a id="method-capi_4ae8db1f0b6a6dd8"></a>
## `sg_disable_stats`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_disable_stats ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_disable_stats`](../image.lm2#L58648):**

```lm2
image\gpu\sokol\sg_disable_stats()
```

**Реализация в заголовке:** [sokol_gfx.h:30134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30134) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gfx.h:6424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6424) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6424 (sokol: sg_disable_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6424) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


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

**Форма вызова [`sg_dispatch`](../image.lm2#L56947):**

```lm2
image\gpu\sokol\sg_dispatch(input_num_groups_x input_num_groups_y input_num_groups_z)
```

**Реализация в заголовке:** [sokol_gfx.h:29798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29798) · [Адаптер LMX: image.lm2:56939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56939)

Источник: [sokol_gfx.h:6322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6322) · [Адаптер LMX: image.lm2:56939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56939) · [sokol_gfx.h:6322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6322) · [Адаптер LMX: image.lm2:56939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56939)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6322 (sokol: sg_dispatch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6322) · [Адаптер LMX: image.lm2:56939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56939)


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

**Форма вызова [`sg_dispatch_indirect`](../image.lm2#L57720):**

```lm2
image\gpu\sokol\sg_dispatch_indirect(input_buf input_offset)
```

<a id="worked-capi_a79e48141c6eb60e"></a>
**Пример на LMX · `sg_dispatch_indirect`**

Посчитаем вызовы `sg_dispatch_indirect` при обработке очередного элемента.

```lm2
if: hasItem
    image\gpu\sokol\sg_dispatch_indirect(buf offset)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [sokol_gfx.h:29817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29817) · [Адаптер LMX: image.lm2:57714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57714)

Источник: [sokol_gfx.h:6323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6323) · [Адаптер LMX: image.lm2:57714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57714) · [sokol_gfx.h:6323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6323) · [Адаптер LMX: image.lm2:57714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57714)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6323 (sokol: sg_dispatch_indirect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6323) · [Адаптер LMX: image.lm2:57714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57714)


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

**Форма вызова [`sg_draw`](../image.lm2#L56870):**

```lm2
image\gpu\sokol\sg_draw(input_base_element input_num_elements input_num_instances)
```

**Реализация в заголовке:** [sokol_gfx.h:29742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29742) · [Адаптер LMX: image.lm2:56862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56862)

Источник: [sokol_gfx.h:6319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6319) · [Адаптер LMX: image.lm2:56862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56862)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6319 (sokol: sg_draw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6319) · [Адаптер LMX: image.lm2:56862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56862)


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

**Форма вызова [`sg_draw_ex`](../image.lm2#L56858):**

```lm2
image\gpu\sokol\sg_draw_ex(input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
```

**Реализация в заголовке:** [sokol_gfx.h:29757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29757) · [Адаптер LMX: image.lm2:56846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56846)

Источник: [sokol_gfx.h:6320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6320) · [Адаптер LMX: image.lm2:56846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56846) · [sokol_gfx.h:6320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6320) · [Адаптер LMX: image.lm2:56846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56846)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6320 (sokol: sg_draw_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6320) · [Адаптер LMX: image.lm2:56846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56846)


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

**Форма вызова [`sg_draw_indirect`](../image.lm2#L57726):**

```lm2
image\gpu\sokol\sg_draw_indirect(input_buf input_offset)
```

<a id="worked-capi_9224b9376933d079"></a>
**Пример на LMX · `sg_draw_indirect`**

Посчитаем вызовы `sg_draw_indirect` при обработке очередного элемента.

```lm2
if: hasItem
    image\gpu\sokol\sg_draw_indirect(buf offset)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [sokol_gfx.h:29772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29772) · [Адаптер LMX: image.lm2:57714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57714)

Источник: [sokol_gfx.h:6321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6321) · [Адаптер LMX: image.lm2:57714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57714) · [sokol_gfx.h:6321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6321) · [Адаптер LMX: image.lm2:57714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57714)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6321 (sokol: sg_draw_indirect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6321) · [Адаптер LMX: image.lm2:57714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57714)


<a id="method-capi_0f85543de587714e"></a>
## `sg_enable_stats`

фрейм и общая статистика

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_enable_stats ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_enable_stats`](../image.lm2#L58654):**

```lm2
image\gpu\sokol\sg_enable_stats()
```

**Реализация в заголовке:** [sokol_gfx.h:30129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30129) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gfx.h:6422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6422) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_gfx.h:6423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6423) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6423 (sokol: sg_enable_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6423) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_5820b1e798b883c5"></a>
## `sg_end_pass`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_end_pass ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_end_pass`](../image.lm2#L58659):**

```lm2
image\gpu\sokol\sg_end_pass()
```

**Реализация в заголовке:** [sokol_gfx.h:29843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29843) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gfx.h:6324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6324) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6324 (sokol: sg_end_pass)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6324) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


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

**Форма вызова [`sg_fail_buffer`](../image.lm2#L59870):**

```lm2
image\gpu\sokol\sg_fail_buffer(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:29215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29215) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)

Источник: [sokol_gfx.h:6415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6415) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6415 (sokol: sg_fail_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6415) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)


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

**Форма вызова [`sg_fail_image`](../image.lm2#L60267):**

```lm2
image\gpu\sokol\sg_fail_image(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:29228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29228) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

Источник: [sokol_gfx.h:6416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6416) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6416 (sokol: sg_fail_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6416) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)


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

**Форма вызова [`sg_fail_pipeline`](../image.lm2#L60488):**

```lm2
image\gpu\sokol\sg_fail_pipeline(input_pip)
```

**Реализация в заголовке:** [sokol_gfx.h:29267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29267) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)

Источник: [sokol_gfx.h:6419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6419) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6419 (sokol: sg_fail_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6419) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)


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

**Форма вызова [`sg_fail_sampler`](../image.lm2#L60659):**

```lm2
image\gpu\sokol\sg_fail_sampler(input_smp)
```

**Реализация в заголовке:** [sokol_gfx.h:29241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29241) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

Источник: [sokol_gfx.h:6417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6417) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6417 (sokol: sg_fail_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6417) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)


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

**Форма вызова [`sg_fail_shader`](../image.lm2#L60780):**

```lm2
image\gpu\sokol\sg_fail_shader(input_shd)
```

**Реализация в заголовке:** [sokol_gfx.h:29254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29254) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)

Источник: [sokol_gfx.h:6418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6418) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6418 (sokol: sg_fail_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6418) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)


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

**Форма вызова [`sg_fail_view`](../image.lm2#L60968):**

```lm2
image\gpu\sokol\sg_fail_view(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:29280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29280) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)

Источник: [sokol_gfx.h:6420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6420) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6420 (sokol: sg_fail_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6420) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)


<a id="method-capi_40c4068eba976987"></a>
## `sg_gl_query_buffer_info`

GL: получить object ресурсов внутреннего buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_gl_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_gl_buffer_info sg_gl_query_buffer_info ( sg_buffer buf )
```

**Нативный результат:** `sg_gl_buffer_info`.

**Форма вызова [`sg_gl_query_buffer_info`](../image.lm2#L59812):**

```lm2
image\gpu\sokol\sg_gl_query_buffer_info(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:30937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30937) · [Адаптер LMX: image.lm2:59806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59806)

Источник: [sokol_gfx.h:6605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6605) · [Адаптер LMX: image.lm2:59806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59806) · [sokol_gfx.h:6606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6606) · [Адаптер LMX: image.lm2:59806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59806)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6606 (sokol: sg_gl_query_buffer_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6606) · [Адаптер LMX: image.lm2:59806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59806)


<a id="method-capi_7638835bd159df24"></a>
## `sg_gl_query_image_info`

GL: получить внутренние object ресурсов изображения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_gl_image_info`.

```c
SOKOL_GFX_API_DECL sg_gl_image_info sg_gl_query_image_info ( sg_image img )
```

**Нативный результат:** `sg_gl_image_info`.

**Форма вызова [`sg_gl_query_image_info`](../image.lm2#L60175):**

```lm2
image\gpu\sokol\sg_gl_query_image_info(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30954) · [Адаптер LMX: image.lm2:60169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60169)

Источник: [sokol_gfx.h:6607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6607) · [Адаптер LMX: image.lm2:60169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60169) · [sokol_gfx.h:6608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6608) · [Адаптер LMX: image.lm2:60169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60169)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6608 (sokol: sg_gl_query_image_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6608) · [Адаптер LMX: image.lm2:60169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60169)


<a id="method-capi_7f8b0113b465c04b"></a>
## `sg_gl_query_sampler_info`

GL: получить внутренние object ресурсов сэмплера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

**Тип результата LMX:** `sg_gl_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_gl_sampler_info sg_gl_query_sampler_info ( sg_sampler smp )
```

**Нативный результат:** `sg_gl_sampler_info`.

**Форма вызова [`sg_gl_query_sampler_info`](../image.lm2#L60594):**

```lm2
image\gpu\sokol\sg_gl_query_sampler_info(input_smp)
```

**Реализация в заголовке:** [sokol_gfx.h:30972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30972) · [Адаптер LMX: image.lm2:60588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60588)

Источник: [sokol_gfx.h:6609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6609) · [Адаптер LMX: image.lm2:60588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60588) · [sokol_gfx.h:6610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6610) · [Адаптер LMX: image.lm2:60588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60588)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6610 (sokol: sg_gl_query_sampler_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6610) · [Адаптер LMX: image.lm2:60588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60588)


<a id="method-capi_3788fdb4396a0267"></a>
## `sg_gl_query_shader_info`

GL: получить внутренние object ресурсов shader.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

**Тип результата LMX:** `sg_gl_shader_info`.

```c
SOKOL_GFX_API_DECL sg_gl_shader_info sg_gl_query_shader_info ( sg_shader shd )
```

**Нативный результат:** `sg_gl_shader_info`.

**Форма вызова [`sg_gl_query_shader_info`](../image.lm2#L60715):**

```lm2
image\gpu\sokol\sg_gl_query_shader_info(input_shd)
```

**Реализация в заголовке:** [sokol_gfx.h:30986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30986) · [Адаптер LMX: image.lm2:60709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60709)

Источник: [sokol_gfx.h:6611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6611) · [Адаптер LMX: image.lm2:60709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60709) · [sokol_gfx.h:6612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6612) · [Адаптер LMX: image.lm2:60709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60709)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6612 (sokol: sg_gl_query_shader_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6612) · [Адаптер LMX: image.lm2:60709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60709)


<a id="method-capi_e8b895ded74f4817"></a>
## `sg_gl_query_view_info`

GL: получить object ресурсов внутреннего представления.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_gl_view_info`.

```c
SOKOL_GFX_API_DECL sg_gl_view_info sg_gl_query_view_info ( sg_view view )
```

**Нативный результат:** `sg_gl_view_info`.

**Форма вызова [`sg_gl_query_view_info`](../image.lm2#L60895):**

```lm2
image\gpu\sokol\sg_gl_query_view_info(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:31000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-31000) · [Адаптер LMX: image.lm2:60889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60889)

Источник: [sokol_gfx.h:6613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6613) · [Адаптер LMX: image.lm2:60889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60889) · [sokol_gfx.h:6614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6614) · [Адаптер LMX: image.lm2:60889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60889)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6614 (sokol: sg_gl_query_view_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6614) · [Адаптер LMX: image.lm2:60889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60889)


<a id="method-capi_7d6d9d0b4b33f8b5"></a>
## `sg_init_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |
| `desc` | `const: @sg_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_buffer ( sg_buffer buf , const sg_buffer_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_buffer`](../image.lm2#L57737):**

```lm2
image\gpu\sokol\sg_init_buffer(input_buf input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29035) · [Адаптер LMX: image.lm2:57731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57731)

Источник: [sokol_gfx.h:6403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6403) · [Адаптер LMX: image.lm2:57731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57731)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6403 (sokol: sg_init_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6403) · [Адаптер LMX: image.lm2:57731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57731)


<a id="method-capi_bf8bf5c38ced686b"></a>
## `sg_init_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |
| `desc` | `const: @sg_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_image ( sg_image img , const sg_image_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_image`](../image.lm2#L57748):**

```lm2
image\gpu\sokol\sg_init_image(input_img input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29051) · [Адаптер LMX: image.lm2:57742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57742)

Источник: [sokol_gfx.h:6404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6404) · [Адаптер LMX: image.lm2:57742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57742)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6404 (sokol: sg_init_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6404) · [Адаптер LMX: image.lm2:57742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57742)


<a id="method-capi_c0710656402da259"></a>
## `sg_init_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |
| `desc` | `const: @sg_pipeline_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_pipeline ( sg_pipeline pip , const sg_pipeline_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_pipeline`](../image.lm2#L57759):**

```lm2
image\gpu\sokol\sg_init_pipeline(input_pip input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29099) · [Адаптер LMX: image.lm2:57753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57753)

Источник: [sokol_gfx.h:6407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6407) · [Адаптер LMX: image.lm2:57753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57753)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6407 (sokol: sg_init_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6407) · [Адаптер LMX: image.lm2:57753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57753)


<a id="method-capi_acf346912ad5c88d"></a>
## `sg_init_sampler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smg` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |
| `desc` | `const: @sg_sampler_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_sampler ( sg_sampler smg , const sg_sampler_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_sampler`](../image.lm2#L57800):**

```lm2
image\gpu\sokol\sg_init_sampler(input_smg input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29067) · [Адаптер LMX: image.lm2:57794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57794)

Источник: [sokol_gfx.h:6405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6405) · [Адаптер LMX: image.lm2:57794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57794)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6405 (sokol: sg_init_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6405) · [Адаптер LMX: image.lm2:57794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57794)


<a id="method-capi_37749d756578ae63"></a>
## `sg_init_shader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |
| `desc` | `const: @sg_shader_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_shader ( sg_shader shd , const sg_shader_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_shader`](../image.lm2#L57811):**

```lm2
image\gpu\sokol\sg_init_shader(input_shd input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29083) · [Адаптер LMX: image.lm2:57805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57805)

Источник: [sokol_gfx.h:6406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6406) · [Адаптер LMX: image.lm2:57805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57805)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6406 (sokol: sg_init_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6406) · [Адаптер LMX: image.lm2:57805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57805)


<a id="method-capi_500ff17eb1bddbbf"></a>
## `sg_init_view`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |
| `desc` | `const: @sg_view_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_init_view ( sg_view view , const sg_view_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_init_view`](../image.lm2#L57822):**

```lm2
image\gpu\sokol\sg_init_view(input_view input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29115) · [Адаптер LMX: image.lm2:57816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57816)

Источник: [sokol_gfx.h:6408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6408) · [Адаптер LMX: image.lm2:57816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57816)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6408 (sokol: sg_init_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6408) · [Адаптер LMX: image.lm2:57816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57816)


<a id="method-capi_fc707a7d40365aa3"></a>
## `sg_install_trace_hooks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `trace_hooks` | `const: @sg_trace_hooks` | Функции наблюдения за операциями графического API для трассировки. † |

**Тип результата LMX:** `sg_trace_hooks`.

```c
SOKOL_GFX_API_DECL sg_trace_hooks sg_install_trace_hooks ( const sg_trace_hooks * trace_hooks )
```

**Нативный результат:** `sg_trace_hooks`.

**Форма вызова [`sg_install_trace_hooks`](../image.lm2#L59104):**

```lm2
image\gpu\sokol\sg_install_trace_hooks(input_trace_hooks)
```

<a id="worked-capi_fc707a7d40365aa3"></a>
**Пример на LMX · `sg_install_trace_hooks`**

Соберём входные данные для `sg_install_trace_hooks` в одном описании метода.

```lm2
ReadSgInstallTraceHooks:
    const: @image\gpu\sokol\sg_trace_hooks: trace_hooks
    return: image\gpu\sokol\sg_trace_hooks
    run:
        return: image\gpu\sokol\sg_install_trace_hooks(trace_hooks)
```

При вызове `run` получим значение типа `sg_trace_hooks`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [sokol_gfx.h:28901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28901) · [Адаптер LMX: image.lm2:59099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59099)

Источник: [sokol_gfx.h:6290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6290) · [Адаптер LMX: image.lm2:59099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59099) · [sokol_gfx.h:6290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6290) · [Адаптер LMX: image.lm2:59099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59099)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6290 (sokol: sg_install_trace_hooks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6290) · [Адаптер LMX: image.lm2:59099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59099)


<a id="method-capi_5ba9f62d7d2ec7ef"></a>
## `sg_isvalid`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_isvalid ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sg_isvalid`](../image.lm2#L58260):**

```lm2
image\gpu\sokol\sg_isvalid()
```

<a id="worked-capi_5ba9f62d7d2ec7ef"></a>
**Пример на LMX · `sg_isvalid`**

Сохраним ответ `sg_isvalid` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sg_isvalid()
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [sokol_gfx.h:28818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28818) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

Источник: [sokol_gfx.h:6288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6288) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6288 (sokol: sg_isvalid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6288) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)


<a id="method-capi_0c6947c205901ea5"></a>
## `sg_make_buffer`

создание и уничтожение ресурсов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_buffer`.

```c
SOKOL_GFX_API_DECL sg_buffer sg_make_buffer ( const sg_buffer_desc * desc )
```

**Нативный результат:** `sg_buffer`.

**Форма вызова [`sg_make_buffer`](../image.lm2#L58947):**

```lm2
image\gpu\sokol\sg_make_buffer(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29335) · [Адаптер LMX: image.lm2:58941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58941)

Источник: [sokol_gfx.h:6296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6296) · [Адаптер LMX: image.lm2:58941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58941) · [sokol_gfx.h:6297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6297) · [Адаптер LMX: image.lm2:58941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58941)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6297 (sokol: sg_make_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6297) · [Адаптер LMX: image.lm2:58941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58941)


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

**Форма вызова [`sg_make_color`](../image.lm2#L61431):**

```lm2
image\gpu\sokol\sg_make_color(input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_color.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1043) · [Адаптер LMX: image.lm2:61420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61420)

Источник: [sokol_color.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1043) · [Адаптер LMX: image.lm2:61420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61420)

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

**Форма вызова [`sg_make_color_1i`](../image.lm2#L61315):**

```lm2
image\gpu\sokol\sg_make_color_1i(input_rgba)
```

<a id="worked-capi_847faeaf4c70010c"></a>
**Пример на LMX · `sg_make_color_1i`**

Соберём входные данные для `sg_make_color_1i` в одном описании метода.

```lm2
ReadSgMakeColor1i:
    uint32_t: rgba
    return: image\gpu\sokol\sg_color
    run:
        return: image\gpu\sokol\sg_make_color_1i(rgba)
```

При вызове `run` получим значение типа `sg_color`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [sokol_color.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1105) · [Адаптер LMX: image.lm2:61310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61310)

Источник: [sokol_color.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-156) · [Адаптер LMX: image.lm2:61310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61310)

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

**Форма вызова [`sg_make_color_4b`](../image.lm2#L61439):**

```lm2
image\gpu\sokol\sg_make_color_4b(input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_color.h:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1096) · [Адаптер LMX: image.lm2:61420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61420)

Источник: [sokol_color.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-155) · [Адаптер LMX: image.lm2:61420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61420)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_cce7d56c35ad349b"></a>
## `sg_make_image`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_image`.

```c
SOKOL_GFX_API_DECL sg_image sg_make_image ( const sg_image_desc * desc )
```

**Нативный результат:** `sg_image`.

**Форма вызова [`sg_make_image`](../image.lm2#L59008):**

```lm2
image\gpu\sokol\sg_make_image(input_desc)
```

<a id="worked-capi_cce7d56c35ad349b"></a>
**Пример на LMX · `sg_make_image`**

Соберём входные данные для `sg_make_image` в одном описании метода.

```lm2
ReadSgMakeImage:
    const: @image\gpu\sokol\sg_image_desc: desc
    return: image\gpu\sokol\sg_image
    run:
        return: image\gpu\sokol\sg_make_image(desc)
```

При вызове `run` получим значение типа `sg_image`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [sokol_gfx.h:29350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29350) · [Адаптер LMX: image.lm2:59003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59003)

Источник: [sokol_gfx.h:6298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6298) · [Адаптер LMX: image.lm2:59003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59003)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6298 (sokol: sg_make_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6298) · [Адаптер LMX: image.lm2:59003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59003)


<a id="method-capi_b63352b3c89bbde6"></a>
## `sg_make_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_pipeline_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_pipeline`.

```c
SOKOL_GFX_API_DECL sg_pipeline sg_make_pipeline ( const sg_pipeline_desc * desc )
```

**Нативный результат:** `sg_pipeline`.

**Форма вызова [`sg_make_pipeline`](../image.lm2#L59037):**

```lm2
image\gpu\sokol\sg_make_pipeline(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29395) · [Адаптер LMX: image.lm2:59032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59032)

Источник: [sokol_gfx.h:6301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6301) · [Адаптер LMX: image.lm2:59032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59032)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6301 (sokol: sg_make_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6301) · [Адаптер LMX: image.lm2:59032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59032)


<a id="method-capi_cbc97fa46b0773bf"></a>
## `sg_make_sampler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_sampler_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_sampler`.

```c
SOKOL_GFX_API_DECL sg_sampler sg_make_sampler ( const sg_sampler_desc * desc )
```

**Нативный результат:** `sg_sampler`.

**Форма вызова [`sg_make_sampler`](../image.lm2#L59066):**

```lm2
image\gpu\sokol\sg_make_sampler(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29365) · [Адаптер LMX: image.lm2:59061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59061)

Источник: [sokol_gfx.h:6299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6299) · [Адаптер LMX: image.lm2:59061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59061)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6299 (sokol: sg_make_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6299) · [Адаптер LMX: image.lm2:59061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59061)


<a id="method-capi_85ba67e1db2b469a"></a>
## `sg_make_shader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_shader_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_shader`.

```c
SOKOL_GFX_API_DECL sg_shader sg_make_shader ( const sg_shader_desc * desc )
```

**Нативный результат:** `sg_shader`.

**Форма вызова [`sg_make_shader`](../image.lm2#L59085):**

```lm2
image\gpu\sokol\sg_make_shader(input_desc)
```

<a id="worked-capi_85ba67e1db2b469a"></a>
**Пример на LMX · `sg_make_shader`**

Соберём входные данные для `sg_make_shader` в одном описании метода.

```lm2
ReadSgMakeShader:
    const: @image\gpu\sokol\sg_shader_desc: desc
    return: image\gpu\sokol\sg_shader
    run:
        return: image\gpu\sokol\sg_make_shader(desc)
```

При вызове `run` получим значение типа `sg_shader`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [sokol_gfx.h:29380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29380) · [Адаптер LMX: image.lm2:59080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59080)

Источник: [sokol_gfx.h:6300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6300) · [Адаптер LMX: image.lm2:59080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59080)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6300 (sokol: sg_make_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6300) · [Адаптер LMX: image.lm2:59080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59080)


<a id="method-capi_c9ca93e6bdaa04fd"></a>
## `sg_make_view`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_view_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_view`.

```c
SOKOL_GFX_API_DECL sg_view sg_make_view ( const sg_view_desc * desc )
```

**Нативный результат:** `sg_view`.

**Форма вызова [`sg_make_view`](../image.lm2#L59114):**

```lm2
image\gpu\sokol\sg_make_view(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29410) · [Адаптер LMX: image.lm2:59109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59109)

Источник: [sokol_gfx.h:6302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6302) · [Адаптер LMX: image.lm2:59109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59109)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6302 (sokol: sg_make_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6302) · [Адаптер LMX: image.lm2:59109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59109)


<a id="method-capi_d13017f1192edad6"></a>
## `sg_mtl_command_queue`

Металл: вернуть __bridge, преобразованный MTLCommandQueue

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_command_queue ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sg_mtl_command_queue`](../image.lm2#L58046):**

```lm2
image\gpu\sokol\sg_mtl_command_queue()
```

**Реализация в заголовке:** [sokol_gfx.h:30696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30696) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_gfx.h:6569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6569) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6570) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6570 (sokol: sg_mtl_command_queue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6570) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_53d1e166447e156b"></a>
## `sg_mtl_compute_command_encoder`

Metal: возвращает MTLComputeCommandEncoder, преобразованный в __bridge, при выполнении внутри прохода вычислений (в противном случае — ноль).

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_compute_command_encoder ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sg_mtl_compute_command_encoder`](../image.lm2#L58052):**

```lm2
image\gpu\sokol\sg_mtl_compute_command_encoder()
```

**Реализация в заголовке:** [sokol_gfx.h:30684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30684) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_gfx.h:6567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6567) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6568) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6568 (sokol: sg_mtl_compute_command_encoder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6568) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_e6ce67faa7eef5dc"></a>
## `sg_mtl_device`

Металл: возврат __bridge, отлитый MTLDevice

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_device ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sg_mtl_device`](../image.lm2#L58058):**

```lm2
image\gpu\sokol\sg_mtl_device()
```

**Реализация в заголовке:** [sokol_gfx.h:30660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30660) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_gfx.h:6563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6563) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6564) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6564 (sokol: sg_mtl_device)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6564) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_922b23adc829ee28"></a>
## `sg_mtl_query_buffer_info`

Metal: получить внутренние object ресурсов buffer, созданные с помощью __bridge.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_mtl_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_buffer_info sg_mtl_query_buffer_info ( sg_buffer buf )
```

**Нативный результат:** `sg_mtl_buffer_info`.

**Форма вызова [`sg_mtl_query_buffer_info`](../image.lm2#L59822):**

```lm2
image\gpu\sokol\sg_mtl_query_buffer_info(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:30708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30708) · [Адаптер LMX: image.lm2:59816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59816)

Источник: [sokol_gfx.h:6571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6571) · [Адаптер LMX: image.lm2:59816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59816) · [sokol_gfx.h:6572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6572) · [Адаптер LMX: image.lm2:59816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59816)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6572 (sokol: sg_mtl_query_buffer_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6572) · [Адаптер LMX: image.lm2:59816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59816)


<a id="method-capi_62c87473198c2377"></a>
## `sg_mtl_query_image_info`

Металл: получить внутренние object ресурсов изображения, преобразованные в __bridge.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_mtl_image_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_image_info sg_mtl_query_image_info ( sg_image img )
```

**Нативный результат:** `sg_mtl_image_info`.

**Форма вызова [`sg_mtl_query_image_info`](../image.lm2#L60221):**

```lm2
image\gpu\sokol\sg_mtl_query_image_info(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30727) · [Адаптер LMX: image.lm2:60215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60215)

Источник: [sokol_gfx.h:6573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6573) · [Адаптер LMX: image.lm2:60215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60215) · [sokol_gfx.h:6574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6574) · [Адаптер LMX: image.lm2:60215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60215)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6574 (sokol: sg_mtl_query_image_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6574) · [Адаптер LMX: image.lm2:60215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60215)


<a id="method-capi_e28a815c982cbce9"></a>
## `sg_mtl_query_pipeline_info`

Металл: получите внутренние object ресурсов трубопровода, отлитые из __bridge.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

**Тип результата LMX:** `sg_mtl_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_pipeline_info sg_mtl_query_pipeline_info ( sg_pipeline pip )
```

**Нативный результат:** `sg_mtl_pipeline_info`.

**Форма вызова [`sg_mtl_query_pipeline_info`](../image.lm2#L60428):**

```lm2
image\gpu\sokol\sg_mtl_query_pipeline_info(input_pip)
```

**Реализация в заголовке:** [sokol_gfx.h:30791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30791) · [Адаптер LMX: image.lm2:60422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60422)

Источник: [sokol_gfx.h:6579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6579) · [Адаптер LMX: image.lm2:60422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60422) · [sokol_gfx.h:6580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6580) · [Адаптер LMX: image.lm2:60422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60422)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6580 (sokol: sg_mtl_query_pipeline_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6580) · [Адаптер LMX: image.lm2:60422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60422)


<a id="method-capi_162617a4eb23ea01"></a>
## `sg_mtl_query_sampler_info`

Металл: получите внутренние object ресурсов сэмплера, созданные с помощью __bridge.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

**Тип результата LMX:** `sg_mtl_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_sampler_info sg_mtl_query_sampler_info ( sg_sampler smp )
```

**Нативный результат:** `sg_mtl_sampler_info`.

**Форма вызова [`sg_mtl_query_sampler_info`](../image.lm2#L60604):**

```lm2
image\gpu\sokol\sg_mtl_query_sampler_info(input_smp)
```

**Реализация в заголовке:** [sokol_gfx.h:30746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30746) · [Адаптер LMX: image.lm2:60598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60598)

Источник: [sokol_gfx.h:6575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6575) · [Адаптер LMX: image.lm2:60598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60598) · [sokol_gfx.h:6576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6576) · [Адаптер LMX: image.lm2:60598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60598)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6576 (sokol: sg_mtl_query_sampler_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6576) · [Адаптер LMX: image.lm2:60598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60598)


<a id="method-capi_e6cf78e8b5912925"></a>
## `sg_mtl_query_shader_info`

Металл: получите внутренние object ресурсов shader, созданные с помощью __bridge.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

**Тип результата LMX:** `sg_mtl_shader_info`.

```c
SOKOL_GFX_API_DECL sg_mtl_shader_info sg_mtl_query_shader_info ( sg_shader shd )
```

**Нативный результат:** `sg_mtl_shader_info`.

**Форма вызова [`sg_mtl_query_shader_info`](../image.lm2#L60725):**

```lm2
image\gpu\sokol\sg_mtl_query_shader_info(input_shd)
```

**Реализация в заголовке:** [sokol_gfx.h:30762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30762) · [Адаптер LMX: image.lm2:60719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60719)

Источник: [sokol_gfx.h:6577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6577) · [Адаптер LMX: image.lm2:60719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60719) · [sokol_gfx.h:6578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6578) · [Адаптер LMX: image.lm2:60719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60719)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6578 (sokol: sg_mtl_query_shader_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6578) · [Адаптер LMX: image.lm2:60719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60719)


<a id="method-capi_25f96e04dc0d3def"></a>
## `sg_mtl_render_command_encoder`

Metal: возвращает преобразованный __bridge MTLRenderCommandEncoder при внутреннем проходе рендеринга (в противном случае — ноль)

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_render_command_encoder ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sg_mtl_render_command_encoder`](../image.lm2#L58064):**

```lm2
image\gpu\sokol\sg_mtl_render_command_encoder()
```

**Реализация в заголовке:** [sokol_gfx.h:30672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30672) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_gfx.h:6565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6565) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6566) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6566 (sokol: sg_mtl_render_command_encoder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6566) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_37265cdaeacc12d3"></a>
## `sg_pop_debug_group`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_pop_debug_group ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_pop_debug_group`](../image.lm2#L58664):**

```lm2
image\gpu\sokol\sg_pop_debug_group()
```

**Реализация в заголовке:** [sokol_gfx.h:30113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30113) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gfx.h:6292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6292) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6292 (sokol: sg_pop_debug_group)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6292) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_553395a61496c229"></a>
## `sg_push_debug_group`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Подпись отладочной группы графики. † |

```c
SOKOL_GFX_API_DECL void sg_push_debug_group ( const char * name )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_push_debug_group`](../image.lm2#L56301):**

```lm2
image\gpu\sokol\sg_push_debug_group(input_name)
```

**Реализация в заголовке:** [sokol_gfx.h:30106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30106) · [Адаптер LMX: image.lm2:56297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56297)

Источник: [sokol_gfx.h:6291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6291) · [Адаптер LMX: image.lm2:56297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56297) · [sokol_gfx.h:6291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6291) · [Адаптер LMX: image.lm2:56297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56297)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6291 (sokol: sg_push_debug_group)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6291) · [Адаптер LMX: image.lm2:56297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56297)


<a id="method-capi_96ebffc685c00a9b"></a>
## `sg_query_backend`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_backend`.

```c
SOKOL_GFX_API_DECL sg_backend sg_query_backend ( void )
```

**Нативный результат:** `sg_backend`.

**Форма вызова [`sg_query_backend`](../image.lm2#L58405):**

```lm2
image\gpu\sokol\sg_query_backend()
```

**Реализация в заголовке:** [sokol_gfx.h:28827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28827) · [Адаптер LMX: image.lm2:58393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58393)

Источник: [sokol_gfx.h:6340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6340) · [Адаптер LMX: image.lm2:58393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58393)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6340 (sokol: sg_query_backend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6340) · [Адаптер LMX: image.lm2:58393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58393)


<a id="method-capi_6e6b2b4dbcd182d7"></a>
## `sg_query_buffer_defaults`

получить структуру описания создания ресурса с заменой их значений по умолчанию

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_buffer_desc`.

```c
SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_defaults ( const sg_buffer_desc * desc )
```

**Нативный результат:** `sg_buffer_desc`.

**Форма вызова [`sg_query_buffer_defaults`](../image.lm2#L58957):**

```lm2
image\gpu\sokol\sg_query_buffer_defaults(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:30518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30518) · [Адаптер LMX: image.lm2:58951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58951)

Источник: [sokol_gfx.h:6368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6368) · [Адаптер LMX: image.lm2:58951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58951) · [sokol_gfx.h:6369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6369) · [Адаптер LMX: image.lm2:58951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58951)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6369 (sokol: sg_query_buffer_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6369) · [Адаптер LMX: image.lm2:58951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58951)


<a id="method-capi_fa304bbf38b053dd"></a>
## `sg_query_buffer_desc`

получить структуры desc, соответствующие конкретному ресурсу (обратите внимание, что не все атрибуты создания могут быть предоставлены)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_buffer_desc`.

```c
SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_desc ( sg_buffer buf )
```

**Нативный результат:** `sg_buffer_desc`.

**Форма вызова [`sg_query_buffer_desc`](../image.lm2#L59773):**

```lm2
image\gpu\sokol\sg_query_buffer_desc(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:30229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30229) · [Адаптер LMX: image.lm2:59767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59767)

Источник: [sokol_gfx.h:6361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6361) · [Адаптер LMX: image.lm2:59767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59767) · [sokol_gfx.h:6362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6362) · [Адаптер LMX: image.lm2:59767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59767)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6362 (sokol: sg_query_buffer_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6362) · [Адаптер LMX: image.lm2:59767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59767)


<a id="method-capi_61da51dc43fb38d9"></a>
## `sg_query_buffer_info`

получить информацию времени выполнения о ресурсе

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_buffer_info sg_query_buffer_info ( sg_buffer buf )
```

**Нативный результат:** `sg_buffer_info`.

**Форма вызова [`sg_query_buffer_info`](../image.lm2#L59783):**

```lm2
image\gpu\sokol\sg_query_buffer_info(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:30143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30143) · [Адаптер LMX: image.lm2:59777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59777)

Источник: [sokol_gfx.h:6354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6354) · [Адаптер LMX: image.lm2:59777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59777) · [sokol_gfx.h:6355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6355) · [Адаптер LMX: image.lm2:59777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59777)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6355 (sokol: sg_query_buffer_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6355) · [Адаптер LMX: image.lm2:59777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59777)


<a id="method-capi_5c8f02a8b41b6479"></a>
## `sg_query_buffer_size`

различные function запроса

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `size_t`.

```c
SOKOL_GFX_API_DECL size_t sg_query_buffer_size ( sg_buffer buf )
```

**Нативный результат:** `size_t`.

**Форма вызова [`sg_query_buffer_size`](../image.lm2#L59852):**

```lm2
image\gpu\sokol\sg_query_buffer_size(input_buf)
```

<a id="worked-capi_5c8f02a8b41b6479"></a>
**Пример на LMX · `sg_query_buffer_size`**

Сравним результат `sg_query_buffer_size` с порогом 16, включая саму границу.

```lm2
size_t: measured := image\gpu\sokol\sg_query_buffer_size(buf)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [sokol_gfx.h:30240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30240) · [Адаптер LMX: image.lm2:59846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59846)

Источник: [sokol_gfx.h:6375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6375) · [Адаптер LMX: image.lm2:59846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59846) · [sokol_gfx.h:6376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6376) · [Адаптер LMX: image.lm2:59846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59846)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6376 (sokol: sg_query_buffer_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6376) · [Адаптер LMX: image.lm2:59846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59846)


<a id="method-capi_4a9c4aa72e703ed4"></a>
## `sg_query_buffer_state`

получить текущее состояние ресурса (INITIAL, ALLOC, VALID, FAILED, INVALID)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_resource_state`.

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_buffer_state ( sg_buffer buf )
```

**Нативный результат:** `sg_resource_state`.

**Форма вызова [`sg_query_buffer_state`](../image.lm2#L59832):**

```lm2
image\gpu\sokol\sg_query_buffer_state(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:29293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29293) · [Адаптер LMX: image.lm2:59826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59826)

Источник: [sokol_gfx.h:6347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6347) · [Адаптер LMX: image.lm2:59826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59826) · [sokol_gfx.h:6348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6348) · [Адаптер LMX: image.lm2:59826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59826)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6348 (sokol: sg_query_buffer_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6348) · [Адаптер LMX: image.lm2:59826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59826)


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

**Форма вызова [`sg_query_buffer_usage`](../image.lm2#L59792):**

```lm2
image\gpu\sokol\sg_query_buffer_usage(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:30249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30249) · [Адаптер LMX: image.lm2:59787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59787)

Источник: [sokol_gfx.h:6377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6377) · [Адаптер LMX: image.lm2:59787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59787)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6377 (sokol: sg_query_buffer_usage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6377) · [Адаптер LMX: image.lm2:59787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59787)


<a id="method-capi_9613dda770f3bdd6"></a>
## `sg_query_desc`

получение информации

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_desc`.

```c
SOKOL_GFX_API_DECL sg_desc sg_query_desc ( void )
```

**Нативный результат:** `sg_desc`.

**Форма вызова [`sg_query_desc`](../image.lm2#L58423):**

```lm2
image\gpu\sokol\sg_query_desc()
```

**Реализация в заголовке:** [sokol_gfx.h:28822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28822) · [Адаптер LMX: image.lm2:58417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58417)

Источник: [sokol_gfx.h:6338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6338) · [Адаптер LMX: image.lm2:58417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58417) · [sokol_gfx.h:6339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6339) · [Адаптер LMX: image.lm2:58417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58417)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6339 (sokol: sg_query_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6339) · [Адаптер LMX: image.lm2:58417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58417)


<a id="method-capi_913e3fbfef94c03a"></a>
## `sg_query_features`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_features`.

```c
SOKOL_GFX_API_DECL sg_features sg_query_features ( void )
```

**Нативный результат:** `sg_features`.

**Форма вызова [`sg_query_features`](../image.lm2#L58439):**

```lm2
image\gpu\sokol\sg_query_features()
```

**Реализация в заголовке:** [sokol_gfx.h:28832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28832) · [Адаптер LMX: image.lm2:58434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58434)

Источник: [sokol_gfx.h:6341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6341) · [Адаптер LMX: image.lm2:58434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58434)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6341 (sokol: sg_query_features)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6341) · [Адаптер LMX: image.lm2:58434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58434)


<a id="method-capi_b951bb50119e04fe"></a>
## `sg_query_image_defaults`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_image_desc`.

```c
SOKOL_GFX_API_DECL sg_image_desc sg_query_image_defaults ( const sg_image_desc * desc )
```

**Нативный результат:** `sg_image_desc`.

**Форма вызова [`sg_query_image_defaults`](../image.lm2#L59017):**

```lm2
image\gpu\sokol\sg_query_image_defaults(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:30523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30523) · [Адаптер LMX: image.lm2:59012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59012)

Источник: [sokol_gfx.h:6370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6370) · [Адаптер LMX: image.lm2:59012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59012)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6370 (sokol: sg_query_image_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6370) · [Адаптер LMX: image.lm2:59012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59012)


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

**Форма вызова [`sg_query_image_desc`](../image.lm2#L60184):**

```lm2
image\gpu\sokol\sg_query_image_desc(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30259) · [Адаптер LMX: image.lm2:60179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60179)

Источник: [sokol_gfx.h:6363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6363) · [Адаптер LMX: image.lm2:60179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60179)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6363 (sokol: sg_query_image_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6363) · [Адаптер LMX: image.lm2:60179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60179)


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

**Форма вызова [`sg_query_image_height`](../image.lm2#L60135):**

```lm2
image\gpu\sokol\sg_query_image_height(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30294) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)

Источник: [sokol_gfx.h:6380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6380) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6380 (sokol: sg_query_image_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6380) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)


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

**Форма вызова [`sg_query_image_info`](../image.lm2#L60193):**

```lm2
image\gpu\sokol\sg_query_image_info(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30162) · [Адаптер LMX: image.lm2:60188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60188)

Источник: [sokol_gfx.h:6356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6356) · [Адаптер LMX: image.lm2:60188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60188)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6356 (sokol: sg_query_image_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6356) · [Адаптер LMX: image.lm2:60188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60188)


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

**Форма вызова [`sg_query_image_num_mipmaps`](../image.lm2#L60140):**

```lm2
image\gpu\sokol\sg_query_image_num_mipmaps(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30312) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)

Источник: [sokol_gfx.h:6382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6382) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6382 (sokol: sg_query_image_num_mipmaps)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6382) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)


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

**Форма вызова [`sg_query_image_num_slices`](../image.lm2#L60145):**

```lm2
image\gpu\sokol\sg_query_image_num_slices(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30303) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)

Источник: [sokol_gfx.h:6381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6381) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6381 (sokol: sg_query_image_num_slices)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6381) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)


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

**Форма вызова [`sg_query_image_pixelformat`](../image.lm2#L60230):**

```lm2
image\gpu\sokol\sg_query_image_pixelformat(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30321) · [Адаптер LMX: image.lm2:60225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60225)

Источник: [sokol_gfx.h:6383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6383) · [Адаптер LMX: image.lm2:60225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60225)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6383 (sokol: sg_query_image_pixelformat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6383) · [Адаптер LMX: image.lm2:60225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60225)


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

**Форма вызова [`sg_query_image_sample_count`](../image.lm2#L60150):**

```lm2
image\gpu\sokol\sg_query_image_sample_count(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30340) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)

Источник: [sokol_gfx.h:6385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6385) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6385 (sokol: sg_query_image_sample_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6385) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)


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

**Форма вызова [`sg_query_image_state`](../image.lm2#L60239):**

```lm2
image\gpu\sokol\sg_query_image_state(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:29300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29300) · [Адаптер LMX: image.lm2:60234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60234)

Источник: [sokol_gfx.h:6349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6349) · [Адаптер LMX: image.lm2:60234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60234)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6349 (sokol: sg_query_image_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6349) · [Адаптер LMX: image.lm2:60234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60234)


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

**Форма вызова [`sg_query_image_type`](../image.lm2#L60202):**

```lm2
image\gpu\sokol\sg_query_image_type(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30276) · [Адаптер LMX: image.lm2:60197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60197)

Источник: [sokol_gfx.h:6378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6378) · [Адаптер LMX: image.lm2:60197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60197)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6378 (sokol: sg_query_image_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6378) · [Адаптер LMX: image.lm2:60197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60197)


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

**Форма вызова [`sg_query_image_usage`](../image.lm2#L60211):**

```lm2
image\gpu\sokol\sg_query_image_usage(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30330) · [Адаптер LMX: image.lm2:60206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60206)

Источник: [sokol_gfx.h:6384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6384) · [Адаптер LMX: image.lm2:60206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60206)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6384 (sokol: sg_query_image_usage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6384) · [Адаптер LMX: image.lm2:60206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60206)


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

**Форма вызова [`sg_query_image_width`](../image.lm2#L60155):**

```lm2
image\gpu\sokol\sg_query_image_width(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30285) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)

Источник: [sokol_gfx.h:6379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6379) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6379 (sokol: sg_query_image_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6379) · [Адаптер LMX: image.lm2:60130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60130)


<a id="method-capi_9bc61ae1ed089dff"></a>
## `sg_query_limits`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_limits`.

```c
SOKOL_GFX_API_DECL sg_limits sg_query_limits ( void )
```

**Нативный результат:** `sg_limits`.

**Форма вызова [`sg_query_limits`](../image.lm2#L58455):**

```lm2
image\gpu\sokol\sg_query_limits()
```

**Реализация в заголовке:** [sokol_gfx.h:28837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28837) · [Адаптер LMX: image.lm2:58450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58450)

Источник: [sokol_gfx.h:6342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6342) · [Адаптер LMX: image.lm2:58450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58450)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6342 (sokol: sg_query_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6342) · [Адаптер LMX: image.lm2:58450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58450)


<a id="method-capi_061c11473983e06d"></a>
## `sg_query_pass_state`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_pass_state`.

```c
SOKOL_GFX_API_DECL sg_pass_state sg_query_pass_state ( void )
```

**Нативный результат:** `sg_pass_state`.

**Форма вызова [`sg_query_pass_state`](../image.lm2#L58463):**

```lm2
image\gpu\sokol\sg_query_pass_state()
```

**Реализация в заголовке:** [sokol_gfx.h:28879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28879) · [Адаптер LMX: image.lm2:58458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58458)

Источник: [sokol_gfx.h:6346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6346) · [Адаптер LMX: image.lm2:58458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58458)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6346 (sokol: sg_query_pass_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6346) · [Адаптер LMX: image.lm2:58458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58458)


<a id="method-capi_f2371f69f8d7835c"></a>
## `sg_query_pipeline_defaults`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_pipeline_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_pipeline_desc`.

```c
SOKOL_GFX_API_DECL sg_pipeline_desc sg_query_pipeline_defaults ( const sg_pipeline_desc * desc )
```

**Нативный результат:** `sg_pipeline_desc`.

**Форма вызова [`sg_query_pipeline_defaults`](../image.lm2#L59046):**

```lm2
image\gpu\sokol\sg_query_pipeline_defaults(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:30538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30538) · [Адаптер LMX: image.lm2:59041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59041)

Источник: [sokol_gfx.h:6373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6373) · [Адаптер LMX: image.lm2:59041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59041)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6373 (sokol: sg_query_pipeline_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6373) · [Адаптер LMX: image.lm2:59041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59041)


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

**Форма вызова [`sg_query_pipeline_desc`](../image.lm2#L60437):**

```lm2
image\gpu\sokol\sg_query_pipeline_desc(input_pip)
```

**Реализация в заголовке:** [sokol_gfx.h:30449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30449) · [Адаптер LMX: image.lm2:60432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60432)

Источник: [sokol_gfx.h:6366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6366) · [Адаптер LMX: image.lm2:60432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60432)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6366 (sokol: sg_query_pipeline_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6366) · [Адаптер LMX: image.lm2:60432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60432)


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

**Форма вызова [`sg_query_pipeline_info`](../image.lm2#L60446):**

```lm2
image\gpu\sokol\sg_query_pipeline_info(input_pip)
```

**Реализация в заголовке:** [sokol_gfx.h:30205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30205) · [Адаптер LMX: image.lm2:60441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60441)

Источник: [sokol_gfx.h:6359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6359) · [Адаптер LMX: image.lm2:60441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60441)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6359 (sokol: sg_query_pipeline_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6359) · [Адаптер LMX: image.lm2:60441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60441)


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

**Форма вызова [`sg_query_pipeline_state`](../image.lm2#L60455):**

```lm2
image\gpu\sokol\sg_query_pipeline_state(input_pip)
```

**Реализация в заголовке:** [sokol_gfx.h:29321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29321) · [Адаптер LMX: image.lm2:60450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60450)

Источник: [sokol_gfx.h:6352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6352) · [Адаптер LMX: image.lm2:60450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60450)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6352 (sokol: sg_query_pipeline_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6352) · [Адаптер LMX: image.lm2:60450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60450)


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

**Форма вызова [`sg_query_pixelformat`](../image.lm2#L60533):**

```lm2
image\gpu\sokol\sg_query_pixelformat(input_fmt)
```

**Реализация в заголовке:** [sokol_gfx.h:28842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28842) · [Адаптер LMX: image.lm2:60528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60528)

Источник: [sokol_gfx.h:6343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6343) · [Адаптер LMX: image.lm2:60528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60528) · [sokol_gfx.h:6343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6343) · [Адаптер LMX: image.lm2:60528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60528)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6343 (sokol: sg_query_pixelformat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6343) · [Адаптер LMX: image.lm2:60528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60528)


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

**Форма вызова [`sg_query_row_pitch`](../image.lm2#L57773):**

```lm2
image\gpu\sokol\sg_query_row_pitch(input_fmt input_width input_row_align_bytes)
```

**Реализация в заголовке:** [sokol_gfx.h:28863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28863) · [Адаптер LMX: image.lm2:57764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57764)

Источник: [sokol_gfx.h:6344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6344) · [Адаптер LMX: image.lm2:57764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57764) · [sokol_gfx.h:6344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6344) · [Адаптер LMX: image.lm2:57764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57764)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6344 (sokol: sg_query_row_pitch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6344) · [Адаптер LMX: image.lm2:57764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57764)


<a id="method-capi_c997d99414742128"></a>
## `sg_query_sampler_defaults`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_sampler_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_sampler_desc`.

```c
SOKOL_GFX_API_DECL sg_sampler_desc sg_query_sampler_defaults ( const sg_sampler_desc * desc )
```

**Нативный результат:** `sg_sampler_desc`.

**Форма вызова [`sg_query_sampler_defaults`](../image.lm2#L59075):**

```lm2
image\gpu\sokol\sg_query_sampler_defaults(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:30528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30528) · [Адаптер LMX: image.lm2:59070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59070)

Источник: [sokol_gfx.h:6371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6371) · [Адаптер LMX: image.lm2:59070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59070)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6371 (sokol: sg_query_sampler_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6371) · [Адаптер LMX: image.lm2:59070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59070)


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

**Форма вызова [`sg_query_sampler_desc`](../image.lm2#L60622):**

```lm2
image\gpu\sokol\sg_query_sampler_desc(input_smp)
```

**Реализация в заголовке:** [sokol_gfx.h:30381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30381) · [Адаптер LMX: image.lm2:60617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60617)

Источник: [sokol_gfx.h:6364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6364) · [Адаптер LMX: image.lm2:60617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60617)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6364 (sokol: sg_query_sampler_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6364) · [Адаптер LMX: image.lm2:60617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60617)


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

**Форма вызова [`sg_query_sampler_info`](../image.lm2#L60631):**

```lm2
image\gpu\sokol\sg_query_sampler_info(input_smp)
```

**Реализация в заголовке:** [sokol_gfx.h:30181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30181) · [Адаптер LMX: image.lm2:60626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60626)

Источник: [sokol_gfx.h:6357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6357) · [Адаптер LMX: image.lm2:60626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60626)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6357 (sokol: sg_query_sampler_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6357) · [Адаптер LMX: image.lm2:60626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60626)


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

**Форма вызова [`sg_query_sampler_state`](../image.lm2#L60613):**

```lm2
image\gpu\sokol\sg_query_sampler_state(input_smp)
```

**Реализация в заголовке:** [sokol_gfx.h:29307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29307) · [Адаптер LMX: image.lm2:60608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60608)

Источник: [sokol_gfx.h:6350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6350) · [Адаптер LMX: image.lm2:60608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60608)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6350 (sokol: sg_query_sampler_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6350) · [Адаптер LMX: image.lm2:60608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60608)


<a id="method-capi_76f367949bbaf742"></a>
## `sg_query_shader_defaults`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_shader_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_shader_desc`.

```c
SOKOL_GFX_API_DECL sg_shader_desc sg_query_shader_defaults ( const sg_shader_desc * desc )
```

**Нативный результат:** `sg_shader_desc`.

**Форма вызова [`sg_query_shader_defaults`](../image.lm2#L59094):**

```lm2
image\gpu\sokol\sg_query_shader_defaults(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:30533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30533) · [Адаптер LMX: image.lm2:59089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59089)

Источник: [sokol_gfx.h:6372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6372) · [Адаптер LMX: image.lm2:59089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59089)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6372 (sokol: sg_query_shader_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6372) · [Адаптер LMX: image.lm2:59089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59089)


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

**Форма вызова [`sg_query_shader_desc`](../image.lm2#L60743):**

```lm2
image\gpu\sokol\sg_query_shader_desc(input_shd)
```

**Реализация в заголовке:** [sokol_gfx.h:30401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30401) · [Адаптер LMX: image.lm2:60738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60738)

Источник: [sokol_gfx.h:6365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6365) · [Адаптер LMX: image.lm2:60738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60738)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6365 (sokol: sg_query_shader_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6365) · [Адаптер LMX: image.lm2:60738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60738)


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

**Форма вызова [`sg_query_shader_info`](../image.lm2#L60752):**

```lm2
image\gpu\sokol\sg_query_shader_info(input_shd)
```

**Реализация в заголовке:** [sokol_gfx.h:30193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30193) · [Адаптер LMX: image.lm2:60747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60747)

Источник: [sokol_gfx.h:6358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6358) · [Адаптер LMX: image.lm2:60747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60747)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6358 (sokol: sg_query_shader_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6358) · [Адаптер LMX: image.lm2:60747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60747)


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

**Форма вызова [`sg_query_shader_state`](../image.lm2#L60734):**

```lm2
image\gpu\sokol\sg_query_shader_state(input_shd)
```

**Реализация в заголовке:** [sokol_gfx.h:29314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29314) · [Адаптер LMX: image.lm2:60729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60729)

Источник: [sokol_gfx.h:6351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6351) · [Адаптер LMX: image.lm2:60729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60729)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6351 (sokol: sg_query_shader_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6351) · [Адаптер LMX: image.lm2:60729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60729)


<a id="method-capi_eb5a4dfea3f81055"></a>
## `sg_query_stats`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_stats`.

```c
SOKOL_GFX_API_DECL sg_stats sg_query_stats ( void )
```

**Нативный результат:** `sg_stats`.

**Форма вызова [`sg_query_stats`](../image.lm2#L58495):**

```lm2
image\gpu\sokol\sg_query_stats()
```

**Реализация в заголовке:** [sokol_gfx.h:28890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28890) · [Адаптер LMX: image.lm2:58490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58490)

Источник: [sokol_gfx.h:6426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6426) · [Адаптер LMX: image.lm2:58490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58490)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6426 (sokol: sg_query_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6426) · [Адаптер LMX: image.lm2:58490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58490)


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

**Форма вызова [`sg_query_surface_pitch`](../image.lm2#L57789):**

```lm2
image\gpu\sokol\sg_query_surface_pitch(input_fmt input_width input_height input_row_align_bytes)
```

**Реализация в заголовке:** [sokol_gfx.h:28871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28871) · [Адаптер LMX: image.lm2:57778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57778)

Источник: [sokol_gfx.h:6345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6345) · [Адаптер LMX: image.lm2:57778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57778) · [sokol_gfx.h:6345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6345) · [Адаптер LMX: image.lm2:57778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57778)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6345 (sokol: sg_query_surface_pitch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6345) · [Адаптер LMX: image.lm2:57778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57778)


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

**Форма вызова [`sg_query_view_buffer`](../image.lm2#L60875):**

```lm2
image\gpu\sokol\sg_query_view_buffer(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:30371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30371) · [Адаптер LMX: image.lm2:60870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60870)

Источник: [sokol_gfx.h:6388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6388) · [Адаптер LMX: image.lm2:60870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60870)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6388 (sokol: sg_query_view_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6388) · [Адаптер LMX: image.lm2:60870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60870)


<a id="method-capi_8104266ae14e5ce7"></a>
## `sg_query_view_defaults`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_view_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sg_view_desc`.

```c
SOKOL_GFX_API_DECL sg_view_desc sg_query_view_defaults ( const sg_view_desc * desc )
```

**Нативный результат:** `sg_view_desc`.

**Форма вызова [`sg_query_view_defaults`](../image.lm2#L59123):**

```lm2
image\gpu\sokol\sg_query_view_defaults(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:30543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30543) · [Адаптер LMX: image.lm2:59118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59118)

Источник: [sokol_gfx.h:6374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6374) · [Адаптер LMX: image.lm2:59118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59118)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6374 (sokol: sg_query_view_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6374) · [Адаптер LMX: image.lm2:59118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59118)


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

**Форма вызова [`sg_query_view_desc`](../image.lm2#L60922):**

```lm2
image\gpu\sokol\sg_query_view_desc(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:30474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30474) · [Адаптер LMX: image.lm2:60917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60917)

Источник: [sokol_gfx.h:6367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6367) · [Адаптер LMX: image.lm2:60917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60917)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6367 (sokol: sg_query_view_desc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6367) · [Адаптер LMX: image.lm2:60917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60917)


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

**Форма вызова [`sg_query_view_image`](../image.lm2#L60904):**

```lm2
image\gpu\sokol\sg_query_view_image(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:30360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30360) · [Адаптер LMX: image.lm2:60899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60899)

Источник: [sokol_gfx.h:6387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6387) · [Адаптер LMX: image.lm2:60899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60899)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6387 (sokol: sg_query_view_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6387) · [Адаптер LMX: image.lm2:60899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60899)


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

**Форма вызова [`sg_query_view_info`](../image.lm2#L60931):**

```lm2
image\gpu\sokol\sg_query_view_info(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:30217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30217) · [Адаптер LMX: image.lm2:60926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60926)

Источник: [sokol_gfx.h:6360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6360) · [Адаптер LMX: image.lm2:60926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60926)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6360 (sokol: sg_query_view_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6360) · [Адаптер LMX: image.lm2:60926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60926)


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

**Форма вызова [`sg_query_view_state`](../image.lm2#L60913):**

```lm2
image\gpu\sokol\sg_query_view_state(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:29328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29328) · [Адаптер LMX: image.lm2:60908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60908)

Источник: [sokol_gfx.h:6353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6353) · [Адаптер LMX: image.lm2:60908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60908)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6353 (sokol: sg_query_view_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6353) · [Адаптер LMX: image.lm2:60908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60908)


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

**Форма вызова [`sg_query_view_type`](../image.lm2#L60940):**

```lm2
image\gpu\sokol\sg_query_view_type(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:30349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30349) · [Адаптер LMX: image.lm2:60935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60935)

Источник: [sokol_gfx.h:6386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6386) · [Адаптер LMX: image.lm2:60935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60935)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6386 (sokol: sg_query_view_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6386) · [Адаптер LMX: image.lm2:60935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60935)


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

**Форма вызова [`sg_remove_commit_listener`](../image.lm2#L59945):**

```lm2
image\gpu\sokol\sg_remove_commit_listener(input_listener)
```

<a id="worked-capi_31aaf36b0a60203d"></a>
**Пример на LMX · `sg_remove_commit_listener`**

Сохраним ответ `sg_remove_commit_listener` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sg_remove_commit_listener(listener)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [sokol_gfx.h:30124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30124) · [Адаптер LMX: image.lm2:59935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59935)

Источник: [sokol_gfx.h:6294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6294) · [Адаптер LMX: image.lm2:59935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59935) · [sokol_gfx.h:6294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6294) · [Адаптер LMX: image.lm2:59935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59935)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6294 (sokol: sg_remove_commit_listener)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6294) · [Адаптер LMX: image.lm2:59935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59935)


<a id="method-capi_b34ef914245948fc"></a>
## `sg_reset_state_cache`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_reset_state_cache ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_reset_state_cache`](../image.lm2#L58669):**

```lm2
image\gpu\sokol\sg_reset_state_cache()
```

**Реализация в заголовке:** [sokol_gfx.h:29868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29868) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gfx.h:6289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6289) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6289 (sokol: sg_reset_state_cache)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6289) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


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

**Форма вызова [`sg_seal_buffer`](../image.lm2#L59875):**

```lm2
image\gpu\sokol\sg_seal_buffer(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:29972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29972) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)

Источник: [sokol_gfx.h:6332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6332) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6332 (sokol: sg_seal_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6332) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)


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

**Форма вызова [`sg_seal_image`](../image.lm2#L60272):**

```lm2
image\gpu\sokol\sg_seal_image(input_img)
```

<a id="worked-capi_1f2fd7aa907fe1c5"></a>
**Пример на LMX · `sg_seal_image`**

Посчитаем вызовы `sg_seal_image` при обработке очередного элемента.

```lm2
if: hasItem
    image\gpu\sokol\sg_seal_image(img)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [sokol_gfx.h:29987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29987) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

Источник: [sokol_gfx.h:6333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6333) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6333 (sokol: sg_seal_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6333) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)


<a id="method-capi_5ba4459c1b7e019e"></a>
## `sg_setup`

настройки и различные function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_desc` | Настройки графической подсистемы: ограничения ресурсов, выделение памяти, журнал и среда реализации. † |

```c
SOKOL_GFX_API_DECL void sg_setup ( const sg_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_setup`](../image.lm2#L58998):**

```lm2
image\gpu\sokol\sg_setup(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:28793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28793) · [Адаптер LMX: image.lm2:58992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58992)

Источник: [sokol_gfx.h:6285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6285) · [Адаптер LMX: image.lm2:58992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58992) · [sokol_gfx.h:6286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6286) · [Адаптер LMX: image.lm2:58992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58992) · [sokol_gfx.h:6286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6286) · [Адаптер LMX: image.lm2:58992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58992)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6286 (sokol: sg_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6286) · [Адаптер LMX: image.lm2:58992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58992)


<a id="method-capi_09a464e7d00e3bb1"></a>
## `sg_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_shutdown ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_shutdown`](../image.lm2#L58674):**

```lm2
image\gpu\sokol\sg_shutdown()
```

**Реализация в заголовке:** [sokol_gfx.h:28809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28809) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gfx.h:6287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6287) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6287 (sokol: sg_shutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6287) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_51fd64087da44d49"></a>
## `sg_stats_enabled`

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
SOKOL_GFX_API_DECL bool sg_stats_enabled ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`sg_stats_enabled`](../image.lm2#L58265):**

```lm2
image\gpu\sokol\sg_stats_enabled()
```

<a id="worked-capi_51fd64087da44d49"></a>
**Пример на LMX · `sg_stats_enabled`**

Сохраним ответ `sg_stats_enabled` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := image\gpu\sokol\sg_stats_enabled()
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [sokol_gfx.h:30139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30139) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

Источник: [sokol_gfx.h:6425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6425) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6425 (sokol: sg_stats_enabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6425) · [Адаптер LMX: image.lm2:58201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)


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

**Форма вызова [`sg_uninit_buffer`](../image.lm2#L59880):**

```lm2
image\gpu\sokol\sg_uninit_buffer(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:29131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29131) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)

Источник: [sokol_gfx.h:6409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6409) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6409 (sokol: sg_uninit_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6409) · [Адаптер LMX: image.lm2:59856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59856)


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

**Форма вызова [`sg_uninit_image`](../image.lm2#L60277):**

```lm2
image\gpu\sokol\sg_uninit_image(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:29145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29145) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

Источник: [sokol_gfx.h:6410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6410) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6410 (sokol: sg_uninit_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6410) · [Адаптер LMX: image.lm2:60253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60253)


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

**Форма вызова [`sg_uninit_pipeline`](../image.lm2#L60493):**

```lm2
image\gpu\sokol\sg_uninit_pipeline(input_pip)
```

**Реализация в заголовке:** [sokol_gfx.h:29187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29187) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)

Источник: [sokol_gfx.h:6413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6413) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6413 (sokol: sg_uninit_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6413) · [Адаптер LMX: image.lm2:60469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60469)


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

**Форма вызова [`sg_uninit_sampler`](../image.lm2#L60664):**

```lm2
image\gpu\sokol\sg_uninit_sampler(input_smp)
```

**Реализация в заголовке:** [sokol_gfx.h:29159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29159) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

Источник: [sokol_gfx.h:6411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6411) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6411 (sokol: sg_uninit_sampler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6411) · [Адаптер LMX: image.lm2:60645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60645)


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

**Форма вызова [`sg_uninit_shader`](../image.lm2#L60785):**

```lm2
image\gpu\sokol\sg_uninit_shader(input_shd)
```

**Реализация в заголовке:** [sokol_gfx.h:29173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29173) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)

Источник: [sokol_gfx.h:6412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6412) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6412 (sokol: sg_uninit_shader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6412) · [Адаптер LMX: image.lm2:60766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60766)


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

**Форма вызова [`sg_uninit_view`](../image.lm2#L60973):**

```lm2
image\gpu\sokol\sg_uninit_view(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:29201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29201) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)

Источник: [sokol_gfx.h:6414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6414) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6414 (sokol: sg_uninit_view)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6414) · [Адаптер LMX: image.lm2:60954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60954)


<a id="method-capi_522afd885b313bbe"></a>
## `sg_wgpu_command_encoder`

WebGPU: вернуть WGPUCommandEncoder этого frame

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_command_encoder ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sg_wgpu_command_encoder`](../image.lm2#L58070):**

```lm2
image\gpu\sokol\sg_wgpu_command_encoder()
```

**Реализация в заголовке:** [sokol_gfx.h:30826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30826) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_gfx.h:6586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6586) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6587) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6587 (sokol: sg_wgpu_command_encoder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6587) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_b441dc324649bf94"></a>
## `sg_wgpu_compute_pass_encoder`

WebGPU: возвращает WGPUComputePassEncoder текущего прохода (возвращает 0 при внешнем проходе или в проходе рендеринга)

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_compute_pass_encoder ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sg_wgpu_compute_pass_encoder`](../image.lm2#L58076):**

```lm2
image\gpu\sokol\sg_wgpu_compute_pass_encoder()
```

**Реализация в заголовке:** [sokol_gfx.h:30842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30842) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_gfx.h:6590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6590) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6591) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6591 (sokol: sg_wgpu_compute_pass_encoder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6591) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_02db78be69e2179a"></a>
## `sg_wgpu_device`

WebGPU: вернуть object WGPUDevice

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_device ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sg_wgpu_device`](../image.lm2#L58082):**

```lm2
image\gpu\sokol\sg_wgpu_device()
```

**Реализация в заголовке:** [sokol_gfx.h:30810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30810) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_gfx.h:6582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6582) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6583) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6583 (sokol: sg_wgpu_device)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6583) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_18305fb882b7ad49"></a>
## `sg_wgpu_query_buffer_info`

WebGPU: получить object ресурсов внутреннего buffer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Дескриптор графического буфера. † |

**Тип результата LMX:** `sg_wgpu_buffer_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_buffer_info sg_wgpu_query_buffer_info ( sg_buffer buf )
```

**Нативный результат:** `sg_wgpu_buffer_info`.

**Форма вызова [`sg_wgpu_query_buffer_info`](../image.lm2#L59842):**

```lm2
image\gpu\sokol\sg_wgpu_query_buffer_info(input_buf)
```

**Реализация в заголовке:** [sokol_gfx.h:30850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30850) · [Адаптер LMX: image.lm2:59836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59836)

Источник: [sokol_gfx.h:6592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6592) · [Адаптер LMX: image.lm2:59836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59836) · [sokol_gfx.h:6593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6593) · [Адаптер LMX: image.lm2:59836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59836)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6593 (sokol: sg_wgpu_query_buffer_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6593) · [Адаптер LMX: image.lm2:59836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59836)


<a id="method-capi_4b55d9ca865250f0"></a>
## `sg_wgpu_query_image_info`

WebGPU: получить внутренние object ресурсов изображения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `img` | `sg_image` | Дескриптор графического ресурса изображения. † |

**Тип результата LMX:** `sg_wgpu_image_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_image_info sg_wgpu_query_image_info ( sg_image img )
```

**Нативный результат:** `sg_wgpu_image_info`.

**Форма вызова [`sg_wgpu_query_image_info`](../image.lm2#L60249):**

```lm2
image\gpu\sokol\sg_wgpu_query_image_info(input_img)
```

**Реализация в заголовке:** [sokol_gfx.h:30864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30864) · [Адаптер LMX: image.lm2:60243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60243)

Источник: [sokol_gfx.h:6594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6594) · [Адаптер LMX: image.lm2:60243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60243) · [sokol_gfx.h:6595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6595) · [Адаптер LMX: image.lm2:60243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60243)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6595 (sokol: sg_wgpu_query_image_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6595) · [Адаптер LMX: image.lm2:60243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60243)


<a id="method-capi_c0878d80c07b28f0"></a>
## `sg_wgpu_query_pipeline_info`

WebGPU: получение object ресурсов внутреннего конвейера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Дескриптор состояния графического конвейера. † |

**Тип результата LMX:** `sg_wgpu_pipeline_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_pipeline_info sg_wgpu_query_pipeline_info ( sg_pipeline pip )
```

**Нативный результат:** `sg_wgpu_pipeline_info`.

**Форма вызова [`sg_wgpu_query_pipeline_info`](../image.lm2#L60465):**

```lm2
image\gpu\sokol\sg_wgpu_query_pipeline_info(input_pip)
```

**Реализация в заголовке:** [sokol_gfx.h:30908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30908) · [Адаптер LMX: image.lm2:60459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60459)

Источник: [sokol_gfx.h:6600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6600) · [Адаптер LMX: image.lm2:60459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60459) · [sokol_gfx.h:6601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6601) · [Адаптер LMX: image.lm2:60459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60459)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6601 (sokol: sg_wgpu_query_pipeline_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6601) · [Адаптер LMX: image.lm2:60459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60459)


<a id="method-capi_3943318bf9880b17"></a>
## `sg_wgpu_query_sampler_info`

WebGPU: получить внутренние object ресурсов сэмплера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Дескриптор состояния выборки текстуры. † |

**Тип результата LMX:** `sg_wgpu_sampler_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_sampler_info sg_wgpu_query_sampler_info ( sg_sampler smp )
```

**Нативный результат:** `sg_wgpu_sampler_info`.

**Форма вызова [`sg_wgpu_query_sampler_info`](../image.lm2#L60641):**

```lm2
image\gpu\sokol\sg_wgpu_query_sampler_info(input_smp)
```

**Реализация в заголовке:** [sokol_gfx.h:30878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30878) · [Адаптер LMX: image.lm2:60635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60635)

Источник: [sokol_gfx.h:6596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6596) · [Адаптер LMX: image.lm2:60635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60635) · [sokol_gfx.h:6597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6597) · [Адаптер LMX: image.lm2:60635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60635)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6597 (sokol: sg_wgpu_query_sampler_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6597) · [Адаптер LMX: image.lm2:60635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60635)


<a id="method-capi_40f5fd03c87f1157"></a>
## `sg_wgpu_query_shader_info`

WebGPU: получить внутренние object ресурсов shader

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Дескриптор ресурса шейдера. † |

**Тип результата LMX:** `sg_wgpu_shader_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_shader_info sg_wgpu_query_shader_info ( sg_shader shd )
```

**Нативный результат:** `sg_wgpu_shader_info`.

**Форма вызова [`sg_wgpu_query_shader_info`](../image.lm2#L60762):**

```lm2
image\gpu\sokol\sg_wgpu_query_shader_info(input_shd)
```

**Реализация в заголовке:** [sokol_gfx.h:30892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30892) · [Адаптер LMX: image.lm2:60756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60756)

Источник: [sokol_gfx.h:6598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6598) · [Адаптер LMX: image.lm2:60756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60756) · [sokol_gfx.h:6599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6599) · [Адаптер LMX: image.lm2:60756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60756)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6599 (sokol: sg_wgpu_query_shader_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6599) · [Адаптер LMX: image.lm2:60756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60756)


<a id="method-capi_f0a3959dd25d13c2"></a>
## `sg_wgpu_query_view_info`

WebGPU: получить object ресурсов внутреннего представления

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `view` | `sg_view` | Представление, выбирающее графический ресурс для операции. † |

**Тип результата LMX:** `sg_wgpu_view_info`.

```c
SOKOL_GFX_API_DECL sg_wgpu_view_info sg_wgpu_query_view_info ( sg_view view )
```

**Нативный результат:** `sg_wgpu_view_info`.

**Форма вызова [`sg_wgpu_query_view_info`](../image.lm2#L60950):**

```lm2
image\gpu\sokol\sg_wgpu_query_view_info(input_view)
```

**Реализация в заголовке:** [sokol_gfx.h:30923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30923) · [Адаптер LMX: image.lm2:60944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60944)

Источник: [sokol_gfx.h:6602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6602) · [Адаптер LMX: image.lm2:60944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60944) · [sokol_gfx.h:6603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6603) · [Адаптер LMX: image.lm2:60944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60944)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6603 (sokol: sg_wgpu_query_view_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6603) · [Адаптер LMX: image.lm2:60944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60944)


<a id="method-capi_c0bac260a452ffbb"></a>
## `sg_wgpu_queue`

WebGPU: вернуть object WGPUQueue

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_queue ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sg_wgpu_queue`](../image.lm2#L58088):**

```lm2
image\gpu\sokol\sg_wgpu_queue()
```

<a id="worked-capi_c0bac260a452ffbb"></a>
**Пример на LMX · `sg_wgpu_queue`**

Сохраним адрес, возвращённый `sg_wgpu_queue`, и проверим его перед обращением к данным.

```lm2
const: @: address := image\gpu\sokol\sg_wgpu_queue()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [sokol_gfx.h:30818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30818) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_gfx.h:6584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6584) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6585) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6585 (sokol: sg_wgpu_queue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6585) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_a400a586145299da"></a>
## `sg_wgpu_render_pass_encoder`

WebGPU: возвращает WGPURenderPassEncoder текущего прохода (возвращает 0 при внешнем проходе или в вычислительном проходе)

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @`.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_render_pass_encoder ( void )
```

**Нативный результат:** `const void *`.

**Форма вызова [`sg_wgpu_render_pass_encoder`](../image.lm2#L58094):**

```lm2
image\gpu\sokol\sg_wgpu_render_pass_encoder()
```

**Реализация в заголовке:** [sokol_gfx.h:30834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30834) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

Источник: [sokol_gfx.h:6588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6588) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968) · [sokol_gfx.h:6589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6589) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6589 (sokol: sg_wgpu_render_pass_encoder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6589) · [Адаптер LMX: image.lm2:57968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57968)


<a id="method-capi_e4308525245de0b6"></a>
## `sg_write_buffer_transient`

function обновления ресурсов (wip new resource update api)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_write_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_write_buffer_transient ( const sg_write_buffer_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_write_buffer_transient`](../image.lm2#L59134):**

```lm2
image\gpu\sokol\sg_write_buffer_transient(input_desc)
```

<a id="worked-capi_e4308525245de0b6"></a>
**Пример на LMX · `sg_write_buffer_transient`**

Посчитаем вызовы `sg_write_buffer_transient` при обработке очередного элемента.

```lm2
if: hasItem
    image\gpu\sokol\sg_write_buffer_transient(desc)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [sokol_gfx.h:29874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29874) · [Адаптер LMX: image.lm2:59128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59128)

Источник: [sokol_gfx.h:6327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6327) · [Адаптер LMX: image.lm2:59128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59128) · [sokol_gfx.h:6328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6328) · [Адаптер LMX: image.lm2:59128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59128)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6328 (sokol: sg_write_buffer_transient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6328) · [Адаптер LMX: image.lm2:59128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59128)


<a id="method-capi_912dd8f212ea1ae3"></a>
## `sg_write_buffer_unsealed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_write_buffer_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_write_buffer_unsealed ( const sg_write_buffer_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_write_buffer_unsealed`](../image.lm2#L59140):**

```lm2
image\gpu\sokol\sg_write_buffer_unsealed(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29932) · [Адаптер LMX: image.lm2:59128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59128)

Источник: [sokol_gfx.h:6330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6330) · [Адаптер LMX: image.lm2:59128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59128)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6330 (sokol: sg_write_buffer_unsealed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6330) · [Адаптер LMX: image.lm2:59128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59128)


<a id="method-capi_3697aeb466c2e525"></a>
## `sg_write_image_transient`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_write_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_write_image_transient ( const sg_write_image_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_write_image_transient`](../image.lm2#L59149):**

```lm2
image\gpu\sokol\sg_write_image_transient(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29903) · [Адаптер LMX: image.lm2:59145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)

Источник: [sokol_gfx.h:6329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6329) · [Адаптер LMX: image.lm2:59145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6329 (sokol: sg_write_image_transient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6329) · [Адаптер LMX: image.lm2:59145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)


<a id="method-capi_5682a9234617a733"></a>
## `sg_write_image_unsealed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_write_image_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

```c
SOKOL_GFX_API_DECL void sg_write_image_unsealed ( const sg_write_image_desc * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sg_write_image_unsealed`](../image.lm2#L59154):**

```lm2
image\gpu\sokol\sg_write_image_unsealed(input_desc)
```

**Реализация в заголовке:** [sokol_gfx.h:29952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29952) · [Адаптер LMX: image.lm2:59145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)

Источник: [sokol_gfx.h:6331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6331) · [Адаптер LMX: image.lm2:59145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6331 (sokol: sg_write_image_unsealed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6331) · [Адаптер LMX: image.lm2:59145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59145)


<a id="method-capi_fb695e57fb81b6d4"></a>
## `sgl_begin_line_strip`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_line_strip ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_line_strip`](../image.lm2#L58679):**

```lm2
image\gpu\sokol\sgl_begin_line_strip()
```

**Реализация в заголовке:** [sokol_gl.h:4006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4006) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-909) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:909 (sokol: sgl_begin_line_strip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-909) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_98db00389677cf27"></a>
## `sgl_begin_lines`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_lines ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_lines`](../image.lm2#L58684):**

```lm2
image\gpu\sokol\sgl_begin_lines()
```

**Реализация в заголовке:** [sokol_gl.h:3996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3996) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-908) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:908 (sokol: sgl_begin_lines)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-908) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_204c33df1aeea532"></a>
## `sgl_begin_points`

определить примитивы, каждое начало/конец — это одна команда рисования

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_points ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_points`](../image.lm2#L58690):**

```lm2
image\gpu\sokol\sgl_begin_points()
```

**Реализация в заголовке:** [sokol_gl.h:3986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3986) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-906) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_gl.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-907) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:907 (sokol: sgl_begin_points)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-907) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_14de6b79ade390bd"></a>
## `sgl_begin_quads`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_quads ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_quads`](../image.lm2#L58695):**

```lm2
image\gpu\sokol\sgl_begin_quads()
```

**Реализация в заголовке:** [sokol_gl.h:4036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4036) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-912) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:912 (sokol: sgl_begin_quads)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-912) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_6a7e834834804c21"></a>
## `sgl_begin_triangle_strip`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_triangle_strip ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_triangle_strip`](../image.lm2#L58700):**

```lm2
image\gpu\sokol\sgl_begin_triangle_strip()
```

**Реализация в заголовке:** [sokol_gl.h:4026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4026) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-911) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:911 (sokol: sgl_begin_triangle_strip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-911) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_4677b5059928f731"></a>
## `sgl_begin_triangles`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_triangles ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_begin_triangles`](../image.lm2#L58705):**

```lm2
image\gpu\sokol\sgl_begin_triangles()
```

**Реализация в заголовке:** [sokol_gl.h:4016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4016) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-910) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:910 (sokol: sgl_begin_triangles)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-910) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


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

**Форма вызова [`sgl_c1i`](../image.lm2#L61328):**

```lm2
image\gpu\sokol\sgl_c1i(input_rgba)
```

<a id="worked-capi_f47f52aeae8533b4"></a>
**Пример на LMX · `sgl_c1i`**

Посчитаем вызовы `sgl_c1i` при обработке очередного элемента.

```lm2
if: hasItem
    image\gpu\sokol\sgl_c1i(rgba)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [sokol_gl.h:4153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4153) · [Адаптер LMX: image.lm2:61319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61319)

Источник: [sokol_gl.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-903) · [Адаптер LMX: image.lm2:61319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61319) · [sokol_gl.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-903) · [Адаптер LMX: image.lm2:61319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61319)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:903 (sokol: sgl_c1i)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-903) · [Адаптер LMX: image.lm2:61319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61319)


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

**Форма вызова [`sgl_c3b`](../image.lm2#L61416):**

```lm2
image\gpu\sokol\sgl_c3b(input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_gl.h:4139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4139) · [Адаптер LMX: image.lm2:61400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61400)

Источник: [sokol_gl.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:61400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61400)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:901 (sokol: sgl_c3b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:61400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61400)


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

**Форма вызова [`sgl_c3f`](../image.lm2#L56517):**

```lm2
image\gpu\sokol\sgl_c3f(input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_gl.h:4125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4125) · [Адаптер LMX: image.lm2:56502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56502)

Источник: [sokol_gl.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-899) · [Адаптер LMX: image.lm2:56502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56502)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:899 (sokol: sgl_c3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-899) · [Адаптер LMX: image.lm2:56502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56502)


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

**Форма вызова [`sgl_c4b`](../image.lm2#L61476):**

```lm2
image\gpu\sokol\sgl_c4b(input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_gl.h:4146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4146) · [Адаптер LMX: image.lm2:61458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61458)

Источник: [sokol_gl.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-902) · [Адаптер LMX: image.lm2:61458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61458)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:902 (sokol: sgl_c4b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-902) · [Адаптер LMX: image.lm2:61458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61458)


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

**Форма вызова [`sgl_c4f`](../image.lm2#L56555):**

```lm2
image\gpu\sokol\sgl_c4f(input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_gl.h:4132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4132) · [Адаптер LMX: image.lm2:56537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56537)

Источник: [sokol_gl.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-900) · [Адаптер LMX: image.lm2:56537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56537)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:900 (sokol: sgl_c4f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-900) · [Адаптер LMX: image.lm2:56537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56537)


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

**Форма вызова [`sgl_context_draw`](../image.lm2#L61111):**

```lm2
image\gpu\sokol\sgl_context_draw(input_ctx)
```

**Реализация в заголовке:** [sokol_gl.h:4526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4526) · [Адаптер LMX: image.lm2:61107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61107)

Источник: [sokol_gl.h:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-852) · [Адаптер LMX: image.lm2:61107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61107)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:852 (sokol: sgl_context_draw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-852) · [Адаптер LMX: image.lm2:61107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61107)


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

**Форма вызова [`sgl_context_draw_layer`](../image.lm2#L57844):**

```lm2
image\gpu\sokol\sgl_context_draw_layer(input_ctx input_layer_id)
```

**Реализация в заголовке:** [sokol_gl.h:4534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4534) · [Адаптер LMX: image.lm2:57838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57838)

Источник: [sokol_gl.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-854) · [Адаптер LMX: image.lm2:57838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57838) · [sokol_gl.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-854) · [Адаптер LMX: image.lm2:57838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57838)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:854 (sokol: sgl_context_draw_layer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-854) · [Адаптер LMX: image.lm2:57838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57838)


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

**Форма вызова [`sgl_context_error`](../image.lm2#L61103):**

```lm2
image\gpu\sokol\sgl_context_error(input_ctx)
```

**Реализация в заголовке:** [sokol_gl.h:3719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3719) · [Адаптер LMX: image.lm2:61098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61098)

Источник: [sokol_gl.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-837) · [Адаптер LMX: image.lm2:61098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61098)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:837 (sokol: sgl_context_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-837) · [Адаптер LMX: image.lm2:61098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61098)


<a id="method-capi_25fb5c8f94cf28c3"></a>
## `sgl_context_make_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Графический контекст непосредственного режима и накопленное состояние рисования. † |
| `desc` | `const: @sg_pipeline_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sgl_pipeline`.

```c
SOKOL_GL_API_DECL sgl_pipeline sgl_context_make_pipeline ( sgl_context ctx , const sg_pipeline_desc * desc )
```

**Нативный результат:** `sgl_pipeline`.

**Форма вызова [`sgl_context_make_pipeline`](../image.lm2#L57856):**

```lm2
image\gpu\sokol\sgl_context_make_pipeline(input_ctx input_desc)
```

**Реализация в заголовке:** [sokol_gl.h:3806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3806) · [Адаптер LMX: image.lm2:57849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57849)

Источник: [sokol_gl.h:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-858) · [Адаптер LMX: image.lm2:57849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57849)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:858 (sokol: sgl_context_make_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-858) · [Адаптер LMX: image.lm2:57849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57849)


<a id="method-capi_1df259ab971c3aaa"></a>
## `sgl_default_context`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_default_context ( void )
```

**Нативный результат:** `sgl_context`.

**Форма вызова [`sgl_default_context`](../image.lm2#L58519):**

```lm2
image\gpu\sokol\sgl_default_context()
```

**Реализация в заголовке:** [sokol_gl.h:3772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3772) · [Адаптер LMX: image.lm2:58514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58514)

Источник: [sokol_gl.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-844) · [Адаптер LMX: image.lm2:58514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58514)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:844 (sokol: sgl_default_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-844) · [Адаптер LMX: image.lm2:58514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58514)


<a id="method-capi_ff35791416f95e1d"></a>
## `sgl_defaults`

рендеринг function состояния

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_defaults ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_defaults`](../image.lm2#L58711):**

```lm2
image\gpu\sokol\sgl_defaults()
```

**Реализация в заголовке:** [sokol_gl.h:3870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3870) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-861) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_gl.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-862) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:862 (sokol: sgl_defaults)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-862) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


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

**Форма вызова [`sgl_deg`](../image.lm2#L56485):**

```lm2
image\gpu\sokol\sgl_deg(input_rad)
```

<a id="worked-capi_1b1e43f67d853d6d"></a>
**Пример на LMX · `sgl_deg`**

Камера повернулась на пол-оборота. Выведем угол в градусах.

```lm2
float: radians := 3.14159265
float: degrees := image\gpu\sokol\sgl_deg(radians)
```

Пол-оборота соответствует 180°.

**Реализация в заголовке:** [sokol_gl.h:3735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3735) · [Адаптер LMX: image.lm2:56480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56480)

Источник: [sokol_gl.h:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-835) · [Адаптер LMX: image.lm2:56480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56480) · [sokol_gl.h:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-835) · [Адаптер LMX: image.lm2:56480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56480)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:835 (sokol: sgl_deg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-835) · [Адаптер LMX: image.lm2:56480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56480)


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

**Форма вызова [`sgl_destroy_context`](../image.lm2#L61116):**

```lm2
image\gpu\sokol\sgl_destroy_context(input_ctx)
```

**Реализация в заголовке:** [sokol_gl.h:3744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3744) · [Адаптер LMX: image.lm2:61107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61107)

Источник: [sokol_gl.h:841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-841) · [Адаптер LMX: image.lm2:61107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61107)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:841 (sokol: sgl_destroy_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-841) · [Адаптер LMX: image.lm2:61107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61107)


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

**Форма вызова [`sgl_destroy_pipeline`](../image.lm2#L61170):**

```lm2
image\gpu\sokol\sgl_destroy_pipeline(input_pip)
```

**Реализация в заголовке:** [sokol_gl.h:3816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3816) · [Адаптер LMX: image.lm2:61166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61166)

Источник: [sokol_gl.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-859) · [Адаптер LMX: image.lm2:61166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61166) · [sokol_gl.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-859) · [Адаптер LMX: image.lm2:61166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61166)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:859 (sokol: sgl_destroy_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-859) · [Адаптер LMX: image.lm2:61166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61166)


<a id="method-capi_79db40655edb8ff9"></a>
## `sgl_disable_texture`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_disable_texture ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_disable_texture`](../image.lm2#L58716):**

```lm2
image\gpu\sokol\sgl_disable_texture()
```

**Реализация в заголовке:** [sokol_gl.h:3957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3957) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-868) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:868 (sokol: sgl_disable_texture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-868) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_5048fe8a00160d67"></a>
## `sgl_draw`

рисовать записанные команды (вызов внутри прохода рендеринга sokol-gfx)

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_draw ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_draw`](../image.lm2#L58722):**

```lm2
image\gpu\sokol\sgl_draw()
```

**Реализация в заголовке:** [sokol_gl.h:4510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4510) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-850) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_gl.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-851) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:851 (sokol: sgl_draw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-851) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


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

**Форма вызова [`sgl_draw_layer`](../image.lm2#L56930):**

```lm2
image\gpu\sokol\sgl_draw_layer(input_layer_id)
```

**Реализация в заголовке:** [sokol_gl.h:4518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4518) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)

Источник: [sokol_gl.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-853) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915) · [sokol_gl.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-853) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:853 (sokol: sgl_draw_layer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-853) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)


<a id="method-capi_4c60d2dc2d5237eb"></a>
## `sgl_enable_texture`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_enable_texture ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_enable_texture`](../image.lm2#L58727):**

```lm2
image\gpu\sokol\sgl_enable_texture()
```

**Реализация в заголовке:** [sokol_gl.h:3947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3947) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-867) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:867 (sokol: sgl_enable_texture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-867) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_ede828c53c755b2d"></a>
## `sgl_end`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_end ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_end`](../image.lm2#L58732):**

```lm2
image\gpu\sokol\sgl_end()
```

**Реализация в заголовке:** [sokol_gl.h:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4046) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-937) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:937 (sokol: sgl_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-937) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_3153398117d01318"></a>
## `sgl_error`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sgl_error_t`.

```c
SOKOL_GL_API_DECL sgl_error_t sgl_error ( void )
```

**Нативный результат:** `sgl_error_t`.

**Форма вызова [`sgl_error`](../image.lm2#L58532):**

```lm2
image\gpu\sokol\sgl_error()
```

**Реализация в заголовке:** [sokol_gl.h:3707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3707) · [Адаптер LMX: image.lm2:58527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58527)

Источник: [sokol_gl.h:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-836) · [Адаптер LMX: image.lm2:58527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58527)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:836 (sokol: sgl_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-836) · [Адаптер LMX: image.lm2:58527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58527)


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

**Форма вызова [`sgl_frustum`](../image.lm2#L56466):**

```lm2
image\gpu\sokol\sgl_frustum(input_l input_r input_b input_t input_n input_f)
```

**Реализация в заголовке:** [sokol_gl.h:4435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4435) · [Адаптер LMX: image.lm2:56452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56452)

Источник: [sokol_gl.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-890) · [Адаптер LMX: image.lm2:56452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56452)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:890 (sokol: sgl_frustum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-890) · [Адаптер LMX: image.lm2:56452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56452)


<a id="method-capi_959fe8d6c4661cbd"></a>
## `sgl_get_context`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_get_context ( void )
```

**Нативный результат:** `sgl_context`.

**Форма вызова [`sgl_get_context`](../image.lm2#L58524):**

```lm2
image\gpu\sokol\sgl_get_context()
```

**Реализация в заголовке:** [sokol_gl.h:3767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3767) · [Адаптер LMX: image.lm2:58514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58514)

Источник: [sokol_gl.h:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-843) · [Адаптер LMX: image.lm2:58514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58514)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:843 (sokol: sgl_get_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-843) · [Адаптер LMX: image.lm2:58514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58514)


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

**Форма вызова [`sgl_layer`](../image.lm2#L56935):**

```lm2
image\gpu\sokol\sgl_layer(input_layer_id)
```

**Реализация в заголовке:** [sokol_gl.h:3891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3891) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)

Источник: [sokol_gl.h:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-870) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915) · [sokol_gl.h:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-870) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:870 (sokol: sgl_layer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-870) · [Адаптер LMX: image.lm2:56915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)


<a id="method-capi_42c7fa91916ee927"></a>
## `sgl_load_default_pipeline`

function stack конвейера

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_load_default_pipeline ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_load_default_pipeline`](../image.lm2#L58738):**

```lm2
image\gpu\sokol\sgl_load_default_pipeline()
```

**Реализация в заголовке:** [sokol_gl.h:3831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3831) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-872) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_gl.h:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-873) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:873 (sokol: sgl_load_default_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-873) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_e6ea5810975c532d"></a>
## `sgl_load_identity`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_load_identity ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_load_identity`](../image.lm2#L58743):**

```lm2
image\gpu\sokol\sgl_load_identity()
```

**Реализация в заголовке:** [sokol_gl.h:4352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4352) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-882) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:882 (sokol: sgl_load_identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-882) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_114204db07b44085"></a>
## `sgl_load_matrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const: @[]float` | Матрица преобразования графических координат. † |

```c
SOKOL_GL_API_DECL void sgl_load_matrix ( const float m [ 16 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_load_matrix`](../image.lm2#L56345):**

```lm2
image\gpu\sokol\sgl_load_matrix(input_m)
```

**Реализация в заголовке:** [sokol_gl.h:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4362) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)

Источник: [sokol_gl.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-883) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:883 (sokol: sgl_load_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-883) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)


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

**Форма вызова [`sgl_load_pipeline`](../image.lm2#L61175):**

```lm2
image\gpu\sokol\sgl_load_pipeline(input_pip)
```

**Реализация в заголовке:** [sokol_gl.h:3821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3821) · [Адаптер LMX: image.lm2:61166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61166)

Источник: [sokol_gl.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-874) · [Адаптер LMX: image.lm2:61166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61166) · [sokol_gl.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-874) · [Адаптер LMX: image.lm2:61166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61166)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:874 (sokol: sgl_load_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-874) · [Адаптер LMX: image.lm2:61166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61166)


<a id="method-capi_52ab74fe47b08481"></a>
## `sgl_load_transpose_matrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const: @[]float` | Матрица преобразования графических координат. † |

```c
SOKOL_GL_API_DECL void sgl_load_transpose_matrix ( const float m [ 16 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_load_transpose_matrix`](../image.lm2#L56350):**

```lm2
image\gpu\sokol\sgl_load_transpose_matrix(input_m)
```

**Реализация в заголовке:** [sokol_gl.h:4372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4372) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)

Источник: [sokol_gl.h:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-884) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:884 (sokol: sgl_load_transpose_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-884) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)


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

**Форма вызова [`sgl_lookat`](../image.lm2#L56434):**

```lm2
image\gpu\sokol\sgl_lookat(input_eye_x input_eye_y input_eye_z input_center_x input_center_y input_center_z input_up_x input_up_y input_up_z)
```

**Реализация в заголовке:** [sokol_gl.h:4465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4465) · [Адаптер LMX: image.lm2:56414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56414)

Источник: [sokol_gl.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-893) · [Адаптер LMX: image.lm2:56414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56414) · [sokol_gl.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-893) · [Адаптер LMX: image.lm2:56414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56414)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:893 (sokol: sgl_lookat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-893) · [Адаптер LMX: image.lm2:56414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56414)


<a id="method-capi_2424232952d893dd"></a>
## `sgl_make_context`

контекстные function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sgl_context_desc_t` | Настройки контекста непосредственного рисования: вместимость команд и вершин, форматы буфера кадра. † |

**Тип результата LMX:** `sgl_context`.

```c
SOKOL_GL_API_DECL sgl_context sgl_make_context ( const sgl_context_desc_t * desc )
```

**Нативный результат:** `sgl_context`.

**Форма вызова [`sgl_make_context`](../image.lm2#L59166):**

```lm2
image\gpu\sokol\sgl_make_context(input_desc)
```

<a id="worked-capi_2424232952d893dd"></a>
**Пример на LMX · `sgl_make_context`**

Соберём входные данные для `sgl_make_context` в одном описании метода.

```lm2
ReadSglMakeContext:
    const: @image\gpu\sokol\sgl_context_desc_t: desc
    return: image\gpu\sokol\sgl_context
    run:
        return: image\gpu\sokol\sgl_make_context(desc)
```

При вызове `run` получим значение типа `sgl_context`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [sokol_gl.h:3739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3739) · [Адаптер LMX: image.lm2:59159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59159)

Источник: [sokol_gl.h:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-839) · [Адаптер LMX: image.lm2:59159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59159) · [sokol_gl.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-840) · [Адаптер LMX: image.lm2:59159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59159) · [sokol_gl.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-840) · [Адаптер LMX: image.lm2:59159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59159)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:840 (sokol: sgl_make_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-840) · [Адаптер LMX: image.lm2:59159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59159)


<a id="method-capi_4e0c25d81ab4eef2"></a>
## `sgl_make_pipeline`

создавать и уничтожать object конвейера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sg_pipeline_desc` | Подготовленные настройки графического ресурса Sokol, передаваемые операции. † |

**Тип результата LMX:** `sgl_pipeline`.

```c
SOKOL_GL_API_DECL sgl_pipeline sgl_make_pipeline ( const sg_pipeline_desc * desc )
```

**Нативный результат:** `sgl_pipeline`.

**Форма вызова [`sgl_make_pipeline`](../image.lm2#L59056):**

```lm2
image\gpu\sokol\sgl_make_pipeline(input_desc)
```

<a id="worked-capi_4e0c25d81ab4eef2"></a>
**Пример на LMX · `sgl_make_pipeline`**

Соберём входные данные для `sgl_make_pipeline` в одном описании метода.

```lm2
ReadSglMakePipeline:
    const: @image\gpu\sokol\sg_pipeline_desc: desc
    return: image\gpu\sokol\sgl_pipeline
    run:
        return: image\gpu\sokol\sgl_make_pipeline(desc)
```

При вызове `run` получим значение типа `sgl_pipeline`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [sokol_gl.h:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3796) · [Адаптер LMX: image.lm2:59050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59050)

Источник: [sokol_gl.h:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-856) · [Адаптер LMX: image.lm2:59050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59050) · [sokol_gl.h:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-857) · [Адаптер LMX: image.lm2:59050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59050)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:857 (sokol: sgl_make_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-857) · [Адаптер LMX: image.lm2:59050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59050)


<a id="method-capi_f2c03cdfe2596e14"></a>
## `sgl_matrix_mode_modelview`

function матричного stack

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_modelview ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_matrix_mode_modelview`](../image.lm2#L58749):**

```lm2
image\gpu\sokol\sgl_matrix_mode_modelview()
```

**Реализация в заголовке:** [sokol_gl.h:4328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4328) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-878) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557) · [sokol_gl.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-879) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:879 (sokol: sgl_matrix_mode_modelview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-879) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_80f250092446b22c"></a>
## `sgl_matrix_mode_projection`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_projection ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_matrix_mode_projection`](../image.lm2#L58754):**

```lm2
image\gpu\sokol\sgl_matrix_mode_projection()
```

**Реализация в заголовке:** [sokol_gl.h:4336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4336) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-880) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:880 (sokol: sgl_matrix_mode_projection)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-880) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_fe1209c2f68adfdf"></a>
## `sgl_matrix_mode_texture`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_texture ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_matrix_mode_texture`](../image.lm2#L58759):**

```lm2
image\gpu\sokol\sgl_matrix_mode_texture()
```

<a id="worked-capi_fe1209c2f68adfdf"></a>
**Пример на LMX · `sgl_matrix_mode_texture`**

Вызовем `sgl_matrix_mode_texture` только при изменении настроек.

```lm2
if: settingsChanged
    image\gpu\sokol\sgl_matrix_mode_texture()
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация в заголовке:** [sokol_gl.h:4344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4344) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-881) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:881 (sokol: sgl_matrix_mode_texture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-881) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_1390ad21c9340cb8"></a>
## `sgl_mult_matrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const: @[]float` | Матрица преобразования графических координат. † |

```c
SOKOL_GL_API_DECL void sgl_mult_matrix ( const float m [ 16 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_mult_matrix`](../image.lm2#L56355):**

```lm2
image\gpu\sokol\sgl_mult_matrix(input_m)
```

**Реализация в заголовке:** [sokol_gl.h:4382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4382) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)

Источник: [sokol_gl.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-885) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:885 (sokol: sgl_mult_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-885) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)


<a id="method-capi_e4783de7923e0a49"></a>
## `sgl_mult_transpose_matrix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const: @[]float` | Матрица преобразования графических координат. † |

```c
SOKOL_GL_API_DECL void sgl_mult_transpose_matrix ( const float m [ 16 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_mult_transpose_matrix`](../image.lm2#L56360):**

```lm2
image\gpu\sokol\sgl_mult_transpose_matrix(input_m)
```

**Реализация в заголовке:** [sokol_gl.h:4393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4393) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)

Источник: [sokol_gl.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-886) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:886 (sokol: sgl_mult_transpose_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-886) · [Адаптер LMX: image.lm2:56341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56341)


<a id="method-capi_a6dc6bb289b51c75"></a>
## `sgl_num_commands`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_GL_API_DECL int sgl_num_commands ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sgl_num_commands`](../image.lm2#L58192):**

```lm2
image\gpu\sokol\sgl_num_commands()
```

**Реализация в заголовке:** [sokol_gl.h:3786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3786) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

Источник: [sokol_gl.h:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-848) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:848 (sokol: sgl_num_commands)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-848) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)


<a id="method-capi_1f329286b6de9c34"></a>
## `sgl_num_vertices`

получить информацию о записанных vertex и командах в текущем context

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
SOKOL_GL_API_DECL int sgl_num_vertices ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`sgl_num_vertices`](../image.lm2#L58198):**

```lm2
image\gpu\sokol\sgl_num_vertices()
```

<a id="worked-capi_1f329286b6de9c34"></a>
**Пример на LMX · `sgl_num_vertices`**

Сравним результат `sgl_num_vertices` с порогом 16, включая саму границу.

```lm2
int: measured := image\gpu\sokol\sgl_num_vertices()
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [sokol_gl.h:3776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3776) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

Источник: [sokol_gl.h:846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-846) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133) · [sokol_gl.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-847) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:847 (sokol: sgl_num_vertices)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-847) · [Адаптер LMX: image.lm2:58133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58133)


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

**Форма вызова [`sgl_ortho`](../image.lm2#L56476):**

```lm2
image\gpu\sokol\sgl_ortho(input_l input_r input_b input_t input_n input_f)
```

**Реализация в заголовке:** [sokol_gl.h:4445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4445) · [Адаптер LMX: image.lm2:56452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56452)

Источник: [sokol_gl.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-891) · [Адаптер LMX: image.lm2:56452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56452)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:891 (sokol: sgl_ortho)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-891) · [Адаптер LMX: image.lm2:56452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56452)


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

**Форма вызова [`sgl_perspective`](../image.lm2#L56448):**

```lm2
image\gpu\sokol\sgl_perspective(input_fov_y input_aspect input_z_near input_z_far)
```

**Реализация в заголовке:** [sokol_gl.h:4455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4455) · [Адаптер LMX: image.lm2:56438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56438)

Источник: [sokol_gl.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-892) · [Адаптер LMX: image.lm2:56438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56438) · [sokol_gl.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-892) · [Адаптер LMX: image.lm2:56438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56438)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:892 (sokol: sgl_perspective)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-892) · [Адаптер LMX: image.lm2:56438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56438)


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

**Форма вызова [`sgl_point_size`](../image.lm2#L56563):**

```lm2
image\gpu\sokol\sgl_point_size(input_s)
```

<a id="worked-capi_ef167be65ddc6c34"></a>
**Пример на LMX · `sgl_point_size`**

Посчитаем вызовы `sgl_point_size` при обработке очередного элемента.

```lm2
if: hasItem
    image\gpu\sokol\sgl_point_size(s)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [sokol_gl.h:4110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4110) · [Адаптер LMX: image.lm2:56559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56559)

Источник: [sokol_gl.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-904) · [Адаптер LMX: image.lm2:56559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56559) · [sokol_gl.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-904) · [Адаптер LMX: image.lm2:56559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56559)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:904 (sokol: sgl_point_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-904) · [Адаптер LMX: image.lm2:56559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56559)


<a id="method-capi_ab7cd9c4a2056b1a"></a>
## `sgl_pop_matrix`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_pop_matrix ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_pop_matrix`](../image.lm2#L58764):**

```lm2
image\gpu\sokol\sgl_pop_matrix()
```

**Реализация в заголовке:** [sokol_gl.h:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4494) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-895) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:895 (sokol: sgl_pop_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-895) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_8529810bf5c52993"></a>
## `sgl_pop_pipeline`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_pop_pipeline ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_pop_pipeline`](../image.lm2#L58769):**

```lm2
image\gpu\sokol\sgl_pop_pipeline()
```

**Реализация в заголовке:** [sokol_gl.h:3856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3856) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-876) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:876 (sokol: sgl_pop_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-876) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_5107f3af15bbc6e2"></a>
## `sgl_push_matrix`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_push_matrix ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_push_matrix`](../image.lm2#L58774):**

```lm2
image\gpu\sokol\sgl_push_matrix()
```

**Реализация в заголовке:** [sokol_gl.h:4475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4475) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-894) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:894 (sokol: sgl_push_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-894) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_008136473ccbe664"></a>
## `sgl_push_pipeline`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_push_pipeline ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_push_pipeline`](../image.lm2#L58779):**

```lm2
image\gpu\sokol\sgl_push_pipeline()
```

**Реализация в заголовке:** [sokol_gl.h:3841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3841) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-875) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:875 (sokol: sgl_push_pipeline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-875) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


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

**Форма вызова [`sgl_rad`](../image.lm2#L56384):**

```lm2
image\gpu\sokol\sgl_rad(input_deg)
```

**Реализация в заголовке:** [sokol_gl.h:3731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3731) · [Адаптер LMX: image.lm2:56379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56379)

Источник: [sokol_gl.h:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-834) · [Адаптер LMX: image.lm2:56379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56379) · [sokol_gl.h:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-834) · [Адаптер LMX: image.lm2:56379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56379)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:834 (sokol: sgl_rad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-834) · [Адаптер LMX: image.lm2:56379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56379)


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

**Форма вызова [`sgl_rotate`](../image.lm2#L56375):**

```lm2
image\gpu\sokol\sgl_rotate(input_angle_rad input_x input_y input_z)
```

**Реализация в заголовке:** [sokol_gl.h:4405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4405) · [Адаптер LMX: image.lm2:56365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56365)

Источник: [sokol_gl.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-887) · [Адаптер LMX: image.lm2:56365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56365) · [sokol_gl.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-887) · [Адаптер LMX: image.lm2:56365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56365)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:887 (sokol: sgl_rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-887) · [Адаптер LMX: image.lm2:56365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56365)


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

**Форма вызова [`sgl_scale`](../image.lm2#L56719):**

```lm2
image\gpu\sokol\sgl_scale(input_x input_y input_z)
```

**Реализация в заголовке:** [sokol_gl.h:4415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4415) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)

Источник: [sokol_gl.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-888) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711) · [sokol_gl.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-888) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:888 (sokol: sgl_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-888) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)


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

**Форма вызова [`sgl_scissor_rect`](../image.lm2#L57306):**

```lm2
image\gpu\sokol\sgl_scissor_rect(input_x input_y input_w input_h input_origin_top_left)
```

**Реализация в заголовке:** [sokol_gl.h:3924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3924) · [Адаптер LMX: image.lm2:57294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57294)

Источник: [sokol_gl.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-865) · [Адаптер LMX: image.lm2:57294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57294)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:865 (sokol: sgl_scissor_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-865) · [Адаптер LMX: image.lm2:57294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57294)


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

**Форма вызова [`sgl_scissor_rectf`](../image.lm2#L57077):**

```lm2
image\gpu\sokol\sgl_scissor_rectf(input_x input_y input_w input_h input_origin_top_left)
```

**Реализация в заголовке:** [sokol_gl.h:3943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3943) · [Адаптер LMX: image.lm2:57065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57065)

Источник: [sokol_gl.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-866) · [Адаптер LMX: image.lm2:57065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57065)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:866 (sokol: sgl_scissor_rectf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-866) · [Адаптер LMX: image.lm2:57065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57065)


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

**Форма вызова [`sgl_set_context`](../image.lm2#L61121):**

```lm2
image\gpu\sokol\sgl_set_context(input_ctx)
```

**Реализация в заголовке:** [sokol_gl.h:3756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3756) · [Адаптер LMX: image.lm2:61107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61107)

Источник: [sokol_gl.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-842) · [Адаптер LMX: image.lm2:61107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61107)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:842 (sokol: sgl_set_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-842) · [Адаптер LMX: image.lm2:61107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61107)


<a id="method-capi_a220f83c6ade6f9e"></a>
## `sgl_setup`

настройка/выключение/разное

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `desc` | `const: @sgl_desc_t` | Настройки непосредственного рисования и ограничения исходного контекста. † |

```c
SOKOL_GL_API_DECL void sgl_setup ( const sgl_desc_t * desc )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_setup`](../image.lm2#L59176):**

```lm2
image\gpu\sokol\sgl_setup(input_desc)
```

**Реализация в заголовке:** [sokol_gl.h:3676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3676) · [Адаптер LMX: image.lm2:59171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59171)

Источник: [sokol_gl.h:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-831) · [Адаптер LMX: image.lm2:59171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59171) · [sokol_gl.h:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-832) · [Адаптер LMX: image.lm2:59171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59171) · [sokol_gl.h:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-832) · [Адаптер LMX: image.lm2:59171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59171)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:832 (sokol: sgl_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-832) · [Адаптер LMX: image.lm2:59171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59171)


<a id="method-capi_92e388445e1634fc"></a>
## `sgl_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_shutdown ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_shutdown`](../image.lm2#L58784):**

```lm2
image\gpu\sokol\sgl_shutdown()
```

**Реализация в заголовке:** [sokol_gl.h:3690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3690) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_gl.h:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-833) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:833 (sokol: sgl_shutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-833) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)


<a id="method-capi_73998d482e47d47d"></a>
## `sgl_t2f`

эти function устанавливают только внутренний «текущий texcoord/цвет/размер точки» (действителен внутри или снаружи начала/конца)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `u` | `float` | Компонента или вектор текстурных координат. † |
| `v` | `float` | Компонента или вектор текстурных координат. † |

```c
SOKOL_GL_API_DECL void sgl_t2f ( float u , float v )
```

**Нативный результат:** `void`.

**Форма вызова [`sgl_t2f`](../image.lm2#L56575):**

```lm2
image\gpu\sokol\sgl_t2f(input_u input_v)
```

<a id="worked-capi_73998d482e47d47d"></a>
**Пример на LMX · `sgl_t2f`**

Посчитаем вызовы `sgl_t2f` при обработке очередного элемента.

```lm2
if: hasItem
    image\gpu\sokol\sgl_t2f(u v)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [sokol_gl.h:4117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4117) · [Адаптер LMX: image.lm2:56567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56567)

Источник: [sokol_gl.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-897) · [Адаптер LMX: image.lm2:56567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56567) · [sokol_gl.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-898) · [Адаптер LMX: image.lm2:56567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56567)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:898 (sokol: sgl_t2f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-898) · [Адаптер LMX: image.lm2:56567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56567)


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

**Форма вызова [`sgl_texture`](../image.lm2#L57833):**

```lm2
image\gpu\sokol\sgl_texture(input_tex_view input_smp)
```

<a id="worked-capi_63736a25f4896659"></a>
**Пример на LMX · `sgl_texture`**

Посчитаем вызовы `sgl_texture` при обработке очередного элемента.

```lm2
if: hasItem
    image\gpu\sokol\sgl_texture(tex_view smp)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [sokol_gl.h:3967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3967) · [Адаптер LMX: image.lm2:57827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57827)

Источник: [sokol_gl.h:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-869) · [Адаптер LMX: image.lm2:57827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57827)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:869 (sokol: sgl_texture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-869) · [Адаптер LMX: image.lm2:57827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57827)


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

**Форма вызова [`sgl_translate`](../image.lm2#L56726):**

```lm2
image\gpu\sokol\sgl_translate(input_x input_y input_z)
```

**Реализация в заголовке:** [sokol_gl.h:4425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4425) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)

Источник: [sokol_gl.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-889) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711) · [sokol_gl.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-889) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:889 (sokol: sgl_translate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-889) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)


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

**Форма вызова [`sgl_v2f`](../image.lm2#L56617):**

```lm2
image\gpu\sokol\sgl_v2f(input_x input_y)
```

<a id="worked-capi_ee0973f9dfade5ca"></a>
**Пример на LMX · `sgl_v2f`**

Посчитаем вызовы `sgl_v2f` при обработке очередного элемента.

```lm2
if: hasItem
    image\gpu\sokol\sgl_v2f(x y)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [sokol_gl.h:4160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4160) · [Адаптер LMX: image.lm2:56598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598)

Источник: [sokol_gl.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-913) · [Адаптер LMX: image.lm2:56598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598) · [sokol_gl.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-913) · [Адаптер LMX: image.lm2:56598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:913 (sokol: sgl_v2f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-913) · [Адаптер LMX: image.lm2:56598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56598)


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

**Форма вызова [`sgl_v2f_c1i`](../image.lm2#L57240):**

```lm2
image\gpu\sokol\sgl_v2f_c1i(input_x input_y input_rgba)
```

**Реализация в заголовке:** [sokol_gl.h:4216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4216) · [Адаптер LMX: image.lm2:57232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57232)

Источник: [sokol_gl.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-921) · [Адаптер LMX: image.lm2:57232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57232) · [sokol_gl.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-921) · [Адаптер LMX: image.lm2:57232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57232)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:921 (sokol: sgl_v2f_c1i)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-921) · [Адаптер LMX: image.lm2:57232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57232)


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

**Форма вызова [`sgl_v2f_c3b`](../image.lm2#L57257):**

```lm2
image\gpu\sokol\sgl_v2f_c3b(input_x input_y input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_gl.h:4195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4195) · [Адаптер LMX: image.lm2:57245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57245)

Источник: [sokol_gl.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-918) · [Адаптер LMX: image.lm2:57245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57245) · [sokol_gl.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-918) · [Адаптер LMX: image.lm2:57245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57245)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:918 (sokol: sgl_v2f_c3b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-918) · [Адаптер LMX: image.lm2:57245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57245)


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

**Форма вызова [`sgl_v2f_c3f`](../image.lm2#L56633):**

```lm2
image\gpu\sokol\sgl_v2f_c3f(input_x input_y input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_gl.h:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4188) · [Адаптер LMX: image.lm2:56621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56621)

Источник: [sokol_gl.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-917) · [Адаптер LMX: image.lm2:56621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56621) · [sokol_gl.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-917) · [Адаптер LMX: image.lm2:56621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56621)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:917 (sokol: sgl_v2f_c3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-917) · [Адаптер LMX: image.lm2:56621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56621)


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

**Форма вызова [`sgl_v2f_c4b`](../image.lm2#L57276):**

```lm2
image\gpu\sokol\sgl_v2f_c4b(input_x input_y input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_gl.h:4209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4209) · [Адаптер LMX: image.lm2:57262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57262)

Источник: [sokol_gl.h:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-920) · [Адаптер LMX: image.lm2:57262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57262) · [sokol_gl.h:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-920) · [Адаптер LMX: image.lm2:57262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57262)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:920 (sokol: sgl_v2f_c4b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-920) · [Адаптер LMX: image.lm2:57262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57262)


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

**Форма вызова [`sgl_v2f_c4f`](../image.lm2#L56651):**

```lm2
image\gpu\sokol\sgl_v2f_c4f(input_x input_y input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_gl.h:4202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4202) · [Адаптер LMX: image.lm2:56637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56637)

Источник: [sokol_gl.h:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-919) · [Адаптер LMX: image.lm2:56637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56637) · [sokol_gl.h:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-919) · [Адаптер LMX: image.lm2:56637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56637)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:919 (sokol: sgl_v2f_c4f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-919) · [Адаптер LMX: image.lm2:56637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56637)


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

**Форма вызова [`sgl_v2f_t2f`](../image.lm2#L56665):**

```lm2
image\gpu\sokol\sgl_v2f_t2f(input_x input_y input_u input_v)
```

**Реализация в заголовке:** [sokol_gl.h:4174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4174) · [Адаптер LMX: image.lm2:56655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56655)

Источник: [sokol_gl.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-915) · [Адаптер LMX: image.lm2:56655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56655) · [sokol_gl.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-915) · [Адаптер LMX: image.lm2:56655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56655)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:915 (sokol: sgl_v2f_t2f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-915) · [Адаптер LMX: image.lm2:56655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56655)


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

**Форма вызова [`sgl_v2f_t2f_c1i`](../image.lm2#L57128):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c1i(input_x input_y input_u input_v input_rgba)
```

**Реализация в заголовке:** [sokol_gl.h:4286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4286) · [Адаптер LMX: image.lm2:57116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57116)

Источник: [sokol_gl.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-931) · [Адаптер LMX: image.lm2:57116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57116) · [sokol_gl.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-931) · [Адаптер LMX: image.lm2:57116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57116)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:931 (sokol: sgl_v2f_t2f_c1i)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-931) · [Адаптер LMX: image.lm2:57116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57116)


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

**Форма вызова [`sgl_v2f_t2f_c3b`](../image.lm2#L57149):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c3b(input_x input_y input_u input_v input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_gl.h:4265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4265) · [Адаптер LMX: image.lm2:57133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57133)

Источник: [sokol_gl.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-928) · [Адаптер LMX: image.lm2:57133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57133) · [sokol_gl.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-928) · [Адаптер LMX: image.lm2:57133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57133)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:928 (sokol: sgl_v2f_t2f_c3b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-928) · [Адаптер LMX: image.lm2:57133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57133)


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

**Форма вызова [`sgl_v2f_t2f_c3f`](../image.lm2#L56685):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c3f(input_x input_y input_u input_v input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_gl.h:4258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4258) · [Адаптер LMX: image.lm2:56669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56669)

Источник: [sokol_gl.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-927) · [Адаптер LMX: image.lm2:56669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56669) · [sokol_gl.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-927) · [Адаптер LMX: image.lm2:56669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56669)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:927 (sokol: sgl_v2f_t2f_c3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-927) · [Адаптер LMX: image.lm2:56669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56669)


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

**Форма вызова [`sgl_v2f_t2f_c4b`](../image.lm2#L57172):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c4b(input_x input_y input_u input_v input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_gl.h:4279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4279) · [Адаптер LMX: image.lm2:57154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57154)

Источник: [sokol_gl.h:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-930) · [Адаптер LMX: image.lm2:57154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57154) · [sokol_gl.h:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-930) · [Адаптер LMX: image.lm2:57154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57154)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:930 (sokol: sgl_v2f_t2f_c4b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-930) · [Адаптер LMX: image.lm2:57154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57154)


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

**Форма вызова [`sgl_v2f_t2f_c4f`](../image.lm2#L56707):**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c4f(input_x input_y input_u input_v input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_gl.h:4272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4272) · [Адаптер LMX: image.lm2:56689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56689)

Источник: [sokol_gl.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-929) · [Адаптер LMX: image.lm2:56689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56689) · [sokol_gl.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-929) · [Адаптер LMX: image.lm2:56689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56689)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:929 (sokol: sgl_v2f_t2f_c4f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-929) · [Адаптер LMX: image.lm2:56689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56689)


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

**Форма вызова [`sgl_v3f`](../image.lm2#L56733):**

```lm2
image\gpu\sokol\sgl_v3f(input_x input_y input_z)
```

**Реализация в заголовке:** [sokol_gl.h:4167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4167) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)

Источник: [sokol_gl.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-914) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711) · [sokol_gl.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-914) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:914 (sokol: sgl_v3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-914) · [Адаптер LMX: image.lm2:56711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56711)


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

**Форма вызова [`sgl_v3f_c1i`](../image.lm2#L57187):**

```lm2
image\gpu\sokol\sgl_v3f_c1i(input_x input_y input_z input_rgba)
```

**Реализация в заголовке:** [sokol_gl.h:4251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4251) · [Адаптер LMX: image.lm2:57177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57177)

Источник: [sokol_gl.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-926) · [Адаптер LMX: image.lm2:57177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57177) · [sokol_gl.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-926) · [Адаптер LMX: image.lm2:57177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57177)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:926 (sokol: sgl_v3f_c1i)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-926) · [Адаптер LMX: image.lm2:57177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57177)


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

**Форма вызова [`sgl_v3f_c3b`](../image.lm2#L57206):**

```lm2
image\gpu\sokol\sgl_v3f_c3b(input_x input_y input_z input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_gl.h:4230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4230) · [Адаптер LMX: image.lm2:57192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57192)

Источник: [sokol_gl.h:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-923) · [Адаптер LMX: image.lm2:57192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57192) · [sokol_gl.h:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-923) · [Адаптер LMX: image.lm2:57192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57192)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:923 (sokol: sgl_v3f_c3b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-923) · [Адаптер LMX: image.lm2:57192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57192)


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

**Форма вызова [`sgl_v3f_c3f`](../image.lm2#L56751):**

```lm2
image\gpu\sokol\sgl_v3f_c3f(input_x input_y input_z input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_gl.h:4223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4223) · [Адаптер LMX: image.lm2:56737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56737)

Источник: [sokol_gl.h:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-922) · [Адаптер LMX: image.lm2:56737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56737) · [sokol_gl.h:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-922) · [Адаптер LMX: image.lm2:56737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56737)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:922 (sokol: sgl_v3f_c3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-922) · [Адаптер LMX: image.lm2:56737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56737)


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

**Форма вызова [`sgl_v3f_c4b`](../image.lm2#L57227):**

```lm2
image\gpu\sokol\sgl_v3f_c4b(input_x input_y input_z input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_gl.h:4244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4244) · [Адаптер LMX: image.lm2:57211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57211)

Источник: [sokol_gl.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-925) · [Адаптер LMX: image.lm2:57211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57211) · [sokol_gl.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-925) · [Адаптер LMX: image.lm2:57211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57211)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:925 (sokol: sgl_v3f_c4b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-925) · [Адаптер LMX: image.lm2:57211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57211)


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

**Форма вызова [`sgl_v3f_c4f`](../image.lm2#L56771):**

```lm2
image\gpu\sokol\sgl_v3f_c4f(input_x input_y input_z input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_gl.h:4237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4237) · [Адаптер LMX: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

Источник: [sokol_gl.h:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-924) · [Адаптер LMX: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_gl.h:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-924) · [Адаптер LMX: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:924 (sokol: sgl_v3f_c4f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-924) · [Адаптер LMX: image.lm2:56755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)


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

**Форма вызова [`sgl_v3f_t2f`](../image.lm2#L56787):**

```lm2
image\gpu\sokol\sgl_v3f_t2f(input_x input_y input_z input_u input_v)
```

**Реализация в заголовке:** [sokol_gl.h:4181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4181) · [Адаптер LMX: image.lm2:56775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56775)

Источник: [sokol_gl.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-916) · [Адаптер LMX: image.lm2:56775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56775) · [sokol_gl.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-916) · [Адаптер LMX: image.lm2:56775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56775)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:916 (sokol: sgl_v3f_t2f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-916) · [Адаптер LMX: image.lm2:56775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56775)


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

**Форма вызова [`sgl_v3f_t2f_c1i`](../image.lm2#L57012):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c1i(input_x input_y input_z input_u input_v input_rgba)
```

**Реализация в заголовке:** [sokol_gl.h:4321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4321) · [Адаптер LMX: image.lm2:56998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56998)

Источник: [sokol_gl.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-936) · [Адаптер LMX: image.lm2:56998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56998) · [sokol_gl.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-936) · [Адаптер LMX: image.lm2:56998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56998)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:936 (sokol: sgl_v3f_t2f_c1i)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-936) · [Адаптер LMX: image.lm2:56998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56998)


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

**Форма вызова [`sgl_v3f_t2f_c3b`](../image.lm2#L57035):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c3b(input_x input_y input_z input_u input_v input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_gl.h:4300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4300) · [Адаптер LMX: image.lm2:57017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57017)

Источник: [sokol_gl.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-933) · [Адаптер LMX: image.lm2:57017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57017) · [sokol_gl.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-933) · [Адаптер LMX: image.lm2:57017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57017)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:933 (sokol: sgl_v3f_t2f_c3b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-933) · [Адаптер LMX: image.lm2:57017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57017)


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

**Форма вызова [`sgl_v3f_t2f_c3f`](../image.lm2#L56809):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c3f(input_x input_y input_z input_u input_v input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_gl.h:4293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4293) · [Адаптер LMX: image.lm2:56791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56791)

Источник: [sokol_gl.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-932) · [Адаптер LMX: image.lm2:56791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56791) · [sokol_gl.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-932) · [Адаптер LMX: image.lm2:56791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56791)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:932 (sokol: sgl_v3f_t2f_c3f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-932) · [Адаптер LMX: image.lm2:56791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56791)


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

**Форма вызова [`sgl_v3f_t2f_c4b`](../image.lm2#L57060):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c4b(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_gl.h:4314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4314) · [Адаптер LMX: image.lm2:57040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57040)

Источник: [sokol_gl.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-935) · [Адаптер LMX: image.lm2:57040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57040) · [sokol_gl.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-935) · [Адаптер LMX: image.lm2:57040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57040)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:935 (sokol: sgl_v3f_t2f_c4b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-935) · [Адаптер LMX: image.lm2:57040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57040)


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

**Форма вызова [`sgl_v3f_t2f_c4f`](../image.lm2#L56833):**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c4f(input_x input_y input_z input_u input_v input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_gl.h:4307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4307) · [Адаптер LMX: image.lm2:56813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56813)

Источник: [sokol_gl.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-934) · [Адаптер LMX: image.lm2:56813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56813) · [sokol_gl.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-934) · [Адаптер LMX: image.lm2:56813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56813)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:934 (sokol: sgl_v3f_t2f_c4f)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-934) · [Адаптер LMX: image.lm2:56813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56813)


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

**Форма вызова [`sgl_viewport`](../image.lm2#L57315):**

```lm2
image\gpu\sokol\sgl_viewport(input_x input_y input_w input_h input_origin_top_left)
```

**Реализация в заголовке:** [sokol_gl.h:3901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3901) · [Адаптер LMX: image.lm2:57294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57294)

Источник: [sokol_gl.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-863) · [Адаптер LMX: image.lm2:57294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57294)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:863 (sokol: sgl_viewport)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-863) · [Адаптер LMX: image.lm2:57294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57294)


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

**Форма вызова [`sgl_viewportf`](../image.lm2#L57086):**

```lm2
image\gpu\sokol\sgl_viewportf(input_x input_y input_w input_h input_origin_top_left)
```

**Реализация в заголовке:** [sokol_gl.h:3920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3920) · [Адаптер LMX: image.lm2:57065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57065)

Источник: [sokol_gl.h:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-864) · [Адаптер LMX: image.lm2:57065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57065)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:864 (sokol: sgl_viewportf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-864) · [Адаптер LMX: image.lm2:57065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57065)


<a id="method-capi_9220661c6864dfa0"></a>
## `sglue_environment`

### Аргументы

Без аргументов.

**Тип результата LMX:** `sg_environment`.

```c
SOKOL_GLUE_API_DECL sg_environment sglue_environment ( void )
```

**Нативный результат:** `sg_environment`.

**Форма вызова [`sglue_environment`](../image.lm2#L58431):**

```lm2
image\gpu\sokol\sglue_environment()
```

**Реализация в заголовке:** [sokol_glue.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-159) · [Адаптер LMX: image.lm2:58426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58426)

Источник: [sokol_glue.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-106) · [Адаптер LMX: image.lm2:58426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58426)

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

**Форма вызова [`sglue_swapchain`](../image.lm2#L58503):**

```lm2
image\gpu\sokol\sglue_swapchain()
```

**Реализация в заголовке:** [sokol_glue.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:58498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58498)

Источник: [sokol_glue.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=ru#line-107) · [Адаптер LMX: image.lm2:58498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58498)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ae8f8b92a0a336f2"></a>
## `slbx_letterbox`

вычислить viewport для содержимого с фиксированным соотношением сторон 'letterboxing' во фреймбуфере с переменным соотношением сторон

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `int` | Доступная целевая ширина для содержимого с полями. † |
| `height` | `int` | Доступная целевая высота для содержимого с полями. † |
| `desc` | `const: @slbx_letterbox_desc` | Правила размещения с полями: пропорции содержимого, привязки, безопасные границы и масштабирование. † |

**Тип результата LMX:** `slbx_viewport`.

```c
SOKOL_LETTERBOX_API_DECL slbx_viewport slbx_letterbox ( int width , int height , const slbx_letterbox_desc * desc )
```

**Нативный результат:** `slbx_viewport`.

**Форма вызова [`slbx_letterbox`](../image.lm2#L57356):**

```lm2
image\gpu\sokol\slbx_letterbox(input_width input_height input_desc)
```

**Реализация в заголовке:** [sokol_letterbox.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=ru#line-198) · [Адаптер LMX: image.lm2:57345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57345)

Источник: [sokol_letterbox.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=ru#line-173) · [Адаптер LMX: image.lm2:57345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57345) · [sokol_letterbox.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=ru#line-174) · [Адаптер LMX: image.lm2:57345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57345) · [sokol_letterbox.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_letterbox.h&lang=ru#line-174) · [Адаптер LMX: image.lm2:57345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57345)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_ccf8395681f46c77"></a>
## `slog_func`

Подключите эту function к элементу структуры logger.func при инициализации любого из заголовков sokol. Например, для sokol_audio.h это будет выглядеть так:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `const: @char` | Метка подсистемы сообщения журнала. † |
| `log_level` | `uint32_t` | Уровень серьёзности сообщения журнала. † |
| `log_item` | `uint32_t` | Идентификатор записи журнала, специфичный для подсистемы. † |
| `message` | `const: @char` | Текст сообщения журнала. † |
| `line_nr` | `uint32_t` | Номер строки исходного кода, связанной с событием журнала. † |
| `filename` | `const: @char` | Имя исходного файла, связанное с диагностическим сообщением журнала. † |
| `user_data` | `@` | Место пользовательского контекста, сохранённое в сигнатуре обработчика и не используемое этим журналом. † |

```c
SOKOL_LOG_API_DECL void slog_func ( const char * tag , uint32_t log_level , uint32_t log_item , const char * message , uint32_t line_nr , const char * filename , void * user_data )
```

**Нативный результат:** `void`.

**Форма вызова [`slog_func`](../image.lm2#L56981):**

```lm2
image\gpu\sokol\slog_func(input_tag input_log_level input_log_item input_message input_line_nr input_filename input_user_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

saudio_setup(&(saudio_desc){ .logger = { .func = slog_func } });

</details>

**Реализация в заголовке:** [sokol_log.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=ru#line-252) · [Адаптер LMX: image.lm2:56963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56963)

Источник: [sokol_log.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=ru#line-124) · [Адаптер LMX: image.lm2:56963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56963) · [sokol_log.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=ru#line-134) · [Адаптер LMX: image.lm2:56963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56963) · [sokol_log.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=ru#line-134) · [Адаптер LMX: image.lm2:56963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56963) · [sokol_log.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=ru#line-252) · [Адаптер LMX: image.lm2:56963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56963)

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

**Форма вызова [`smemtrack_alloc`](../image.lm2#L57868):**

```lm2
image\gpu\sokol\smemtrack_alloc(input_size input_user_data)
```

**Реализация в заголовке:** [sokol_memtrack.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-136) · [Адаптер LMX: image.lm2:57861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57861)

Источник: [sokol_memtrack.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-99) · [Адаптер LMX: image.lm2:57861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57861) · [sokol_memtrack.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-99) · [Адаптер LMX: image.lm2:57861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57861) · [sokol_memtrack.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-136) · [Адаптер LMX: image.lm2:57861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57861)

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

**Форма вызова [`smemtrack_free`](../image.lm2#L58800):**

```lm2
image\gpu\sokol\smemtrack_free(input_ptr input_user_data)
```

**Реализация в заголовке:** [sokol_memtrack.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-152) · [Адаптер LMX: image.lm2:58794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58794)

Источник: [sokol_memtrack.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-100) · [Адаптер LMX: image.lm2:58794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58794) · [sokol_memtrack.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-100) · [Адаптер LMX: image.lm2:58794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58794) · [sokol_memtrack.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-136) · [Адаптер LMX: image.lm2:58794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58794)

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

**Форма вызова [`smemtrack_info`](../image.lm2#L58540):**

```lm2
image\gpu\sokol\smemtrack_info()
```

<a id="worked-capi_10e912279224607b"></a>
**Пример на LMX · `smemtrack_info`**

Соберём входные данные для `smemtrack_info` в одном описании метода.

```lm2
ReadSmemtrackInfo:
    return: image\gpu\sokol\smemtrack_info_t
    run:
        return: image\gpu\sokol\smemtrack_info()
```

При вызове `run` получим значение типа `smemtrack_info_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [sokol_memtrack.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-163) · [Адаптер LMX: image.lm2:58535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58535)

Источник: [sokol_memtrack.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-98) · [Адаптер LMX: image.lm2:58535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58535)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_88f4db49a709e7eb"></a>
## `sokol_main`

это всего лишь заглушка, поэтому linker не жалуется

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `argc` | `int` | Количество аргументов командной строки приложения. † |
| `argv` | `@[]@char` | Массив строк аргументов командной строки приложения. † |

**Тип результата LMX:** `sapp_desc`.

```c
extern sapp_desc sokol_main ( int argc , char * argv [ ] )
```

**Нативный результат:** `sapp_desc`.

**Форма вызова [`sokol_main`](../image.lm2#L57289):**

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

**Реализация в заголовке:** [sokol_app.h:14566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14566) · [Адаптер LMX: image.lm2:57281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57281)

Источник: [sokol_app.h:14565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14565) · [Адаптер LMX: image.lm2:57281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57281) · [sokol_app.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2196) · [Адаптер LMX: image.lm2:57281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57281) · [sokol_app.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2196) · [Адаптер LMX: image.lm2:57281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57281)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_app.h:2196 (sokol: sokol_main)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2196) · [Адаптер LMX: image.lm2:57281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57281)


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

**Форма вызова [`sshape_box_sizes`](../image.lm2#L57880):**

```lm2
image\gpu\sokol\sshape_box_sizes(input_tiles input_vertex_size)
```

**Реализация в заголовке:** [sokol_shape.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-961) · [Адаптер LMX: image.lm2:57873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57873)

Источник: [sokol_shape.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-541) · [Адаптер LMX: image.lm2:57873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57873) · [sokol_shape.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-541) · [Адаптер LMX: image.lm2:57873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57873)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_bb138bfb06eac307"></a>
## `sshape_build_box`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |
| `params` | `const: @sshape_box_t` | Настройки фигуры, задающие размеры и разбиение параллелепипеда, цвета и преобразование. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_box ( sshape_state_t * state , const sshape_box_t * params )
```

**Нативный результат:** `void`.

**Форма вызова [`sshape_build_box`](../image.lm2#L57412):**

```lm2
image\gpu\sokol\sshape_build_box(input_state input_params)
```

**Реализация в заголовке:** [sokol_shape.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1068) · [Адаптер LMX: image.lm2:57405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57405)

Источник: [sokol_shape.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:57405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57405) · [sokol_shape.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:57405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57405)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_2f3dfa252e28cfa1"></a>
## `sshape_build_cylinder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |
| `params` | `const: @sshape_cylinder_t` | Настройки фигуры, задающие радиус, высоту и разбиение цилиндра, цвета и преобразование. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_cylinder ( sshape_state_t * state , const sshape_cylinder_t * params )
```

**Нативный результат:** `void`.

**Форма вызова [`sshape_build_cylinder`](../image.lm2#L57424):**

```lm2
image\gpu\sokol\sshape_build_cylinder(input_state input_params)
```

**Реализация в заголовке:** [sokol_shape.h:1297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1297) · [Адаптер LMX: image.lm2:57417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57417)

Источник: [sokol_shape.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:57417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57417) · [sokol_shape.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:57417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57417)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_88f769846cb783ff"></a>
## `sshape_build_plane`

function построения фигур

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |
| `params` | `const: @sshape_plane_t` | Настройки фигуры, задающие размеры и разбиение плоскости, цвета и преобразование. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_plane ( sshape_state_t * state , const sshape_plane_t * params )
```

**Нативный результат:** `void`.

**Форма вызова [`sshape_build_plane`](../image.lm2#L57437):**

```lm2
image\gpu\sokol\sshape_build_plane(input_state input_params)
```

**Реализация в заголовке:** [sokol_shape.h:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1021) · [Адаптер LMX: image.lm2:57429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57429)

Источник: [sokol_shape.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-529) · [Адаптер LMX: image.lm2:57429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57429) · [sokol_shape.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:57429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57429) · [sokol_shape.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:57429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57429)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_d7ef51bc1e0c4333"></a>
## `sshape_build_sphere`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |
| `params` | `const: @sshape_sphere_t` | Настройки фигуры, задающие радиус и разбиение сферы, цвета и преобразование. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_sphere ( sshape_state_t * state , const sshape_sphere_t * params )
```

**Нативный результат:** `void`.

**Форма вызова [`sshape_build_sphere`](../image.lm2#L57449):**

```lm2
image\gpu\sokol\sshape_build_sphere(input_state input_params)
```

**Реализация в заголовке:** [sokol_shape.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1182) · [Адаптер LMX: image.lm2:57442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57442)

Источник: [sokol_shape.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:57442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57442) · [sokol_shape.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:57442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57442)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b5ece30fe812487b"></a>
## `sshape_build_torus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |
| `params` | `const: @sshape_torus_t` | Настройки фигуры, задающие радиусы и разбиение тора, цвета и преобразование. † |

```c
SOKOL_SHAPE_API_DECL void sshape_build_torus ( sshape_state_t * state , const sshape_torus_t * params )
```

**Нативный результат:** `void`.

**Форма вызова [`sshape_build_torus`](../image.lm2#L57461):**

```lm2
image\gpu\sokol\sshape_build_torus(input_state input_params)
```

**Реализация в заголовке:** [sokol_shape.h:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1388) · [Адаптер LMX: image.lm2:57454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57454)

Источник: [sokol_shape.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-534) · [Адаптер LMX: image.lm2:57454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57454) · [sokol_shape.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-534) · [Адаптер LMX: image.lm2:57454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57454)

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

**Форма вызова [`sshape_color_3b`](../image.lm2#L61396):**

```lm2
image\gpu\sokol\sshape_color_3b(input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_shape.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-925) · [Адаптер LMX: image.lm2:61387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61387)

Источник: [sokol_shape.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:61387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61387)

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

**Форма вызова [`sshape_color_3f`](../image.lm2#L56498):**

```lm2
image\gpu\sokol\sshape_color_3f(input_r input_g input_b)
```

**Реализация в заголовке:** [sokol_shape.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-917) · [Адаптер LMX: image.lm2:56489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56489)

Источник: [sokol_shape.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-558) · [Адаптер LMX: image.lm2:56489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56489)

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

**Форма вызова [`sshape_color_4b`](../image.lm2#L61454):**

```lm2
image\gpu\sokol\sshape_color_4b(input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_shape.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-921) · [Адаптер LMX: image.lm2:61443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61443)

Источник: [sokol_shape.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:61443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61443)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e44a5a10b236f44b"></a>
## `sshape_color_4f`

вспомогательные function для создания упакованного значения цвета из чисел с плавающей запятой или byte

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

**Нативный результат:** `uint32_t`.

**Форма вызова [`sshape_color_4f`](../image.lm2#L56533):**

```lm2
image\gpu\sokol\sshape_color_4f(input_r input_g input_b input_a)
```

**Реализация в заголовке:** [sokol_shape.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-913) · [Адаптер LMX: image.lm2:56521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56521)

Источник: [sokol_shape.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-556) · [Адаптер LMX: image.lm2:56521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56521) · [sokol_shape.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-557) · [Адаптер LMX: image.lm2:56521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56521)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_20d4510bb5648212"></a>
## `sshape_color_vertex_attr_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `const: @sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_color_vertex_attr_state ( const sshape_state_t * state )
```

**Нативный результат:** `sg_vertex_attr_state`.

**Форма вызова [`sshape_color_vertex_attr_state`](../image.lm2#L59212):**

```lm2
image\gpu\sokol\sshape_color_vertex_attr_state(input_state)
```

**Реализация в заголовке:** [sokol_shape.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1520) · [Адаптер LMX: image.lm2:59207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59207)

Источник: [sokol_shape.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-554) · [Адаптер LMX: image.lm2:59207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59207)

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

**Форма вызова [`sshape_cylinder_sizes`](../image.lm2#L57914):**

```lm2
image\gpu\sokol\sshape_cylinder_sizes(input_slices input_stacks input_vertex_size)
```

**Реализация в заголовке:** [sokol_shape.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-983) · [Адаптер LMX: image.lm2:57905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57905)

Источник: [sokol_shape.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-543) · [Адаптер LMX: image.lm2:57905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57905) · [sokol_shape.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-543) · [Адаптер LMX: image.lm2:57905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57905)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_e8fe70b4048cad60"></a>
## `sshape_element_range`

извлечь структуры desc sokol-gfx и диапазоны примитивов из состояния сборки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `const: @sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sshape_element_range_t`.

```c
SOKOL_SHAPE_API_DECL sshape_element_range_t sshape_element_range ( const sshape_state_t * state )
```

**Нативный результат:** `sshape_element_range_t`.

**Форма вызова [`sshape_element_range`](../image.lm2#L59246):**

```lm2
image\gpu\sokol\sshape_element_range(input_state)
```

**Реализация в заголовке:** [sokol_shape.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1472) · [Адаптер LMX: image.lm2:59240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59240)

Источник: [sokol_shape.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-546) · [Адаптер LMX: image.lm2:59240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59240) · [sokol_shape.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-547) · [Адаптер LMX: image.lm2:59240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59240)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_10ddf5641d41d16f"></a>
## `sshape_index_buffer_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `const: @sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_buffer_desc`.

```c
SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_index_buffer_desc ( const sshape_state_t * state )
```

**Нативный результат:** `sg_buffer_desc`.

**Форма вызова [`sshape_index_buffer_desc`](../image.lm2#L59198):**

```lm2
image\gpu\sokol\sshape_index_buffer_desc(input_state)
```

**Реализация в заголовке:** [sokol_shape.h:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1461) · [Адаптер LMX: image.lm2:59193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59193)

Источник: [sokol_shape.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-549) · [Адаптер LMX: image.lm2:59193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59193)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_33b57831e88b8c83"></a>
## `sshape_mat4`

function адаптера для заполнения матричной структуры из универсального float[16] array

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const: @[]float` | Шестнадцать элементов матрицы, преобразуемых в матричное представление библиотеки фигур. † |

**Тип результата LMX:** `sshape_mat4_t`.

```c
SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4 ( const float m [ 16 ] )
```

**Нативный результат:** `sshape_mat4_t`.

**Форма вызова [`sshape_mat4`](../image.lm2#L56332):**

```lm2
image\gpu\sokol\sshape_mat4(input_m)
```

**Реализация в заголовке:** [sokol_shape.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-929) · [Адаптер LMX: image.lm2:56326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56326)

Источник: [sokol_shape.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-562) · [Адаптер LMX: image.lm2:56326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56326) · [sokol_shape.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-563) · [Адаптер LMX: image.lm2:56326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56326) · [sokol_shape.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-563) · [Адаптер LMX: image.lm2:56326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56326)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_06a982e736453aa7"></a>
## `sshape_mat4_transpose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `const: @[]float` | Шестнадцать элементов матрицы, преобразуемых в матричное представление библиотеки фигур. † |

**Тип результата LMX:** `sshape_mat4_t`.

```c
SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4_transpose ( const float m [ 16 ] )
```

**Нативный результат:** `sshape_mat4_t`.

**Форма вызова [`sshape_mat4_transpose`](../image.lm2#L56337):**

```lm2
image\gpu\sokol\sshape_mat4_transpose(input_m)
```

**Реализация в заголовке:** [sokol_shape.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-935) · [Адаптер LMX: image.lm2:56326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56326)

Источник: [sokol_shape.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:56326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56326) · [sokol_shape.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:56326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56326)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_407b8db760dc964e"></a>
## `sshape_normal_vertex_attr_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `const: @sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_normal_vertex_attr_state ( const sshape_state_t * state )
```

**Нативный результат:** `sg_vertex_attr_state`.

**Форма вызова [`sshape_normal_vertex_attr_state`](../image.lm2#L59217):**

```lm2
image\gpu\sokol\sshape_normal_vertex_attr_state(input_state)
```

**Реализация в заголовке:** [sokol_shape.h:1500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1500) · [Адаптер LMX: image.lm2:59207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59207)

Источник: [sokol_shape.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-552) · [Адаптер LMX: image.lm2:59207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59207)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_54817bff2d3a6f29"></a>
## `sshape_plane_sizes`

запросить требуемые размеры buffer vertex и index в byte

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tiles` | `uint32_t` | Количество разбиений вдоль плоскости или грани параллелепипеда. † |
| `vertex_size` | `size_t` | Размер одной выходной записи вершины в байтах. † |

**Тип результата LMX:** `sshape_sizes_t`.

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_plane_sizes ( uint32_t tiles , size_t vertex_size )
```

**Нативный результат:** `sshape_sizes_t`.

**Форма вызова [`sshape_plane_sizes`](../image.lm2#L57887):**

```lm2
image\gpu\sokol\sshape_plane_sizes(input_tiles input_vertex_size)
```

**Реализация в заголовке:** [sokol_shape.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-950) · [Адаптер LMX: image.lm2:57873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57873)

Источник: [sokol_shape.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-539) · [Адаптер LMX: image.lm2:57873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57873) · [sokol_shape.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-540) · [Адаптер LMX: image.lm2:57873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57873) · [sokol_shape.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-540) · [Адаптер LMX: image.lm2:57873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57873)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_861820bd17512a5b"></a>
## `sshape_position_vertex_attr_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `const: @sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_position_vertex_attr_state ( const sshape_state_t * state )
```

**Нативный результат:** `sg_vertex_attr_state`.

**Форма вызова [`sshape_position_vertex_attr_state`](../image.lm2#L59222):**

```lm2
image\gpu\sokol\sshape_position_vertex_attr_state(input_state)
```

**Реализация в заголовке:** [sokol_shape.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1492) · [Адаптер LMX: image.lm2:59207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59207)

Источник: [sokol_shape.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-551) · [Адаптер LMX: image.lm2:59207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59207)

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

**Форма вызова [`sshape_sphere_sizes`](../image.lm2#L57921):**

```lm2
image\gpu\sokol\sshape_sphere_sizes(input_slices input_stacks input_vertex_size)
```

**Реализация в заголовке:** [sokol_shape.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-972) · [Адаптер LMX: image.lm2:57905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57905)

Источник: [sokol_shape.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-542) · [Адаптер LMX: image.lm2:57905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57905) · [sokol_shape.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-542) · [Адаптер LMX: image.lm2:57905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57905)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_02bef11f0222fa28"></a>
## `sshape_texcoord_vertex_attr_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `const: @sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_vertex_attr_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_texcoord_vertex_attr_state ( const sshape_state_t * state )
```

**Нативный результат:** `sg_vertex_attr_state`.

**Форма вызова [`sshape_texcoord_vertex_attr_state`](../image.lm2#L59227):**

```lm2
image\gpu\sokol\sshape_texcoord_vertex_attr_state(input_state)
```

**Реализация в заголовке:** [sokol_shape.h:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1510) · [Адаптер LMX: image.lm2:59207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59207)

Источник: [sokol_shape.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-553) · [Адаптер LMX: image.lm2:59207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59207)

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

**Форма вызова [`sshape_torus_sizes`](../image.lm2#L57901):**

```lm2
image\gpu\sokol\sshape_torus_sizes(input_sides input_rings input_vertex_size)
```

**Реализация в заголовке:** [sokol_shape.h:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-994) · [Адаптер LMX: image.lm2:57892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57892)

Источник: [sokol_shape.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-544) · [Адаптер LMX: image.lm2:57892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57892) · [sokol_shape.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-544) · [Адаптер LMX: image.lm2:57892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57892)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a106733f86649417"></a>
## `sshape_vertex_buffer_desc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `const: @sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_buffer_desc`.

```c
SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_vertex_buffer_desc ( const sshape_state_t * state )
```

**Нативный результат:** `sg_buffer_desc`.

**Форма вызова [`sshape_vertex_buffer_desc`](../image.lm2#L59203):**

```lm2
image\gpu\sokol\sshape_vertex_buffer_desc(input_state)
```

**Реализация в заголовке:** [sokol_shape.h:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1450) · [Адаптер LMX: image.lm2:59193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59193)

Источник: [sokol_shape.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-548) · [Адаптер LMX: image.lm2:59193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59193)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_021e4618d078fe8c"></a>
## `sshape_vertex_buffer_layout_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `const: @sshape_state_t` | Состояние построения фигуры со сведениями о вершинах и индексах. † |

**Тип результата LMX:** `sg_vertex_buffer_layout_state`.

```c
SOKOL_SHAPE_API_DECL sg_vertex_buffer_layout_state sshape_vertex_buffer_layout_state ( const sshape_state_t * state )
```

**Нативный результат:** `sg_vertex_buffer_layout_state`.

**Форма вызова [`sshape_vertex_buffer_layout_state`](../image.lm2#L59236):**

```lm2
image\gpu\sokol\sshape_vertex_buffer_layout_state(input_state)
```

**Реализация в заголовке:** [sokol_shape.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1485) · [Адаптер LMX: image.lm2:59231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59231)

Источник: [sokol_shape.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-550) · [Адаптер LMX: image.lm2:59231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59231)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_a85b158b48f1748e"></a>
## `sshape_vertex_size`

вычислить размер vertex с учетом необязательных компонентов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `components` | `const: @sshape_optional_components_t` | Необязательные компоненты, включаемые в каждую создаваемую запись вершины. † |

**Тип результата LMX:** `size_t`.

```c
SOKOL_SHAPE_API_DECL size_t sshape_vertex_size ( const sshape_optional_components_t * components )
```

**Нативный результат:** `size_t`.

**Форма вызова [`sshape_vertex_size`](../image.lm2#L59188):**

```lm2
image\gpu\sokol\sshape_vertex_size(input_components)
```

<a id="worked-capi_a85b158b48f1748e"></a>
**Пример на LMX · `sshape_vertex_size`**

Сравним результат `sshape_vertex_size` с порогом 16, включая саму границу.

```lm2
size_t: measured := image\gpu\sokol\sshape_vertex_size(components)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [sokol_shape.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-945) · [Адаптер LMX: image.lm2:59181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59181)

Источник: [sokol_shape.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-536) · [Адаптер LMX: image.lm2:59181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59181) · [sokol_shape.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-537) · [Адаптер LMX: image.lm2:59181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59181) · [sokol_shape.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-537) · [Адаптер LMX: image.lm2:59181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59181)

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

**Форма вызова [`stm_diff`](../image.lm2#L61349):**

```lm2
image\gpu\sokol\stm_diff(input_new_ticks input_old_ticks)
```

**Реализация в заголовке:** [sokol_time.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-250) · [Адаптер LMX: image.lm2:61342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61342)

Источник: [sokol_time.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-130) · [Адаптер LMX: image.lm2:61342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61342) · [sokol_time.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-130) · [Адаптер LMX: image.lm2:61342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61342)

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

**Форма вызова [`stm_laptime`](../image.lm2#L59256):**

```lm2
image\gpu\sokol\stm_laptime(input_last_time)
```

**Реализация в заголовке:** [sokol_time.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-263) · [Адаптер LMX: image.lm2:59251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59251)

Источник: [sokol_time.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-132) · [Адаптер LMX: image.lm2:59251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59251) · [sokol_time.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-132) · [Адаптер LMX: image.lm2:59251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59251)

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

**Форма вызова [`stm_ms`](../image.lm2#L61367):**

```lm2
image\gpu\sokol\stm_ms(input_ticks)
```

**Реализация в заголовке:** [sokol_time.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-307) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362)

Источник: [sokol_time.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-135) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362) · [sokol_time.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-135) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362)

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

**Форма вызова [`stm_now`](../image.lm2#L58554):**

```lm2
image\gpu\sokol\stm_now()
```

**Реализация в заголовке:** [sokol_time.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-229) · [Адаптер LMX: image.lm2:58543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58543)

Источник: [sokol_time.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-129) · [Адаптер LMX: image.lm2:58543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58543)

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

**Форма вызова [`stm_ns`](../image.lm2#L61372):**

```lm2
image\gpu\sokol\stm_ns(input_ticks)
```

**Реализация в заголовке:** [sokol_time.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-315) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362)

Источник: [sokol_time.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-137) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362) · [sokol_time.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-137) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362)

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

**Форма вызова [`stm_round_to_common_refresh_rate`](../image.lm2#L61338):**

```lm2
image\gpu\sokol\stm_round_to_common_refresh_rate(input_frame_ticks)
```

<a id="worked-capi_9f09852af8c33a50"></a>
**Пример на LMX · `stm_round_to_common_refresh_rate`**

Сравним результат `stm_round_to_common_refresh_rate` с порогом 16, включая саму границу.

```lm2
uint64_t: measured := image\gpu\sokol\stm_round_to_common_refresh_rate(frame_ticks)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [sokol_time.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-289) · [Адаптер LMX: image.lm2:61333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61333)

Источник: [sokol_time.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:61333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61333) · [sokol_time.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:61333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61333)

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

**Форма вызова [`stm_sec`](../image.lm2#L61377):**

```lm2
image\gpu\sokol\stm_sec(input_ticks)
```

**Реализация в заголовке:** [sokol_time.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-303) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362)

Источник: [sokol_time.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-134) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362) · [sokol_time.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-134) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)


<a id="method-capi_b78c514d2e08d6aa"></a>
## `stm_setup`

### Аргументы

Без аргументов.

```c
SOKOL_TIME_API_DECL void stm_setup ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`stm_setup`](../image.lm2#L58789):**

```lm2
image\gpu\sokol\stm_setup()
```

**Реализация в заголовке:** [sokol_time.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-211) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

Источник: [sokol_time.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-128) · [Адаптер LMX: image.lm2:58557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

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

**Форма вызова [`stm_since`](../image.lm2#L61358):**

```lm2
image\gpu\sokol\stm_since(input_start_ticks)
```

**Реализация в заголовке:** [sokol_time.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-259) · [Адаптер LMX: image.lm2:61353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61353)

Источник: [sokol_time.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-131) · [Адаптер LMX: image.lm2:61353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61353) · [sokol_time.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-131) · [Адаптер LMX: image.lm2:61353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61353)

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

**Форма вызова [`stm_us`](../image.lm2#L61382):**

```lm2
image\gpu\sokol\stm_us(input_ticks)
```

**Реализация в заголовке:** [sokol_time.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-311) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362)

Источник: [sokol_time.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-136) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362) · [sokol_time.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-136) · [Адаптер LMX: image.lm2:61362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61362)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)
