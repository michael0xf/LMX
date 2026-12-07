# graphics:sokol — справка по методам

Закреплённая версия исходников: `09558a100857`. Лицензия: zlib.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_d8a3397a06caea26"></a>
## `lmx_sokol_compiled_backend`

### Аргументы

Без аргументов.

```c
sg_backend lmx_sokol_compiled_backend ( void )
```

Скомпилированный API, доступный для запроса до того, как хост создаст context/устройство. Вместо этого восходящий sg_query_backend() описывает инициализированное состояние sg_setup.

**Native result:** `sg_backend`.

**Форма вызова:**

```lm2
image\gpu\sokol\lmx_sokol_compiled_backend()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [lmx_sokol_backend.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/graphics/include/lmx_sokol_backend.h#L7) · [lmx_sokol_backend.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/graphics/include/lmx_sokol_backend.h#L9)


<a id="method-capi_ea5fcb05c0ab645d"></a>
## `sapp_acquire_swapchain`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL sapp_swapchain sapp_acquire_swapchain ( void )
```

получить информацию о цепочке обмена для следующего прохода рендеринга цепочки обмена, вызывать ровно один раз за frame

**Native result:** `sapp_swapchain`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_acquire_swapchain()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2200](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2200) · [sokol_app.h:2201](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2201)


<a id="method-capi_0dc38fbfb164aaeb"></a>
## `sapp_android_get_native_activity`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL const void * sapp_android_get_native_activity ( void )
```

Android: получить собственный handle активности

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_android_get_native_activity()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2316](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2316) · [sokol_app.h:2317](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2317)


<a id="method-capi_1caa34253c77e7de"></a>
## `sapp_android_get_native_window`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL const void * sapp_android_get_native_window ( void )
```

Android: получить собственный window handle

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_android_get_native_window()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2318](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2318) · [sokol_app.h:2319](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2319)


<a id="method-capi_4280226fe6e1f2d1"></a>
## `sapp_bind_mouse_cursor_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Параметр исходного C-объявления. |
| `desc` | `const sapp_image_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL sapp_mouse_cursor sapp_bind_mouse_cursor_image ( sapp_mouse_cursor cursor , const sapp_image_desc * desc )
```

свяжите собственное изображение курсора мыши с записью перечисления sapp_mouse_cursor

**Native result:** `sapp_mouse_cursor`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_bind_mouse_cursor_image(cursor := input_cursor; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2243](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2243) · [sokol_app.h:2244](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2244)


<a id="method-capi_20d3718a1efdda46"></a>
## `sapp_cancel_quit`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_cancel_quit ( void )
```

отменить ожидающий выход (когда получен SAPP_EVENTTYPE_QUIT_REQUESTED)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_cancel_quit()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2253](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2253) · [sokol_app.h:2254](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2254)


<a id="method-capi_c82c74ae38032841"></a>
## `sapp_color_format`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL sapp_pixel_format sapp_color_format ( void )
```

получить format пикселей цветового framebuffer по умолчанию

**Native result:** `sapp_pixel_format`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_color_format()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2213](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2213) · [sokol_app.h:2214](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2214)


<a id="method-capi_80674dcc4a1400e8"></a>
## `sapp_consume_event`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_consume_event ( void )
```

вызвать callback внутреннего события, чтобы использовать текущее событие (не пересылать на платформу)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_consume_event()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2257](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2257) · [sokol_app.h:2258](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2258)


<a id="method-capi_56db0f47188acfa0"></a>
## `sapp_d3d11_get_swap_chain`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL const void * sapp_d3d11_get_swap_chain ( void )
```

D3D11: получить pointer на object IDXGISwapChain.

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_d3d11_get_swap_chain()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2298](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2298) · [sokol_app.h:2299](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2299)


<a id="method-capi_fa045acd9bd93e4f"></a>
## `sapp_depth_format`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL sapp_pixel_format sapp_depth_format ( void )
```

получить format пикселей глубины framebuffer по умолчанию

**Native result:** `sapp_pixel_format`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_depth_format()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2215](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2215) · [sokol_app.h:2216](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2216)


<a id="method-capi_9080c6cabed50b03"></a>
## `sapp_dpi_scale`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL float sapp_dpi_scale ( void )
```

возвращает коэффициент масштабирования dpi (пиксели окна в пиксели framebuffer)

**Native result:** `float`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_dpi_scale()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2221](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2221) · [sokol_app.h:2222](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2222)


<a id="method-capi_88a795716111079c"></a>
## `sapp_egl_get_context`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL const void * sapp_egl_get_context ( void )
```

EGL: получить object EGLContext

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_egl_get_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2283](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2283) · [sokol_app.h:2284](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2284)


<a id="method-capi_2e1b6fe12d0bd646"></a>
## `sapp_egl_get_display`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL const void * sapp_egl_get_display ( void )
```

EGL: получить object EGLDisplay

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_egl_get_display()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2281](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2281) · [sokol_app.h:2282](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2282)


<a id="method-capi_8f6d09523ef35872"></a>
## `sapp_frame_count`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL uint64_t sapp_frame_count ( void )
```

получить текущий счетчик frame (для сравнения с sapp_event.frame_count)

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_frame_count()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2259](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2259) · [sokol_app.h:2260](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2260)


<a id="method-capi_a6411ebad487be8d"></a>
## `sapp_frame_duration`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL double sapp_frame_duration ( void )
```

получить усредненную/сглаженную длительность frame в секундах

**Native result:** `double`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_frame_duration()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2261](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2261) · [sokol_app.h:2262](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2262)


<a id="method-capi_27d99a95fa7349c7"></a>
## `sapp_frame_duration_unfiltered`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL double sapp_frame_duration_unfiltered ( void )
```

получить 'raw' длительность нефильтрованного frame в секундах

**Native result:** `double`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_frame_duration_unfiltered()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2263](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2263) · [sokol_app.h:2264](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2264)


<a id="method-capi_f719405f94d55f13"></a>
## `sapp_get_clipboard_string`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL const char * sapp_get_clipboard_string ( void )
```

прочитать string из буфера обмена (обычно во время SAPP_EVENTTYPE_CLIPBOARD_PASTED)

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_get_clipboard_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2267](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2267) · [sokol_app.h:2268](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2268)


<a id="method-capi_f67e8a425105e334"></a>
## `sapp_get_dropped_file_path`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `index` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL const char * sapp_get_dropped_file_path ( int index )
```

получает пути к удаленным файлам

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_get_dropped_file_path(index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2275](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2275) · [sokol_app.h:2276](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2276)


<a id="method-capi_7fd7ba67608b0f7f"></a>
## `sapp_get_environment`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL sapp_environment sapp_get_environment ( void )
```

получить информацию о среде выполнения

**Native result:** `sapp_environment`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_get_environment()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2198](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2198) · [sokol_app.h:2199](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2199)


<a id="method-capi_37d26a94174446af"></a>
## `sapp_get_mouse_cursor`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL sapp_mouse_cursor sapp_get_mouse_cursor ( void )
```

получить текущий type курсора мыши

**Native result:** `sapp_mouse_cursor`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_get_mouse_cursor()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2241](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2241) · [sokol_app.h:2242](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2242)


<a id="method-capi_4a53f0adacf3d09f"></a>
## `sapp_get_num_dropped_files`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL int sapp_get_num_dropped_files ( void )
```

получает общее количество удаленных файлов (после события SAPP_EVENTTYPE_FILES_DROPPED)

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_get_num_dropped_files()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2273](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2273) · [sokol_app.h:2274](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2274)


<a id="method-capi_c4b7cf648a223473"></a>
## `sapp_gl_get_major_version`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL int sapp_gl_get_major_version ( void )
```

GL: получить основную версию

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_gl_get_major_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2304](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2304) · [sokol_app.h:2305](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2305)


<a id="method-capi_5f5665eced2a0e2a"></a>
## `sapp_gl_get_minor_version`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL int sapp_gl_get_minor_version ( void )
```

GL: получить минорную версию

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_gl_get_minor_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2306](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2306) · [sokol_app.h:2307](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2307)


<a id="method-capi_e07b2847eda459da"></a>
## `sapp_gl_is_gles`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL bool sapp_gl_is_gles ( void )
```

GL: возвращает true, если context GLES.

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_gl_is_gles()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2308](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2308) · [sokol_app.h:2309](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2309)


<a id="method-capi_49df59d9cce996ad"></a>
## `sapp_height`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL int sapp_height ( void )
```

возвращает текущую высоту фреймбуфера в пикселях

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_height()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2209](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2209) · [sokol_app.h:2210](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2210)


<a id="method-capi_92c9b5f64733519e"></a>
## `sapp_heightf`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL float sapp_heightf ( void )
```

то же, что sapp_height(), но возвращает float

**Native result:** `float`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_heightf()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2211](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2211) · [sokol_app.h:2212](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2212)


<a id="method-capi_61014fbc9ed4db07"></a>
## `sapp_high_dpi`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL bool sapp_high_dpi ( void )
```

возвращает true, когда high_dpi был запрошен и фактически выполняется в сценарии с высоким разрешением

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_high_dpi()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2219](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2219) · [sokol_app.h:2220](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2220)


<a id="method-capi_115d6c5f6c6f923e"></a>
## `sapp_html5_ask_leave_site`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ask` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL void sapp_html5_ask_leave_site ( bool ask )
```

HTML5: включить или отключить аппаратное диалоговое окно "Leave Site?".

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_html5_ask_leave_site(ask := input_ask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2286](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2286) · [sokol_app.h:2287](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2287)


<a id="method-capi_f9c702824701754a"></a>
## `sapp_html5_fetch_dropped_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `request` | `const sapp_html5_fetch_request *` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL void sapp_html5_fetch_dropped_file ( const sapp_html5_fetch_request * request )
```

HTML5: асинхронно загружать содержимое переброшенного файла.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_html5_fetch_dropped_file(request := input_request)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2290](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2290) · [sokol_app.h:2291](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2291)


<a id="method-capi_083771a9cc950cc0"></a>
## `sapp_html5_get_dropped_file_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `index` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL uint32_t sapp_html5_get_dropped_file_size ( int index )
```

HTML5: получить размер переброшенного файла в byte.

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_html5_get_dropped_file_size(index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2288](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2288) · [sokol_app.h:2289](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2289)


<a id="method-capi_c6812a963cca1085"></a>
## `sapp_ios_get_window`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL const void * sapp_ios_get_window ( void )
```

iOS: получить мостовой pointer на iOS UIWindow.

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_ios_get_window()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2295](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2295) · [sokol_app.h:2296](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2296)


<a id="method-capi_a8952dcd462fe061"></a>
## `sapp_is_fullscreen`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL bool sapp_is_fullscreen ( void )
```

запросить полноэкранный режим

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_is_fullscreen()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2227](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2227) · [sokol_app.h:2228](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2228)


<a id="method-capi_8258145ffae37235"></a>
## `sapp_isvalid`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL bool sapp_isvalid ( void )
```

возвращает true после инициализации приложения sokol

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_isvalid()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2203](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2203) · [sokol_app.h:2204](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2204)


<a id="method-capi_09b7d6954ccbf63e"></a>
## `sapp_keyboard_shown`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL bool sapp_keyboard_shown ( void )
```

вернуть true, если в данный момент отображается экранная клавиатура мобильного устройства

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_keyboard_shown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2225](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2225) · [sokol_app.h:2226](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2226)


<a id="method-capi_ba882ce11468e55a"></a>
## `sapp_lock_mouse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lock` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL void sapp_lock_mouse ( bool lock )
```

включить/выключить режим lock pointer мыши

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_lock_mouse(lock := input_lock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2235](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2235) · [sokol_app.h:2236](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2236)


<a id="method-capi_cb8db6d5b7fc4ce9"></a>
## `sapp_macos_get_window`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL const void * sapp_macos_get_window ( void )
```

macOS: получить мостовой pointer на macOS NSWindow.

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_macos_get_window()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2293](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2293) · [sokol_app.h:2294](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2294)


<a id="method-capi_855b2eeaa5fe6064"></a>
## `sapp_mouse_locked`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL bool sapp_mouse_locked ( void )
```

возвращает true, если находится в режиме lock pointer мыши (это может переключиться через несколько frame)

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_mouse_locked()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2237](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2237) · [sokol_app.h:2238](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2238)


<a id="method-capi_6c5c5270c1bb6cbc"></a>
## `sapp_mouse_shown`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL bool sapp_mouse_shown ( void )
```

показать или скрыть курсор мыши

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_mouse_shown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2233](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2233) · [sokol_app.h:2234](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2234)


<a id="method-capi_8357d0cbe844e672"></a>
## `sapp_query_desc`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL sapp_desc sapp_query_desc ( void )
```

вернуть копию structure sapp_desc

**Native result:** `sapp_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_query_desc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2249](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2249) · [sokol_app.h:2250](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2250)


<a id="method-capi_490a09576b9fb415"></a>
## `sapp_quit`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_quit ( void )
```

инициировать "hard quit" (закрыть приложение без отправки SAPP_EVENTTYPE_QUIT_REQUESTED)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_quit()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2255](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2255) · [sokol_app.h:2256](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2256)


<a id="method-capi_da473aa61e98e4e4"></a>
## `sapp_request_quit`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_request_quit ( void )
```

инициировать "soft quit" (отправляет SAPP_EVENTTYPE_QUIT_REQUESTED)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_request_quit()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2251](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2251) · [sokol_app.h:2252](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2252)


<a id="method-capi_235e5a78a9c0715a"></a>
## `sapp_run`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sapp_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL void sapp_run ( const sapp_desc * desc )
```

специальная function запуска для SOKOL_NO_ENTRY (в стандартном режиме это пустая заглушка)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_run(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2278](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2278) · [sokol_app.h:2279](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2279)


<a id="method-capi_0d9435c8130395e8"></a>
## `sapp_sample_count`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL int sapp_sample_count ( void )
```

получить количество выборок framebuffer по умолчанию

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_sample_count()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2217](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2217) · [sokol_app.h:2218](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2218)


<a id="method-capi_8876c61ce2715fb6"></a>
## `sapp_set_clipboard_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL void sapp_set_clipboard_string ( const char * str )
```

записать string в буфер обмена

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_set_clipboard_string(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2265](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2265) · [sokol_app.h:2266](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2266)


<a id="method-capi_64fc134a29f79b1f"></a>
## `sapp_set_icon`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `icon_desc` | `const sapp_icon_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL void sapp_set_icon ( const sapp_icon_desc * icon_desc )
```

установить значок окна (только в Windows и Linux)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_set_icon(icon_desc := input_icon_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2271](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2271) · [sokol_app.h:2272](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2272)


<a id="method-capi_4f9a788a55e2a66d"></a>
## `sapp_set_mouse_cursor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL void sapp_set_mouse_cursor ( sapp_mouse_cursor cursor )
```

установить type курсора мыши

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_set_mouse_cursor(cursor := input_cursor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2239](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2239) · [sokol_app.h:2240](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2240)


<a id="method-capi_a16182cb1264fa3c"></a>
## `sapp_set_window_title`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL void sapp_set_window_title ( const char * str )
```

установить заголовок окна (только на настольных платформах)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_set_window_title(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2269](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2269) · [sokol_app.h:2270](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2270)


<a id="method-capi_466f09151d4ab72e"></a>
## `sapp_show_keyboard`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `show` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL void sapp_show_keyboard ( bool show )
```

показать или скрыть экранную клавиатуру мобильного устройства

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_show_keyboard(show := input_show)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2223](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2223) · [sokol_app.h:2224](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2224)


<a id="method-capi_84398679bc19841f"></a>
## `sapp_show_mouse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `show` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL void sapp_show_mouse ( bool show )
```

показать или скрыть курсор мыши

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_show_mouse(show := input_show)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2231](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2231) · [sokol_app.h:2232](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2232)


<a id="method-capi_5cad4510bc023e6b"></a>
## `sapp_toggle_fullscreen`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void sapp_toggle_fullscreen ( void )
```

переключить полноэкранный режим

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_toggle_fullscreen()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2229](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2229) · [sokol_app.h:2230](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2230)


<a id="method-capi_f22c39375ce23287"></a>
## `sapp_unbind_mouse_cursor_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cursor` | `sapp_mouse_cursor` | Параметр исходного C-объявления. |

```c
SOKOL_APP_API_DECL void sapp_unbind_mouse_cursor_image ( sapp_mouse_cursor cursor )
```

восстановить запись перечисления sapp_mouse_cursor до системного вида по умолчанию

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_unbind_mouse_cursor_image(cursor := input_cursor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:2245](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2245) · [sokol_app.h:2246](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2246)


<a id="method-capi_57f4d59185203e75"></a>
## `sapp_userdata`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL void * sapp_userdata ( void )
```

вернуть pointer пользовательских данных, опционально предоставленный в sapp_desc

**Native result:** `void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_userdata()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2247](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2247) · [sokol_app.h:2248](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2248)


<a id="method-capi_02bac28d5695febe"></a>
## `sapp_width`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL int sapp_width ( void )
```

возвращает текущую ширину фреймбуфера в пикселях

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_width()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2205](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2205) · [sokol_app.h:2206](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2206)


<a id="method-capi_f96bdd372983d3d9"></a>
## `sapp_widthf`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL float sapp_widthf ( void )
```

то же, что sapp_width(), но возвращает float

**Native result:** `float`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_widthf()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2207](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2207) · [sokol_app.h:2208](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2208)


<a id="method-capi_25d842952495a37f"></a>
## `sapp_win32_get_hwnd`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL const void * sapp_win32_get_hwnd ( void )
```

Win32: получите window handle HWND

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_win32_get_hwnd()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2301](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2301) · [sokol_app.h:2302](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2302)


<a id="method-capi_d19225752bc91e1d"></a>
## `sapp_x11_get_display`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL const void * sapp_x11_get_display ( void )
```

X11: получить дисплей

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_x11_get_display()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2313](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2313) · [sokol_app.h:2314](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2314)


<a id="method-capi_e2b0c3a3732168e4"></a>
## `sapp_x11_get_window`

### Аргументы

Без аргументов.

```c
SOKOL_APP_API_DECL const void * sapp_x11_get_window ( void )
```

X11: получить окно

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sapp_x11_get_window()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_app.h:2311](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2311) · [sokol_app.h:2312](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2312)


<a id="method-capi_fe8abf2eb106b130"></a>
## `sargs_boolean`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
SOKOL_ARGS_API_DECL bool sargs_boolean ( const char * key )
```

вернуть true, если значение ключа равно "true", "yes", "on"  или существующий ключ не имеет значения

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_boolean(key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_args.h:350](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L350) · [sokol_args.h:351](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L351)


<a id="method-capi_dee5fc551c304078"></a>
## `sargs_equals`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `const char *` | Параметр исходного C-объявления. |
| `val` | `const char *` | Параметр исходного C-объявления. |

```c
SOKOL_ARGS_API_DECL bool sargs_equals ( const char * key , const char * val )
```

вернуть true, если val arg соответствует значению, связанному с ключом

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_equals(key := input_key; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_args.h:348](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L348) · [sokol_args.h:349](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L349)


<a id="method-capi_994190245292b1f9"></a>
## `sargs_exists`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
SOKOL_ARGS_API_DECL bool sargs_exists ( const char * key )
```

проверить, существует ли argument по имени ключа

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_exists(key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_args.h:342](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L342) · [sokol_args.h:343](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L343)


<a id="method-capi_d63dee681f910296"></a>
## `sargs_find`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
SOKOL_ARGS_API_DECL int sargs_find ( const char * key )
```

получить index аргумента по имени ключа, вернуть -1, если он не существует

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_find(key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_args.h:352](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L352) · [sokol_args.h:353](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L353)


<a id="method-capi_222b6bf6e6ff7fc2"></a>
## `sargs_isvalid`

### Аргументы

Без аргументов.

```c
SOKOL_ARGS_API_DECL bool sargs_isvalid ( void )
```

true между sargs_setup() и sargs_shutdown()

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_isvalid()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_args.h:340](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L340) · [sokol_args.h:341](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L341)


<a id="method-capi_7230a82a34f47566"></a>
## `sargs_key_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `index` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_ARGS_API_DECL const char * sargs_key_at ( int index )
```

получить ключевое имя argument по index или пустую string

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_key_at(index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_args.h:356](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L356) · [sokol_args.h:357](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L357)


<a id="method-capi_e48bd3f1f2923583"></a>
## `sargs_num_args`

### Аргументы

Без аргументов.

```c
SOKOL_ARGS_API_DECL int sargs_num_args ( void )
```

получить количество проанализированных argument

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_num_args()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_args.h:354](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L354) · [sokol_args.h:355](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L355)


<a id="method-capi_2571d1b93ea694fe"></a>
## `sargs_setup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sargs_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_ARGS_API_DECL void sargs_setup ( const sargs_desc * desc )
```

настройка сокол-args

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_setup(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_args.h:336](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L336) · [sokol_args.h:337](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L337)


<a id="method-capi_bbb9f8b48e5a2bb7"></a>
## `sargs_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_ARGS_API_DECL void sargs_shutdown ( void )
```

завершение работы sokol-args

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_args.h:338](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L338) · [sokol_args.h:339](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L339)


<a id="method-capi_b586ff9c91aedc3c"></a>
## `sargs_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `const char *` | Параметр исходного C-объявления. |

```c
SOKOL_ARGS_API_DECL const char * sargs_value ( const char * key )
```

получить значение по имени ключа, вернуть пустую string, если ключ не существует или существующий ключ не имеет значения

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_value(key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_args.h:344](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L344) · [sokol_args.h:345](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L345)


<a id="method-capi_bd98e08bf3880ac4"></a>
## `sargs_value_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `index` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_ARGS_API_DECL const char * sargs_value_at ( int index )
```

получить string значения argument по index или пустую string

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_value_at(index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_args.h:358](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L358) · [sokol_args.h:359](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L359)


<a id="method-capi_f89beab4a60f10ac"></a>
## `sargs_value_def`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `const char *` | Параметр исходного C-объявления. |
| `def` | `const char *` | Параметр исходного C-объявления. |

```c
SOKOL_ARGS_API_DECL const char * sargs_value_def ( const char * key , const char * def )
```

получить значение по имени ключа, вернуть значение по умолчанию, если ключ не существует или не имеет значения

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sargs_value_def(key := input_key; def := input_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_args.h:346](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L346) · [sokol_args.h:347](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L347)


<a id="method-capi_00feed6ad57d195a"></a>
## `scb_apply_bindings`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `bindings` | `const sg_bindings *` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_bindings ( scb_cmdbuf cb , const sg_bindings * bindings )
```

записать команду применения привязок

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_apply_bindings(cb := input_cb; bindings := input_bindings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:427](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L427) · [sokol_cmdbuf.h:428](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L428)


<a id="method-capi_ea490dac4c73e808"></a>
## `scb_apply_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_pipeline ( scb_cmdbuf cb , sg_pipeline pip )
```

записать команду применить конвейер

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_apply_pipeline(cb := input_cb; pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:425](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L425) · [sokol_cmdbuf.h:426](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L426)


<a id="method-capi_e42221d3c491d903"></a>
## `scb_apply_scissor_rect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_scissor_rect ( scb_cmdbuf cb , int x , int y , int width , int height , bool origin_top_left )
```

записать команду apply-scissor-rect (integer вариант)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_apply_scissor_rect(cb := input_cb; x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:421](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L421) · [sokol_cmdbuf.h:422](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L422)


<a id="method-capi_9bf32404a33fb0b5"></a>
## `scb_apply_scissor_rectf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `width` | `float` | Параметр исходного C-объявления. |
| `height` | `float` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_scissor_rectf ( scb_cmdbuf cb , float x , float y , float width , float height , bool origin_top_left )
```

записать команду apply-scissor-rect (вариант float)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_apply_scissor_rectf(cb := input_cb; x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:423](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L423) · [sokol_cmdbuf.h:424](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L424)


<a id="method-capi_0b23ca2b2e7d7f79"></a>
## `scb_apply_uniforms`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `ub_slot` | `int` | Параметр исходного C-объявления. |
| `data` | `const sg_range *` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_uniforms ( scb_cmdbuf cb , int ub_slot , const sg_range * data )
```

записать команду применения униформы

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_apply_uniforms(cb := input_cb; ub_slot := input_ub_slot; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:429](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L429) · [sokol_cmdbuf.h:430](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L430)


<a id="method-capi_5d0e3812176532b4"></a>
## `scb_apply_viewport`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_viewport ( scb_cmdbuf cb , int x , int y , int width , int height , bool origin_top_left )
```

записать команду apply-viewport (integer вариант)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_apply_viewport(cb := input_cb; x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:417](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L417) · [sokol_cmdbuf.h:418](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L418)


<a id="method-capi_8f6b065fa88c7568"></a>
## `scb_apply_viewportf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `width` | `float` | Параметр исходного C-объявления. |
| `height` | `float` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_apply_viewportf ( scb_cmdbuf cb , float x , float y , float width , float height , bool origin_top_left )
```

записать команду apply-viewport (вариант float)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_apply_viewportf(cb := input_cb; x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:419](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L419) · [sokol_cmdbuf.h:420](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L420)


<a id="method-capi_62571f3d562178bd"></a>
## `scb_destroy_cmdbuf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_destroy_cmdbuf ( scb_cmdbuf cb )
```

уничтожить object cmdbuf

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_destroy_cmdbuf(cb := input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:410](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L410) · [sokol_cmdbuf.h:411](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L411)


<a id="method-capi_5829eee1bfbab247"></a>
## `scb_dispatch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `num_groups_x` | `int` | Параметр исходного C-объявления. |
| `num_groups_y` | `int` | Параметр исходного C-объявления. |
| `num_groups_z` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_dispatch ( scb_cmdbuf cb , int num_groups_x , int num_groups_y , int num_groups_z )
```

записать команду отправки

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_dispatch(cb := input_cb; num_groups_x := input_num_groups_x; num_groups_y := input_num_groups_y; num_groups_z := input_num_groups_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:437](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L437) · [sokol_cmdbuf.h:438](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L438)


<a id="method-capi_861e61afa6a4304e"></a>
## `scb_dispatch_indirect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |
| `offset` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_dispatch_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )
```

record косвенной команды отправки

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_dispatch_indirect(cb := input_cb; buf := input_buf; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:439](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L439) · [sokol_cmdbuf.h:440](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L440)


<a id="method-capi_f90d8b9bff619402"></a>
## `scb_draw`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `base_element` | `int` | Параметр исходного C-объявления. |
| `num_elements` | `int` | Параметр исходного C-объявления. |
| `num_instances` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_draw ( scb_cmdbuf cb , int base_element , int num_elements , int num_instances )
```

команда рисования record

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_draw(cb := input_cb; base_element := input_base_element; num_elements := input_num_elements; num_instances := input_num_instances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:431](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L431) · [sokol_cmdbuf.h:432](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L432)


<a id="method-capi_a199630b026537eb"></a>
## `scb_draw_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `base_element` | `int` | Параметр исходного C-объявления. |
| `num_elements` | `int` | Параметр исходного C-объявления. |
| `num_instances` | `int` | Параметр исходного C-объявления. |
| `base_vertex` | `int` | Параметр исходного C-объявления. |
| `base_instance` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_draw_ex ( scb_cmdbuf cb , int base_element , int num_elements , int num_instances , int base_vertex , int base_instance )
```

записать команду draw-ex

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_draw_ex(cb := input_cb; base_element := input_base_element; num_elements := input_num_elements; num_instances := input_num_instances; base_vertex := input_base_vertex; base_instance := input_base_instance)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:433](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L433) · [sokol_cmdbuf.h:434](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L434)


<a id="method-capi_f369882713cd681c"></a>
## `scb_draw_indirect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |
| `offset` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_draw_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )
```

record косвенной команды рисования

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_draw_indirect(cb := input_cb; buf := input_buf; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:435](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L435) · [sokol_cmdbuf.h:436](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L436)


<a id="method-capi_6dbac76ff62de967"></a>
## `scb_make_cmdbuf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const scb_cmdbuf_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL scb_cmdbuf scb_make_cmdbuf ( const scb_cmdbuf_desc * desc )
```

создать object cmdbuf

**Native result:** `scb_cmdbuf`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_make_cmdbuf(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:408](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L408) · [sokol_cmdbuf.h:409](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L409)


<a id="method-capi_838140879eaa6e1a"></a>
## `scb_query_cmdbuf_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL scb_cmdbuf_info scb_query_cmdbuf_info ( scb_cmdbuf cb )
```

запросить свойства текущего командного buffer

**Native result:** `scb_cmdbuf_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_query_cmdbuf_info(cb := input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:444](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L444) · [sokol_cmdbuf.h:445](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L445)


<a id="method-capi_7ecd18d74d578286"></a>
## `scb_query_cmdbuf_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL scb_resource_state scb_query_cmdbuf_state ( scb_cmdbuf cb )
```

состояние ресурса command buffer запроса (действительно, неудачно, недействительно)

**Native result:** `scb_resource_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_query_cmdbuf_state(cb := input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:442](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L442) · [sokol_cmdbuf.h:443](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L443)


<a id="method-capi_f70805c15cb5d53d"></a>
## `scb_reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_reset ( scb_cmdbuf cb )
```

сбросить записанный command buffer, отбросив его содержимое

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_reset(cb := input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:414](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L414) · [sokol_cmdbuf.h:415](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L415)


<a id="method-capi_f2d045ae349cc935"></a>
## `scb_setup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const scb_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_setup ( const scb_desc * desc )
```

настройка sokol-cmdbuf

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_setup(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:403](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L403) · [sokol_cmdbuf.h:404](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L404)


<a id="method-capi_2688487161835955"></a>
## `scb_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_CMDBUF_API_DECL void scb_shutdown ( void )
```

завершение работы sokol-cmdbuf

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_cmdbuf.h:405](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L405) · [sokol_cmdbuf.h:406](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L406)


<a id="method-capi_9473501d55c3ffb2"></a>
## `scb_submit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `scb_cmdbuf` | Параметр исходного C-объявления. |

```c
SOKOL_CMDBUF_API_DECL void scb_submit ( scb_cmdbuf cb )
```

отправить командный buffer в sokol-gfx и перемотать командный buffer (вызов внутри прохода sokol-gfx)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\scb_submit(cb := input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_cmdbuf.h:412](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L412) · [sokol_cmdbuf.h:413](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L413)


<a id="method-capi_1b243b73f44475aa"></a>
## `sdtx_canvas`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `w` | `float` | Параметр исходного C-объявления. |
| `h` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_canvas ( float w , float h )
```

установить новый размер виртуального холста в пикселях экрана

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_canvas(w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:727](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L727) · [sokol_debugtext.h:728](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L728)


<a id="method-capi_5ad1044ab21486a2"></a>
## `sdtx_color1i`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rgba` | `uint32_t` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color1i ( uint32_t rgba )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_color1i(rgba := input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:748](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L748)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6bec9442227d3dbe"></a>
## `sdtx_color3b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color3b ( uint8_t r , uint8_t g , uint8_t b )
```

установить текущий цвет текста

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_color3b(r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:743](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L743) · [sokol_debugtext.h:744](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L744)


<a id="method-capi_0a9c2a9e3046e7b7"></a>
## `sdtx_color3f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color3f ( float r , float g , float b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_color3f(r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:745](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L745)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f0110e15f8740ae"></a>
## `sdtx_color4b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |
| `a` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_color4b(r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:746](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L746)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f90e5c76e116490"></a>
## `sdtx_color4f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |
| `a` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_color4f ( float r , float g , float b , float a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_color4f(r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:747](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L747)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d159c9f4d3865db"></a>
## `sdtx_context_draw`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `sdtx_context` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_context_draw ( sdtx_context ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_context_draw(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:717](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L717)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_978a90d1e255b643"></a>
## `sdtx_context_draw_layer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `sdtx_context` | Параметр исходного C-объявления. |
| `layer_id` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_context_draw_layer ( sdtx_context ctx , int layer_id )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_context_draw_layer(ctx := input_ctx; layer_id := input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:719](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L719)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc4c2b0a6d97fb84"></a>
## `sdtx_crlf`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_crlf ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_crlf()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:741](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L741)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_589bfb39595d12d6"></a>
## `sdtx_default_context`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_default_context ( void )
```

**Native result:** `sdtx_context`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_default_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:713](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L713)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1b7aaddb5dce3ca"></a>
## `sdtx_destroy_context`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `sdtx_context` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_destroy_context ( sdtx_context ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_destroy_context(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:710](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L710)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c338f542c7e21e39"></a>
## `sdtx_draw`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_draw ( void )
```

function рисования (вызов внутри прохода рендеринга sokol-gfx)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_draw()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:715](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L715) · [sokol_debugtext.h:716](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L716)


<a id="method-capi_15b06f2fd6ab3c66"></a>
## `sdtx_draw_layer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer_id` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_draw_layer ( int layer_id )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_draw_layer(layer_id := input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:718](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L718)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef0e67f19d58f34e"></a>
## `sdtx_font`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font_index` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_font ( int font_index )
```

переключиться на другой шрифт

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_font(font_index := input_font_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:724](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L724) · [sokol_debugtext.h:725](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L725)


<a id="method-capi_9750597071322422"></a>
## `sdtx_font_c64`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_c64 ( void )
```

**Native result:** `sdtx_font_desc_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_font_c64()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:705](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L705)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ad2b724a0d363f6e"></a>
## `sdtx_font_cpc`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_cpc ( void )
```

**Native result:** `sdtx_font_desc_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_font_cpc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:704](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L704)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c124ff15efc715e"></a>
## `sdtx_font_kc853`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_kc853 ( void )
```

встроенные данные шрифта (используйте для заполнения sdtx_desc.font[])

**Native result:** `sdtx_font_desc_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_font_kc853()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:700](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L700) · [sokol_debugtext.h:701](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L701)


<a id="method-capi_a95e7f4998967af1"></a>
## `sdtx_font_kc854`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_kc854 ( void )
```

**Native result:** `sdtx_font_desc_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_font_kc854()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:702](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L702)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2310b78e995a933e"></a>
## `sdtx_font_oric`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_oric ( void )
```

**Native result:** `sdtx_font_desc_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_font_oric()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:706](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L706)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18148aed3c977434"></a>
## `sdtx_font_z1013`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_z1013 ( void )
```

**Native result:** `sdtx_font_desc_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_font_z1013()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:703](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L703)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f5daf4dc9ed8cedf"></a>
## `sdtx_get_cleared_fmt_buffer`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_range sdtx_get_cleared_fmt_buffer ( void )
```

Помощник по binding языка: получить внутренний buffer format printf

**Native result:** `sdtx_range`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:757](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L757) · [sokol_debugtext.h:758](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L758)


<a id="method-capi_eed6e1cce0f2ccae"></a>
## `sdtx_get_context`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_get_context ( void )
```

**Native result:** `sdtx_context`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_get_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:712](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L712)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_093d3a6c6fa8a54a"></a>
## `sdtx_home`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_home ( void )
```

function перемещения курсора (относительно начала координат в символьной сетке)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_home()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:733](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L733) · [sokol_debugtext.h:734](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L734)


<a id="method-capi_a201bc2aea883220"></a>
## `sdtx_layer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer_id` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_layer ( int layer_id )
```

переключить слой рендеринга

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_layer(layer_id := input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:721](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L721) · [sokol_debugtext.h:722](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L722)


<a id="method-capi_61786012798584d1"></a>
## `sdtx_make_context`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sdtx_context_desc_t *` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_make_context ( const sdtx_context_desc_t * desc )
```

контекстные function

**Native result:** `sdtx_context`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_make_context(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:708](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L708) · [sokol_debugtext.h:709](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L709)


<a id="method-capi_5772101e93494b4b"></a>
## `sdtx_move`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dx` | `float` | Параметр исходного C-объявления. |
| `dy` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_move ( float dx , float dy )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_move(dx := input_dx; dy := input_dy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:738](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L738)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_201be948beb789c9"></a>
## `sdtx_move_x`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dx` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_move_x ( float dx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_move_x(dx := input_dx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:739](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L739)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ab59d57a4895e3a"></a>
## `sdtx_move_y`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dy` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_move_y ( float dy )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_move_y(dy := input_dy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:740](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L740)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_203dc6b697e9ade7"></a>
## `sdtx_origin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_origin ( float x , float y )
```

установить новое начало координат в сетке символов

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_origin(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:730](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L730) · [sokol_debugtext.h:731](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L731)


<a id="method-capi_644b59e63d606722"></a>
## `sdtx_pos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_pos ( float x , float y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_pos(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:735](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L735)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1908f83534139a83"></a>
## `sdtx_pos_x`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_pos_x ( float x )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_pos_x(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:736](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L736)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7eb3a91df056ef72"></a>
## `sdtx_pos_y`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `y` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_pos_y ( float y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_pos_y(y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:737](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L737)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3f19a11d23165678"></a>
## `sdtx_printf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fmt` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
SOKOL_DEBUGTEXT_API_DECL int sdtx_printf ( const char * fmt , ... ) SOKOL_DEBUGTEXT_PRINTF_ATTR
```

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sokol_debugtext.h:754](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L754)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0636c408909c897a"></a>
## `sdtx_putc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `char` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_putc ( char c )
```

рендеринг текста

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_putc(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:750](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L750) · [sokol_debugtext.h:751](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L751)


<a id="method-capi_96a532c193633905"></a>
## `sdtx_putr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_putr ( const char * str , int len )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_putr(str := input_str; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:753](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L753)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0649b9dc2dca3ce5"></a>
## `sdtx_puts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_puts ( const char * str )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_puts(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:752](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L752)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf10a822c4e5deec"></a>
## `sdtx_set_context`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `sdtx_context` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_set_context ( sdtx_context ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_set_context(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:711](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L711)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a78e512e288d930"></a>
## `sdtx_setup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sdtx_desc_t *` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_setup ( const sdtx_desc_t * desc )
```

инициализация/выключение

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_setup(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:696](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L696) · [sokol_debugtext.h:697](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L697)


<a id="method-capi_7dd2b9d55b20b83a"></a>
## `sdtx_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_DEBUGTEXT_API_DECL void sdtx_shutdown ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_debugtext.h:698](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L698)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe3196d5d07f52ad"></a>
## `sdtx_vprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fmt` | `const char *` | Параметр исходного C-объявления. |
| `args` | `va_list` | Параметр исходного C-объявления. |

```c
SOKOL_DEBUGTEXT_API_DECL int sdtx_vprintf ( const char * fmt , va_list args )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sdtx_vprintf(fmt := input_fmt; args := input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_debugtext.h:755](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L755)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14f001ecf379b527"></a>
## `sfb_destroy_framebuffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Параметр исходного C-объявления. |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_destroy_framebuffer ( sfb_framebuffer fb )
```

уничтожить object фреймбуфера

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfb_destroy_framebuffer(fb := input_fb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_framebuffer.h:538](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L538) · [sokol_framebuffer.h:539](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L539)


<a id="method-capi_4bb429fb25b09e58"></a>
## `sfb_make_framebuffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sfb_framebuffer_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer sfb_make_framebuffer ( const sfb_framebuffer_desc * desc )
```

создать object фреймбуфера

**Native result:** `sfb_framebuffer`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfb_make_framebuffer(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_framebuffer.h:536](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L536) · [sokol_framebuffer.h:537](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L537)


<a id="method-capi_46973499858fb29b"></a>
## `sfb_query_framebuffer_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Параметр исходного C-объявления. |

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_desc sfb_query_framebuffer_desc ( sfb_framebuffer fb )
```

запросить описание framebuffer с исправленными значениями по умолчанию

**Native result:** `sfb_framebuffer_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfb_query_framebuffer_desc(fb := input_fb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_framebuffer.h:553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L553) · [sokol_framebuffer.h:554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L554)


<a id="method-capi_a342b8e63fa0d465"></a>
## `sfb_query_framebuffer_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Параметр исходного C-объявления. |

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_info sfb_query_framebuffer_info ( sfb_framebuffer fb )
```

запросить текущие свойства фреймбуфера

**Native result:** `sfb_framebuffer_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfb_query_framebuffer_info(fb := input_fb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_framebuffer.h:551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L551) · [sokol_framebuffer.h:552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L552)


<a id="method-capi_037e1ee040cc35cc"></a>
## `sfb_query_framebuffer_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Параметр исходного C-объявления. |

```c
SOKOL_FRAMEBUFFER_API_DECL sfb_resource_state sfb_query_framebuffer_state ( sfb_framebuffer fb )
```

запрос состояния ресурса framebuffer (действителен или недействителен)

**Native result:** `sfb_resource_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfb_query_framebuffer_state(fb := input_fb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_framebuffer.h:549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L549) · [sokol_framebuffer.h:550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L550)


<a id="method-capi_28e1fb3c968a5a5c"></a>
## `sfb_render`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Параметр исходного C-объявления. |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_render ( sfb_framebuffer fb )
```

рисовать содержимое фреймбуфера с помощью shader по умолчанию (должен вызываться внутри прохода рендеринга sokol-gfx)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfb_render(fb := input_fb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_framebuffer.h:544](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L544) · [sokol_framebuffer.h:545](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L545)


<a id="method-capi_bfc15723a39ef88a"></a>
## `sfb_render_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Параметр исходного C-объявления. |
| `desc` | `const sfb_render_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_render_ex ( sfb_framebuffer fb , const sfb_render_desc * desc )
```

отрисовать содержимое фреймбуфера с помощью внедренного shader (должен вызываться внутри прохода рендеринга sokol-gfx)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfb_render_ex(fb := input_fb; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_framebuffer.h:546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L546) · [sokol_framebuffer.h:547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L547)


<a id="method-capi_52e8da7ad0fd667e"></a>
## `sfb_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Параметр исходного C-объявления. |
| `desc` | `const sfb_resize_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_FRAMEBUFFER_API_DECL bool sfb_resize ( sfb_framebuffer fb , const sfb_resize_desc * desc )
```

изменить размер внутренних изображений (без операций, если изменение размера не требуется), вернуть true, когда изображения необходимо создать заново

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfb_resize(fb := input_fb; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_framebuffer.h:540](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L540) · [sokol_framebuffer.h:541](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L541)


<a id="method-capi_11c4cd32053f073a"></a>
## `sfb_setup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sfb_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_setup ( const sfb_desc * desc )
```

настройка сокол-фреймбуфера

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfb_setup(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_framebuffer.h:531](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L531) · [sokol_framebuffer.h:532](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L532)


<a id="method-capi_277e5712b3f60aaa"></a>
## `sfb_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_shutdown ( void )
```

выключение sokol-framebuffer

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfb_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_framebuffer.h:533](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L533) · [sokol_framebuffer.h:534](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L534)


<a id="method-capi_54a5499b232860c8"></a>
## `sfb_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fb` | `sfb_framebuffer` | Параметр исходного C-объявления. |
| `desc` | `const sfb_update_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_FRAMEBUFFER_API_DECL void sfb_update ( sfb_framebuffer fb , const sfb_update_desc * desc )
```

обновить содержимое framebuffer и/или цветовой палитры (должен вызываться вне любого прохода sokol-gfx)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfb_update(fb := input_fb; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_framebuffer.h:542](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L542) · [sokol_framebuffer.h:543](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L543)


<a id="method-capi_29e32547e7c87923"></a>
## `sfetch_bind_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Параметр исходного C-объявления. |
| `buffer` | `sfetch_range_t` | Параметр исходного C-объявления. |

```c
SOKOL_FETCH_API_DECL void sfetch_bind_buffer ( sfetch_handle_t h , sfetch_range_t buffer )
```

привязать buffer данных к запросу (запрос в настоящее время не должен иметь привязки к buffer, должен вызываться из callback ответа

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_bind_buffer(h := input_h; buffer := input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_fetch.h:1105](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1105) · [sokol_fetch.h:1106](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1106)


<a id="method-capi_1d1d0999cd245bf5"></a>
## `sfetch_cancel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Параметр исходного C-объявления. |

```c
SOKOL_FETCH_API_DECL void sfetch_cancel ( sfetch_handle_t h )
```

отменить запрос, который находится в стадии выполнения (вызовет callback ответа с помощью .cancelled + .finished)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_cancel(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_fetch.h:1109](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1109) · [sokol_fetch.h:1110](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1110)


<a id="method-capi_d57e6fa33b499ea4"></a>
## `sfetch_continue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Параметр исходного C-объявления. |

```c
SOKOL_FETCH_API_DECL void sfetch_continue ( sfetch_handle_t h )
```

продолжить приостановленный запрос

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_continue(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_fetch.h:1113](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1113) · [sokol_fetch.h:1114](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1114)


<a id="method-capi_e030d28b9a93e786"></a>
## `sfetch_desc`

### Аргументы

Без аргументов.

```c
SOKOL_FETCH_API_DECL sfetch_desc_t sfetch_desc ( void )
```

получить структуру desc, переданную в sfetch_setup()

**Native result:** `sfetch_desc_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_desc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_fetch.h:1091](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1091) · [sokol_fetch.h:1092](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1092)


<a id="method-capi_c816a048b9fc50a1"></a>
## `sfetch_dowork`

### Аргументы

Без аргументов.

```c
SOKOL_FETCH_API_DECL void sfetch_dowork ( void )
```

выполняет покадровую работу, перемещает запросы в thread IO и из них, а также вызывает callback ответов

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_dowork()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_fetch.h:1102](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1102) · [sokol_fetch.h:1103](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1103)


<a id="method-capi_a423a31cacd78c04"></a>
## `sfetch_handle_valid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Параметр исходного C-объявления. |

```c
SOKOL_FETCH_API_DECL bool sfetch_handle_valid ( sfetch_handle_t h )
```

вернуть true, если handle действителен *и* запрос активен

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_handle_valid(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_fetch.h:1100](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1100) · [sokol_fetch.h:1101](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1101)


<a id="method-capi_cd4725b56a252026"></a>
## `sfetch_max_path`

### Аргументы

Без аргументов.

```c
SOKOL_FETCH_API_DECL int sfetch_max_path ( void )
```

вернуть значение значения конфигурации реализации SFETCH_MAX_PATH

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_max_path()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_fetch.h:1095](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1095) · [sokol_fetch.h:1096](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1096)


<a id="method-capi_335889a590959b85"></a>
## `sfetch_max_userdata_bytes`

### Аргументы

Без аргументов.

```c
SOKOL_FETCH_API_DECL int sfetch_max_userdata_bytes ( void )
```

вернуть максимальный размер пользовательских данных в byte (SFETCH_MAX_USERDATA_UINT64 * sizeof(uint64_t))

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_max_userdata_bytes()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_fetch.h:1093](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1093) · [sokol_fetch.h:1094](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1094)


<a id="method-capi_33535e37564a56ae"></a>
## `sfetch_pause`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Параметр исходного C-объявления. |

```c
SOKOL_FETCH_API_DECL void sfetch_pause ( sfetch_handle_t h )
```

приостановить запрос (будет вызывать callback ответа каждый frame с .paused)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_pause(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_fetch.h:1111](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1111) · [sokol_fetch.h:1112](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1112)


<a id="method-capi_284b03b8528bb0ac"></a>
## `sfetch_send`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `request` | `const sfetch_request_t *` | Параметр исходного C-объявления. |

```c
SOKOL_FETCH_API_DECL sfetch_handle_t sfetch_send ( const sfetch_request_t * request )
```

отправить запрос на выборку, получить handle для обратного запроса

**Native result:** `sfetch_handle_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_send(request := input_request)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_fetch.h:1098](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1098) · [sokol_fetch.h:1099](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1099)


<a id="method-capi_4d0aa44ade260cb3"></a>
## `sfetch_setup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sfetch_desc_t *` | Параметр исходного C-объявления. |

```c
SOKOL_FETCH_API_DECL void sfetch_setup ( const sfetch_desc_t * desc )
```

настройка sokol-fetch (может вызываться в нескольких thread)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_setup(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_fetch.h:1085](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1085) · [sokol_fetch.h:1086](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1086)


<a id="method-capi_6ac27dcbe143a197"></a>
## `sfetch_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_FETCH_API_DECL void sfetch_shutdown ( void )
```

отказаться от context sokol-fetch

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_fetch.h:1087](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1087) · [sokol_fetch.h:1088](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1088)


<a id="method-capi_a7de266250cd401c"></a>
## `sfetch_unbind_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `sfetch_handle_t` | Параметр исходного C-объявления. |

```c
SOKOL_FETCH_API_DECL void * sfetch_unbind_buffer ( sfetch_handle_t h )
```

очищает «binding buffer» запроса, возвращает pointer предыдущего buffer (может быть 0), должен вызываться из callback ответа

**Native result:** `void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_unbind_buffer(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_fetch.h:1107](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1107) · [sokol_fetch.h:1108](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1108)


<a id="method-capi_4d8a6f54865540f1"></a>
## `sfetch_valid`

### Аргументы

Без аргументов.

```c
SOKOL_FETCH_API_DECL bool sfetch_valid ( void )
```

вернуть true, если sokol-fetch настроен

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sfetch_valid()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_fetch.h:1089](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1089) · [sokol_fetch.h:1090](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1090)


<a id="method-capi_b1cea3acbd560b9f"></a>
## `sg_add_commit_listener`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `listener` | `sg_commit_listener` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL bool sg_add_commit_listener ( sg_commit_listener listener )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_add_commit_listener(listener := input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6293](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6293)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09738acafa7e4d1a"></a>
## `sg_alloc_buffer`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_buffer sg_alloc_buffer ( void )
```

отдельное распределение и инициализация ресурсов (для асинхронной настройки)

**Native result:** `sg_buffer`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_alloc_buffer()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6390](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6390) · [sokol_gfx.h:6391](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6391)


<a id="method-capi_8c88be59670521a9"></a>
## `sg_alloc_image`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_image sg_alloc_image ( void )
```

**Native result:** `sg_image`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_alloc_image()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6392](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6392)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f290f1c1e6f4239"></a>
## `sg_alloc_pipeline`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_pipeline sg_alloc_pipeline ( void )
```

**Native result:** `sg_pipeline`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_alloc_pipeline()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6395](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6395)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a597791f21655cb"></a>
## `sg_alloc_sampler`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_sampler sg_alloc_sampler ( void )
```

**Native result:** `sg_sampler`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_alloc_sampler()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6393](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6393)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7782fbd68a4798e7"></a>
## `sg_alloc_shader`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_shader sg_alloc_shader ( void )
```

**Native result:** `sg_shader`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_alloc_shader()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6394](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6394)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20c05f0bb70312b2"></a>
## `sg_alloc_view`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_view sg_alloc_view ( void )
```

**Native result:** `sg_view`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_alloc_view()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6396](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6396)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ef6423c728e1edd"></a>
## `sg_apply_bindings`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bindings` | `const sg_bindings *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_apply_bindings ( const sg_bindings * bindings )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_apply_bindings(bindings := input_bindings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6317](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6317)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_087c95bdd70e1fc1"></a>
## `sg_apply_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_apply_pipeline ( sg_pipeline pip )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_apply_pipeline(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6316](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6316)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86db32f9d39f32da"></a>
## `sg_apply_scissor_rect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_apply_scissor_rect ( int x , int y , int width , int height , bool origin_top_left )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_apply_scissor_rect(x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6314](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6314)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2b04e4f0e06e0de"></a>
## `sg_apply_scissor_rectf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `width` | `float` | Параметр исходного C-объявления. |
| `height` | `float` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_apply_scissor_rectf ( float x , float y , float width , float height , bool origin_top_left )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_apply_scissor_rectf(x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6315](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6315)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f513f20dc749dec"></a>
## `sg_apply_uniforms`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ub_slot` | `int` | Параметр исходного C-объявления. |
| `data` | `const sg_range *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_apply_uniforms ( int ub_slot , const sg_range * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_apply_uniforms(ub_slot := input_ub_slot; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6318](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6318)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fbde6b549d6a895c"></a>
## `sg_apply_viewport`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_apply_viewport ( int x , int y , int width , int height , bool origin_top_left )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_apply_viewport(x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6312](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6312)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8ac36f1eb9b01b3"></a>
## `sg_apply_viewportf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `width` | `float` | Параметр исходного C-объявления. |
| `height` | `float` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_apply_viewportf ( float x , float y , float width , float height , bool origin_top_left )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_apply_viewportf(x := input_x; y := input_y; width := input_width; height := input_height; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6313](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6313)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_083a7f9f856384e9"></a>
## `sg_begin_pass`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pass` | `const sg_pass *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_begin_pass ( const sg_pass * pass )
```

function рендеринга и вычисления

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_begin_pass(pass := input_pass)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6310](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6310) · [sokol_gfx.h:6311](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6311)


<a id="method-capi_f135ca15f0fa0ae5"></a>
## `sg_color_lerp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `color_a` | `const sg_color *` | Параметр исходного C-объявления. |
| `color_b` | `const sg_color *` | Параметр исходного C-объявления. |
| `amount` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_COLOR_API_DECL sg_color sg_color_lerp ( const sg_color * color_a , const sg_color * color_b , float amount )
```

**Native result:** `sg_color`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_color_lerp(color_a := input_color_a; color_b := input_color_b; amount := input_amount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_color.h:157](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47d704b9cc76d005"></a>
## `sg_color_lerp_precise`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `color_a` | `const sg_color *` | Параметр исходного C-объявления. |
| `color_b` | `const sg_color *` | Параметр исходного C-объявления. |
| `amount` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_COLOR_API_DECL sg_color sg_color_lerp_precise ( const sg_color * color_a , const sg_color * color_b , float amount )
```

**Native result:** `sg_color`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_color_lerp_precise(color_a := input_color_a; color_b := input_color_b; amount := input_amount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_color.h:158](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L158)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_487ac5882f456983"></a>
## `sg_color_multiply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `color` | `const sg_color *` | Параметр исходного C-объявления. |
| `scale` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_COLOR_API_DECL sg_color sg_color_multiply ( const sg_color * color , float scale )
```

**Native result:** `sg_color`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_color_multiply(color := input_color; scale := input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_color.h:159](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1680854d18b5ae7"></a>
## `sg_commit`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_commit ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_commit()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6325](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6325)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8914ac9086374e8"></a>
## `sg_copy_buffer_to_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_copy_buffer_to_buffer_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_copy_buffer_to_buffer ( const sg_copy_buffer_to_buffer_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_copy_buffer_to_buffer(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6334](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6334)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c78ffec26a83a3f8"></a>
## `sg_copy_buffer_to_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_copy_buffer_to_image_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_copy_buffer_to_image ( const sg_copy_buffer_to_image_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_copy_buffer_to_image(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6335](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6335)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ae0a1c3111dc8ee"></a>
## `sg_copy_image_to_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_copy_image_to_image_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_copy_image_to_image ( const sg_copy_image_to_image_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_copy_image_to_image(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6336](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6336)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6327a15c0ca548e6"></a>
## `sg_d3d11_device`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL const void * sg_d3d11_device ( void )
```

D3D11: вернуть ID3D11Device

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_d3d11_device()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6546) · [sokol_gfx.h:6547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6547)


<a id="method-capi_ff2fbfe62da9a483"></a>
## `sg_d3d11_device_context`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL const void * sg_d3d11_device_context ( void )
```

D3D11: вернуть ID3D11DeviceContext

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_d3d11_device_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6548](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6548) · [sokol_gfx.h:6549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6549)


<a id="method-capi_50a0653fa3bea8e9"></a>
## `sg_d3d11_query_buffer_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_d3d11_buffer_info sg_d3d11_query_buffer_info ( sg_buffer buf )
```

D3D11: получить object ресурсов внутреннего buffer.

**Native result:** `sg_d3d11_buffer_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_d3d11_query_buffer_info(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6550) · [sokol_gfx.h:6551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6551)


<a id="method-capi_ca06fc0762145145"></a>
## `sg_d3d11_query_image_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_d3d11_image_info sg_d3d11_query_image_info ( sg_image img )
```

D3D11: получить внутренние object ресурсов изображения.

**Native result:** `sg_d3d11_image_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_d3d11_query_image_info(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6552) · [sokol_gfx.h:6553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6553)


<a id="method-capi_fc6dbc9febb90a87"></a>
## `sg_d3d11_query_pipeline_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_d3d11_pipeline_info sg_d3d11_query_pipeline_info ( sg_pipeline pip )
```

D3D11: получить object ресурсов внутреннего конвейера.

**Native result:** `sg_d3d11_pipeline_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_d3d11_query_pipeline_info(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6558](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6558) · [sokol_gfx.h:6559](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6559)


<a id="method-capi_afee6860332f9683"></a>
## `sg_d3d11_query_sampler_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_d3d11_sampler_info sg_d3d11_query_sampler_info ( sg_sampler smp )
```

D3D11: получить внутренние object ресурсов сэмплера.

**Native result:** `sg_d3d11_sampler_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_d3d11_query_sampler_info(smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6554) · [sokol_gfx.h:6555](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6555)


<a id="method-capi_fc09662a54efe2c2"></a>
## `sg_d3d11_query_shader_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_d3d11_shader_info sg_d3d11_query_shader_info ( sg_shader shd )
```

D3D11: получить внутренние object ресурсов shader.

**Native result:** `sg_d3d11_shader_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_d3d11_query_shader_info(shd := input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6556](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6556) · [sokol_gfx.h:6557](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6557)


<a id="method-capi_917a2c5203f338a0"></a>
## `sg_d3d11_query_view_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_d3d11_view_info sg_d3d11_query_view_info ( sg_view view )
```

D3D11: получить object ресурсов внутреннего представления.

**Native result:** `sg_d3d11_view_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_d3d11_query_view_info(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6560](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6560) · [sokol_gfx.h:6561](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6561)


<a id="method-capi_6b449d0d4ab9a9de"></a>
## `sg_dealloc_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_dealloc_buffer ( sg_buffer buf )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_dealloc_buffer(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6397](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6397)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e64146c6302a9b9b"></a>
## `sg_dealloc_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_dealloc_image ( sg_image img )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_dealloc_image(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6398](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6398)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1a2599832a1157c"></a>
## `sg_dealloc_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_dealloc_pipeline ( sg_pipeline pip )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_dealloc_pipeline(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6401](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6401)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c36098b6bbc2f48"></a>
## `sg_dealloc_sampler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_dealloc_sampler ( sg_sampler smp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_dealloc_sampler(smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6399](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6399)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb5d62c61610ace1"></a>
## `sg_dealloc_shader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_dealloc_shader ( sg_shader shd )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_dealloc_shader(shd := input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6400](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6400)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_549f65daf73ae24c"></a>
## `sg_dealloc_view`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_dealloc_view ( sg_view view )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_dealloc_view(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6402](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6402)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bd7737b5156b35f"></a>
## `sg_destroy_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_destroy_buffer ( sg_buffer buf )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_destroy_buffer(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6303](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6303)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_798d598ceb158854"></a>
## `sg_destroy_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_destroy_image ( sg_image img )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_destroy_image(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6304](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6304)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_626ef9fba6e99613"></a>
## `sg_destroy_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_destroy_pipeline ( sg_pipeline pip )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_destroy_pipeline(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6307](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6307)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e462f309b0f61cec"></a>
## `sg_destroy_sampler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_destroy_sampler ( sg_sampler smp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_destroy_sampler(smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6305](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6305)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8dde7e5d47f86f55"></a>
## `sg_destroy_shader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_destroy_shader ( sg_shader shd )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_destroy_shader(shd := input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6306](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6306)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fef051df395644fd"></a>
## `sg_destroy_view`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_destroy_view ( sg_view view )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_destroy_view(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6308](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6308)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ae8db1f0b6a6dd8"></a>
## `sg_disable_stats`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_disable_stats ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_disable_stats()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6424](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6424)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56f13cf1957ec1e6"></a>
## `sg_dispatch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `num_groups_x` | `int` | Параметр исходного C-объявления. |
| `num_groups_y` | `int` | Параметр исходного C-объявления. |
| `num_groups_z` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_dispatch ( int num_groups_x , int num_groups_y , int num_groups_z )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_dispatch(num_groups_x := input_num_groups_x; num_groups_y := input_num_groups_y; num_groups_z := input_num_groups_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6322](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6322)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a79e48141c6eb60e"></a>
## `sg_dispatch_indirect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |
| `offset` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_dispatch_indirect ( sg_buffer buf , int offset )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_dispatch_indirect(buf := input_buf; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6323](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6323)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_04b22cb3e6c17b60"></a>
## `sg_draw`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `base_element` | `int` | Параметр исходного C-объявления. |
| `num_elements` | `int` | Параметр исходного C-объявления. |
| `num_instances` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_draw ( int base_element , int num_elements , int num_instances )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_draw(base_element := input_base_element; num_elements := input_num_elements; num_instances := input_num_instances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6319](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6319)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51f83e33ee2361ae"></a>
## `sg_draw_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `base_element` | `int` | Параметр исходного C-объявления. |
| `num_elements` | `int` | Параметр исходного C-объявления. |
| `num_instances` | `int` | Параметр исходного C-объявления. |
| `base_vertex` | `int` | Параметр исходного C-объявления. |
| `base_instance` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_draw_ex ( int base_element , int num_elements , int num_instances , int base_vertex , int base_instance )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_draw_ex(base_element := input_base_element; num_elements := input_num_elements; num_instances := input_num_instances; base_vertex := input_base_vertex; base_instance := input_base_instance)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6320](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6320)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9224b9376933d079"></a>
## `sg_draw_indirect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |
| `offset` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_draw_indirect ( sg_buffer buf , int offset )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_draw_indirect(buf := input_buf; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6321](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6321)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f85543de587714e"></a>
## `sg_enable_stats`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_enable_stats ( void )
```

фрейм и общая статистика

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_enable_stats()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6422](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6422) · [sokol_gfx.h:6423](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6423)


<a id="method-capi_5820b1e798b883c5"></a>
## `sg_end_pass`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_end_pass ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_end_pass()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6324](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6324)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d956ef303da6b892"></a>
## `sg_fail_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_fail_buffer ( sg_buffer buf )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_fail_buffer(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6415](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6415)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b26ca9499806324"></a>
## `sg_fail_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_fail_image ( sg_image img )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_fail_image(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6416](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6416)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d100f4f909997ac"></a>
## `sg_fail_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_fail_pipeline ( sg_pipeline pip )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_fail_pipeline(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6419](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6419)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8deac8957defbb8"></a>
## `sg_fail_sampler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_fail_sampler ( sg_sampler smp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_fail_sampler(smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6417](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6417)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28c9d4493e8c0fb7"></a>
## `sg_fail_shader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_fail_shader ( sg_shader shd )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_fail_shader(shd := input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6418](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6418)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c95080c32278c875"></a>
## `sg_fail_view`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_fail_view ( sg_view view )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_fail_view(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6420](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6420)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40c4068eba976987"></a>
## `sg_gl_query_buffer_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_gl_buffer_info sg_gl_query_buffer_info ( sg_buffer buf )
```

GL: получить object ресурсов внутреннего buffer.

**Native result:** `sg_gl_buffer_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_gl_query_buffer_info(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6605](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6605) · [sokol_gfx.h:6606](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6606)


<a id="method-capi_7638835bd159df24"></a>
## `sg_gl_query_image_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_gl_image_info sg_gl_query_image_info ( sg_image img )
```

GL: получить внутренние object ресурсов изображения.

**Native result:** `sg_gl_image_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_gl_query_image_info(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6607](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6607) · [sokol_gfx.h:6608](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6608)


<a id="method-capi_7f8b0113b465c04b"></a>
## `sg_gl_query_sampler_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_gl_sampler_info sg_gl_query_sampler_info ( sg_sampler smp )
```

GL: получить внутренние object ресурсов сэмплера.

**Native result:** `sg_gl_sampler_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_gl_query_sampler_info(smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6609](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6609) · [sokol_gfx.h:6610](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6610)


<a id="method-capi_3788fdb4396a0267"></a>
## `sg_gl_query_shader_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_gl_shader_info sg_gl_query_shader_info ( sg_shader shd )
```

GL: получить внутренние object ресурсов shader.

**Native result:** `sg_gl_shader_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_gl_query_shader_info(shd := input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6611](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6611) · [sokol_gfx.h:6612](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6612)


<a id="method-capi_e8b895ded74f4817"></a>
## `sg_gl_query_view_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_gl_view_info sg_gl_query_view_info ( sg_view view )
```

GL: получить object ресурсов внутреннего представления.

**Native result:** `sg_gl_view_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_gl_query_view_info(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6613](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6613) · [sokol_gfx.h:6614](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6614)


<a id="method-capi_7d6d9d0b4b33f8b5"></a>
## `sg_init_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |
| `desc` | `const sg_buffer_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_init_buffer ( sg_buffer buf , const sg_buffer_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_init_buffer(buf := input_buf; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6403](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6403)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf8bf5c38ced686b"></a>
## `sg_init_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |
| `desc` | `const sg_image_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_init_image ( sg_image img , const sg_image_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_init_image(img := input_img; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6404](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6404)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0710656402da259"></a>
## `sg_init_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |
| `desc` | `const sg_pipeline_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_init_pipeline ( sg_pipeline pip , const sg_pipeline_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_init_pipeline(pip := input_pip; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6407](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6407)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acf346912ad5c88d"></a>
## `sg_init_sampler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smg` | `sg_sampler` | Параметр исходного C-объявления. |
| `desc` | `const sg_sampler_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_init_sampler ( sg_sampler smg , const sg_sampler_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_init_sampler(smg := input_smg; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6405](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6405)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37749d756578ae63"></a>
## `sg_init_shader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |
| `desc` | `const sg_shader_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_init_shader ( sg_shader shd , const sg_shader_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_init_shader(shd := input_shd; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6406](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6406)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_500ff17eb1bddbbf"></a>
## `sg_init_view`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |
| `desc` | `const sg_view_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_init_view ( sg_view view , const sg_view_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_init_view(view := input_view; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6408](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6408)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc707a7d40365aa3"></a>
## `sg_install_trace_hooks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `trace_hooks` | `const sg_trace_hooks *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_trace_hooks sg_install_trace_hooks ( const sg_trace_hooks * trace_hooks )
```

**Native result:** `sg_trace_hooks`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_install_trace_hooks(trace_hooks := input_trace_hooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6290](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6290)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ba9f62d7d2ec7ef"></a>
## `sg_isvalid`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL bool sg_isvalid ( void )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_isvalid()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6288](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6288)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c6947c205901ea5"></a>
## `sg_make_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_buffer_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_buffer sg_make_buffer ( const sg_buffer_desc * desc )
```

создание и уничтожение ресурсов

**Native result:** `sg_buffer`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_make_buffer(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6296](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6296) · [sokol_gfx.h:6297](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6297)


<a id="method-capi_63b3246c7935454a"></a>
## `sg_make_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |
| `a` | `uint8_t` | Параметр исходного C-объявления. |

```c
inline sg_color sg_make_color ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `sg_color`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_make_color(r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_color.h:1043](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L1043)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_847faeaf4c70010c"></a>
## `sg_make_color_1i`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rgba` | `uint32_t` | Параметр исходного C-объявления. |

```c
SOKOL_COLOR_API_DECL sg_color sg_make_color_1i ( uint32_t rgba )
```

**Native result:** `sg_color`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_make_color_1i(rgba := input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_color.h:156](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17b988bbf92b4c34"></a>
## `sg_make_color_4b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |
| `a` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_COLOR_API_DECL sg_color sg_make_color_4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `sg_color`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_make_color_4b(r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_color.h:155](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_color.h#L155)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cce7d56c35ad349b"></a>
## `sg_make_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_image_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_image sg_make_image ( const sg_image_desc * desc )
```

**Native result:** `sg_image`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_make_image(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6298](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6298)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b63352b3c89bbde6"></a>
## `sg_make_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_pipeline_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_pipeline sg_make_pipeline ( const sg_pipeline_desc * desc )
```

**Native result:** `sg_pipeline`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_make_pipeline(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6301](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6301)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cbc97fa46b0773bf"></a>
## `sg_make_sampler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_sampler_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_sampler sg_make_sampler ( const sg_sampler_desc * desc )
```

**Native result:** `sg_sampler`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_make_sampler(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6299](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6299)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85ba67e1db2b469a"></a>
## `sg_make_shader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_shader_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_shader sg_make_shader ( const sg_shader_desc * desc )
```

**Native result:** `sg_shader`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_make_shader(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6300](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6300)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9ca93e6bdaa04fd"></a>
## `sg_make_view`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_view_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_view sg_make_view ( const sg_view_desc * desc )
```

**Native result:** `sg_view`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_make_view(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6302](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d13017f1192edad6"></a>
## `sg_mtl_command_queue`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_command_queue ( void )
```

Металл: вернуть __bridge, преобразованный MTLCommandQueue

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_mtl_command_queue()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6569](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6569) · [sokol_gfx.h:6570](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6570)


<a id="method-capi_53d1e166447e156b"></a>
## `sg_mtl_compute_command_encoder`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_compute_command_encoder ( void )
```

Metal: возвращает MTLComputeCommandEncoder, преобразованный в __bridge, при выполнении внутри прохода вычислений (в противном случае — ноль).

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_mtl_compute_command_encoder()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6567](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6567) · [sokol_gfx.h:6568](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6568)


<a id="method-capi_e6ce67faa7eef5dc"></a>
## `sg_mtl_device`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_device ( void )
```

Металл: возврат __bridge, отлитый MTLDevice

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_mtl_device()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6563](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6563) · [sokol_gfx.h:6564](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6564)


<a id="method-capi_922b23adc829ee28"></a>
## `sg_mtl_query_buffer_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_mtl_buffer_info sg_mtl_query_buffer_info ( sg_buffer buf )
```

Metal: получить внутренние object ресурсов buffer, созданные с помощью __bridge.

**Native result:** `sg_mtl_buffer_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_mtl_query_buffer_info(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6571](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6571) · [sokol_gfx.h:6572](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6572)


<a id="method-capi_62c87473198c2377"></a>
## `sg_mtl_query_image_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_mtl_image_info sg_mtl_query_image_info ( sg_image img )
```

Металл: получить внутренние object ресурсов изображения, преобразованные в __bridge.

**Native result:** `sg_mtl_image_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_mtl_query_image_info(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6573](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6573) · [sokol_gfx.h:6574](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6574)


<a id="method-capi_e28a815c982cbce9"></a>
## `sg_mtl_query_pipeline_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_mtl_pipeline_info sg_mtl_query_pipeline_info ( sg_pipeline pip )
```

Металл: получите внутренние object ресурсов трубопровода, отлитые из __bridge.

**Native result:** `sg_mtl_pipeline_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_mtl_query_pipeline_info(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6579](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6579) · [sokol_gfx.h:6580](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6580)


<a id="method-capi_162617a4eb23ea01"></a>
## `sg_mtl_query_sampler_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_mtl_sampler_info sg_mtl_query_sampler_info ( sg_sampler smp )
```

Металл: получите внутренние object ресурсов сэмплера, созданные с помощью __bridge.

**Native result:** `sg_mtl_sampler_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_mtl_query_sampler_info(smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6575](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6575) · [sokol_gfx.h:6576](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6576)


<a id="method-capi_e6cf78e8b5912925"></a>
## `sg_mtl_query_shader_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_mtl_shader_info sg_mtl_query_shader_info ( sg_shader shd )
```

Металл: получите внутренние object ресурсов shader, созданные с помощью __bridge.

**Native result:** `sg_mtl_shader_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_mtl_query_shader_info(shd := input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6577](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6577) · [sokol_gfx.h:6578](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6578)


<a id="method-capi_25f96e04dc0d3def"></a>
## `sg_mtl_render_command_encoder`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL const void * sg_mtl_render_command_encoder ( void )
```

Metal: возвращает преобразованный __bridge MTLRenderCommandEncoder при внутреннем проходе рендеринга (в противном случае — ноль)

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_mtl_render_command_encoder()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6565](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6565) · [sokol_gfx.h:6566](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6566)


<a id="method-capi_37265cdaeacc12d3"></a>
## `sg_pop_debug_group`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_pop_debug_group ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_pop_debug_group()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6292](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6292)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_553395a61496c229"></a>
## `sg_push_debug_group`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_push_debug_group ( const char * name )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_push_debug_group(name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6291](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6291)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96ebffc685c00a9b"></a>
## `sg_query_backend`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_backend sg_query_backend ( void )
```

**Native result:** `sg_backend`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_backend()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6340](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6340)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e6b2b4dbcd182d7"></a>
## `sg_query_buffer_defaults`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_buffer_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_defaults ( const sg_buffer_desc * desc )
```

получить структуру описания создания ресурса с заменой их значений по умолчанию

**Native result:** `sg_buffer_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_buffer_defaults(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6368](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6368) · [sokol_gfx.h:6369](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6369)


<a id="method-capi_fa304bbf38b053dd"></a>
## `sg_query_buffer_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_buffer_desc sg_query_buffer_desc ( sg_buffer buf )
```

получить структуры desc, соответствующие конкретному ресурсу (обратите внимание, что не все атрибуты создания могут быть предоставлены)

**Native result:** `sg_buffer_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_buffer_desc(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6361](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6361) · [sokol_gfx.h:6362](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6362)


<a id="method-capi_61da51dc43fb38d9"></a>
## `sg_query_buffer_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_buffer_info sg_query_buffer_info ( sg_buffer buf )
```

получить информацию времени выполнения о ресурсе

**Native result:** `sg_buffer_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_buffer_info(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6354](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6354) · [sokol_gfx.h:6355](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6355)


<a id="method-capi_5c8f02a8b41b6479"></a>
## `sg_query_buffer_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL size_t sg_query_buffer_size ( sg_buffer buf )
```

различные function запроса

**Native result:** `size_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_buffer_size(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6375](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6375) · [sokol_gfx.h:6376](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6376)


<a id="method-capi_4a9c4aa72e703ed4"></a>
## `sg_query_buffer_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_buffer_state ( sg_buffer buf )
```

получить текущее состояние ресурса (INITIAL, ALLOC, VALID, FAILED, INVALID)

**Native result:** `sg_resource_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_buffer_state(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6347](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6347) · [sokol_gfx.h:6348](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6348)


<a id="method-capi_3fd68c8d618a2f18"></a>
## `sg_query_buffer_usage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_buffer_usage sg_query_buffer_usage ( sg_buffer buf )
```

**Native result:** `sg_buffer_usage`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_buffer_usage(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6377](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6377)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9613dda770f3bdd6"></a>
## `sg_query_desc`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_desc sg_query_desc ( void )
```

получение информации

**Native result:** `sg_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_desc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6338](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6338) · [sokol_gfx.h:6339](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6339)


<a id="method-capi_913e3fbfef94c03a"></a>
## `sg_query_features`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_features sg_query_features ( void )
```

**Native result:** `sg_features`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_features()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6341](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6341)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b951bb50119e04fe"></a>
## `sg_query_image_defaults`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_image_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_image_desc sg_query_image_defaults ( const sg_image_desc * desc )
```

**Native result:** `sg_image_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_defaults(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6370](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6370)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4947bc504af194f"></a>
## `sg_query_image_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_image_desc sg_query_image_desc ( sg_image img )
```

**Native result:** `sg_image_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_desc(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6363](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6363)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_564f665e6e2ecc4a"></a>
## `sg_query_image_height`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL int sg_query_image_height ( sg_image img )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_height(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6380](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6380)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21c6f9d19c389527"></a>
## `sg_query_image_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_image_info sg_query_image_info ( sg_image img )
```

**Native result:** `sg_image_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_info(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6356](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6356)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1cebd2b262780ed"></a>
## `sg_query_image_num_mipmaps`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL int sg_query_image_num_mipmaps ( sg_image img )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_num_mipmaps(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6382](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6382)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_933752c1400a4b03"></a>
## `sg_query_image_num_slices`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL int sg_query_image_num_slices ( sg_image img )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_num_slices(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6381](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6381)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76696e2c84d4b194"></a>
## `sg_query_image_pixelformat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_pixel_format sg_query_image_pixelformat ( sg_image img )
```

**Native result:** `sg_pixel_format`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_pixelformat(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6383](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6383)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_786b8c8ae07c9c6c"></a>
## `sg_query_image_sample_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL int sg_query_image_sample_count ( sg_image img )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_sample_count(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6385](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6385)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_065896f5dcd47084"></a>
## `sg_query_image_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_image_state ( sg_image img )
```

**Native result:** `sg_resource_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_state(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6349](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6349)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d6bc21efdc59f13"></a>
## `sg_query_image_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_image_type sg_query_image_type ( sg_image img )
```

**Native result:** `sg_image_type`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_type(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6378](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6378)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0bed83970093b06"></a>
## `sg_query_image_usage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_image_usage sg_query_image_usage ( sg_image img )
```

**Native result:** `sg_image_usage`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_usage(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6384](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6384)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31409ce0de6bd272"></a>
## `sg_query_image_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL int sg_query_image_width ( sg_image img )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_image_width(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6379](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6379)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bc61ae1ed089dff"></a>
## `sg_query_limits`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_limits sg_query_limits ( void )
```

**Native result:** `sg_limits`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_limits()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6342](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6342)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_061c11473983e06d"></a>
## `sg_query_pass_state`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_pass_state sg_query_pass_state ( void )
```

**Native result:** `sg_pass_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_pass_state()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6346](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6346)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2371f69f8d7835c"></a>
## `sg_query_pipeline_defaults`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_pipeline_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_pipeline_desc sg_query_pipeline_defaults ( const sg_pipeline_desc * desc )
```

**Native result:** `sg_pipeline_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_pipeline_defaults(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6373](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6373)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8f6a556e966b528"></a>
## `sg_query_pipeline_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_pipeline_desc sg_query_pipeline_desc ( sg_pipeline pip )
```

**Native result:** `sg_pipeline_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_pipeline_desc(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6366](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6366)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_900be839f7954ef4"></a>
## `sg_query_pipeline_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_pipeline_info sg_query_pipeline_info ( sg_pipeline pip )
```

**Native result:** `sg_pipeline_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_pipeline_info(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6359](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6359)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eeb94ad81af68dff"></a>
## `sg_query_pipeline_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_pipeline_state ( sg_pipeline pip )
```

**Native result:** `sg_resource_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_pipeline_state(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6352](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6352)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fcd263ed2a9fb8d1"></a>
## `sg_query_pixelformat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fmt` | `sg_pixel_format` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_pixelformat_info sg_query_pixelformat ( sg_pixel_format fmt )
```

**Native result:** `sg_pixelformat_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_pixelformat(fmt := input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6343](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6343)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c32289d09b49221"></a>
## `sg_query_row_pitch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fmt` | `sg_pixel_format` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `row_align_bytes` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL int sg_query_row_pitch ( sg_pixel_format fmt , int width , int row_align_bytes )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_row_pitch(fmt := input_fmt; width := input_width; row_align_bytes := input_row_align_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6344](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6344)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c997d99414742128"></a>
## `sg_query_sampler_defaults`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_sampler_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_sampler_desc sg_query_sampler_defaults ( const sg_sampler_desc * desc )
```

**Native result:** `sg_sampler_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_sampler_defaults(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6371](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6371)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2abd81d11c132762"></a>
## `sg_query_sampler_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_sampler_desc sg_query_sampler_desc ( sg_sampler smp )
```

**Native result:** `sg_sampler_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_sampler_desc(smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6364](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6364)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2ef24c365f1d6a2"></a>
## `sg_query_sampler_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_sampler_info sg_query_sampler_info ( sg_sampler smp )
```

**Native result:** `sg_sampler_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_sampler_info(smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6357](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6357)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80338e7d46326010"></a>
## `sg_query_sampler_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_sampler_state ( sg_sampler smp )
```

**Native result:** `sg_resource_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_sampler_state(smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6350](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6350)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76f367949bbaf742"></a>
## `sg_query_shader_defaults`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_shader_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_shader_desc sg_query_shader_defaults ( const sg_shader_desc * desc )
```

**Native result:** `sg_shader_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_shader_defaults(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6372](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6372)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0fff3c59ed04ae2"></a>
## `sg_query_shader_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_shader_desc sg_query_shader_desc ( sg_shader shd )
```

**Native result:** `sg_shader_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_shader_desc(shd := input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6365](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6365)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a41ca370044b6e0"></a>
## `sg_query_shader_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_shader_info sg_query_shader_info ( sg_shader shd )
```

**Native result:** `sg_shader_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_shader_info(shd := input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6358](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6358)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7f5a8a008c9a185"></a>
## `sg_query_shader_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_shader_state ( sg_shader shd )
```

**Native result:** `sg_resource_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_shader_state(shd := input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6351](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6351)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb5a4dfea3f81055"></a>
## `sg_query_stats`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL sg_stats sg_query_stats ( void )
```

**Native result:** `sg_stats`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_stats()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6426](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6426)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bcce3b9a755db941"></a>
## `sg_query_surface_pitch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fmt` | `sg_pixel_format` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `row_align_bytes` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL int sg_query_surface_pitch ( sg_pixel_format fmt , int width , int height , int row_align_bytes )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_surface_pitch(fmt := input_fmt; width := input_width; height := input_height; row_align_bytes := input_row_align_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6345](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6345)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2821b2e6acdc58e6"></a>
## `sg_query_view_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_buffer sg_query_view_buffer ( sg_view view )
```

**Native result:** `sg_buffer`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_view_buffer(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6388](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6388)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8104266ae14e5ce7"></a>
## `sg_query_view_defaults`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_view_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_view_desc sg_query_view_defaults ( const sg_view_desc * desc )
```

**Native result:** `sg_view_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_view_defaults(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6374](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6374)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_354565194343c7fb"></a>
## `sg_query_view_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_view_desc sg_query_view_desc ( sg_view view )
```

**Native result:** `sg_view_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_view_desc(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6367](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6367)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4f3db78824f8e54"></a>
## `sg_query_view_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_image sg_query_view_image ( sg_view view )
```

**Native result:** `sg_image`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_view_image(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6387](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6387)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2bb3e0e7a6c446c"></a>
## `sg_query_view_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_view_info sg_query_view_info ( sg_view view )
```

**Native result:** `sg_view_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_view_info(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6360](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6360)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b18b6daf69b9996"></a>
## `sg_query_view_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_resource_state sg_query_view_state ( sg_view view )
```

**Native result:** `sg_resource_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_view_state(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6353](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6353)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a915d035def106d"></a>
## `sg_query_view_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_view_type sg_query_view_type ( sg_view view )
```

**Native result:** `sg_view_type`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_query_view_type(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6386](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6386)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31aaf36b0a60203d"></a>
## `sg_remove_commit_listener`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `listener` | `sg_commit_listener` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL bool sg_remove_commit_listener ( sg_commit_listener listener )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_remove_commit_listener(listener := input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6294](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6294)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b34ef914245948fc"></a>
## `sg_reset_state_cache`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_reset_state_cache ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_reset_state_cache()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6289](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6289)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e52d683cafc4b20"></a>
## `sg_seal_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_seal_buffer ( sg_buffer buf )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_seal_buffer(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6332](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6332)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f2fd7aa907fe1c5"></a>
## `sg_seal_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_seal_image ( sg_image img )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_seal_image(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6333](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6333)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ba4459c1b7e019e"></a>
## `sg_setup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_setup ( const sg_desc * desc )
```

настройки и различные function

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_setup(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6285](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6285) · [sokol_gfx.h:6286](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6286)


<a id="method-capi_09a464e7d00e3bb1"></a>
## `sg_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL void sg_shutdown ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6287](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51fd64087da44d49"></a>
## `sg_stats_enabled`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL bool sg_stats_enabled ( void )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_stats_enabled()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6425](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6425)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3242ef4eec8c6ece"></a>
## `sg_uninit_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_uninit_buffer ( sg_buffer buf )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_uninit_buffer(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6409](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6409)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55480fb33cc4b4a7"></a>
## `sg_uninit_image`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_uninit_image ( sg_image img )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_uninit_image(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6410](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6410)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9dec7817e6c0bcc3"></a>
## `sg_uninit_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_uninit_pipeline ( sg_pipeline pip )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_uninit_pipeline(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6413](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6413)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf5c4c73be54a675"></a>
## `sg_uninit_sampler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_uninit_sampler ( sg_sampler smp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_uninit_sampler(smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6411](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6411)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e33ca8d1e706e454"></a>
## `sg_uninit_shader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_uninit_shader ( sg_shader shd )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_uninit_shader(shd := input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6412](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6412)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2fa4220d459b45c"></a>
## `sg_uninit_view`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_uninit_view ( sg_view view )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_uninit_view(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6414](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6414)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_522afd885b313bbe"></a>
## `sg_wgpu_command_encoder`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_command_encoder ( void )
```

WebGPU: вернуть WGPUCommandEncoder этого frame

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_wgpu_command_encoder()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6586](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6586) · [sokol_gfx.h:6587](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6587)


<a id="method-capi_b441dc324649bf94"></a>
## `sg_wgpu_compute_pass_encoder`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_compute_pass_encoder ( void )
```

WebGPU: возвращает WGPUComputePassEncoder текущего прохода (возвращает 0 при внешнем проходе или в проходе рендеринга)

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_wgpu_compute_pass_encoder()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6590](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6590) · [sokol_gfx.h:6591](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6591)


<a id="method-capi_02db78be69e2179a"></a>
## `sg_wgpu_device`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_device ( void )
```

WebGPU: вернуть object WGPUDevice

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_wgpu_device()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6582](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6582) · [sokol_gfx.h:6583](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6583)


<a id="method-capi_18305fb882b7ad49"></a>
## `sg_wgpu_query_buffer_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `sg_buffer` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_wgpu_buffer_info sg_wgpu_query_buffer_info ( sg_buffer buf )
```

WebGPU: получить object ресурсов внутреннего buffer

**Native result:** `sg_wgpu_buffer_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_wgpu_query_buffer_info(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6592](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6592) · [sokol_gfx.h:6593](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6593)


<a id="method-capi_4b55d9ca865250f0"></a>
## `sg_wgpu_query_image_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `sg_image` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_wgpu_image_info sg_wgpu_query_image_info ( sg_image img )
```

WebGPU: получить внутренние object ресурсов изображения

**Native result:** `sg_wgpu_image_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_wgpu_query_image_info(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6594](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6594) · [sokol_gfx.h:6595](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6595)


<a id="method-capi_c0878d80c07b28f0"></a>
## `sg_wgpu_query_pipeline_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sg_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_wgpu_pipeline_info sg_wgpu_query_pipeline_info ( sg_pipeline pip )
```

WebGPU: получение object ресурсов внутреннего конвейера

**Native result:** `sg_wgpu_pipeline_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_wgpu_query_pipeline_info(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6600](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6600) · [sokol_gfx.h:6601](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6601)


<a id="method-capi_3943318bf9880b17"></a>
## `sg_wgpu_query_sampler_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_wgpu_sampler_info sg_wgpu_query_sampler_info ( sg_sampler smp )
```

WebGPU: получить внутренние object ресурсов сэмплера

**Native result:** `sg_wgpu_sampler_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_wgpu_query_sampler_info(smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6596](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6596) · [sokol_gfx.h:6597](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6597)


<a id="method-capi_40f5fd03c87f1157"></a>
## `sg_wgpu_query_shader_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `shd` | `sg_shader` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_wgpu_shader_info sg_wgpu_query_shader_info ( sg_shader shd )
```

WebGPU: получить внутренние object ресурсов shader

**Native result:** `sg_wgpu_shader_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_wgpu_query_shader_info(shd := input_shd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6598](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6598) · [sokol_gfx.h:6599](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6599)


<a id="method-capi_f0a3959dd25d13c2"></a>
## `sg_wgpu_query_view_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `view` | `sg_view` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL sg_wgpu_view_info sg_wgpu_query_view_info ( sg_view view )
```

WebGPU: получить object ресурсов внутреннего представления

**Native result:** `sg_wgpu_view_info`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_wgpu_query_view_info(view := input_view)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6602](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6602) · [sokol_gfx.h:6603](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6603)


<a id="method-capi_c0bac260a452ffbb"></a>
## `sg_wgpu_queue`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_queue ( void )
```

WebGPU: вернуть object WGPUQueue

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_wgpu_queue()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6584](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6584) · [sokol_gfx.h:6585](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6585)


<a id="method-capi_a400a586145299da"></a>
## `sg_wgpu_render_pass_encoder`

### Аргументы

Без аргументов.

```c
SOKOL_GFX_API_DECL const void * sg_wgpu_render_pass_encoder ( void )
```

WebGPU: возвращает WGPURenderPassEncoder текущего прохода (возвращает 0 при внешнем проходе или в вычислительном проходе)

**Native result:** `const void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_wgpu_render_pass_encoder()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gfx.h:6588](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6588) · [sokol_gfx.h:6589](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6589)


<a id="method-capi_e4308525245de0b6"></a>
## `sg_write_buffer_transient`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_write_buffer_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_write_buffer_transient ( const sg_write_buffer_desc * desc )
```

function обновления ресурсов (wip new resource update api)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_write_buffer_transient(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6327](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6327) · [sokol_gfx.h:6328](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6328)


<a id="method-capi_912dd8f212ea1ae3"></a>
## `sg_write_buffer_unsealed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_write_buffer_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_write_buffer_unsealed ( const sg_write_buffer_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_write_buffer_unsealed(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6330](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6330)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3697aeb466c2e525"></a>
## `sg_write_image_transient`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_write_image_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_write_image_transient ( const sg_write_image_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_write_image_transient(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6329](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6329)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5682a9234617a733"></a>
## `sg_write_image_unsealed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_write_image_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GFX_API_DECL void sg_write_image_unsealed ( const sg_write_image_desc * desc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sg_write_image_unsealed(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gfx.h:6331](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6331)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb695e57fb81b6d4"></a>
## `sgl_begin_line_strip`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_line_strip ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_begin_line_strip()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:909](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L909)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98db00389677cf27"></a>
## `sgl_begin_lines`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_lines ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_begin_lines()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:908](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L908)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_204c33df1aeea532"></a>
## `sgl_begin_points`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_points ( void )
```

определить примитивы, каждое начало/конец — это одна команда рисования

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_begin_points()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:906](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L906) · [sokol_gl.h:907](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L907)


<a id="method-capi_14de6b79ade390bd"></a>
## `sgl_begin_quads`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_quads ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_begin_quads()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:912](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L912)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a7e834834804c21"></a>
## `sgl_begin_triangle_strip`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_triangle_strip ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_begin_triangle_strip()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:911](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L911)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4677b5059928f731"></a>
## `sgl_begin_triangles`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_begin_triangles ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_begin_triangles()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:910](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L910)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f47f52aeae8533b4"></a>
## `sgl_c1i`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rgba` | `uint32_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_c1i ( uint32_t rgba )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_c1i(rgba := input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:903](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L903)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62abe40058fd790c"></a>
## `sgl_c3b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_c3b ( uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_c3b(r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:901](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L901)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f47b2c9c7242c45"></a>
## `sgl_c3f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_c3f ( float r , float g , float b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_c3f(r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:899](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L899)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be05953a21f7e275"></a>
## `sgl_c4b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |
| `a` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_c4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_c4b(r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:902](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L902)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8118c21883364acc"></a>
## `sgl_c4f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |
| `a` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_c4f ( float r , float g , float b , float a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_c4f(r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:900](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L900)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_049504034cdcbdf7"></a>
## `sgl_context_draw`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_context_draw ( sgl_context ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_context_draw(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:852](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L852)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c02092d90a094f4"></a>
## `sgl_context_draw_layer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Параметр исходного C-объявления. |
| `layer_id` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_context_draw_layer ( sgl_context ctx , int layer_id )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_context_draw_layer(ctx := input_ctx; layer_id := input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:854](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L854)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e63e39ccee0d5ee3"></a>
## `sgl_context_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL sgl_error_t sgl_context_error ( sgl_context ctx )
```

**Native result:** `sgl_error_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_context_error(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:837](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L837)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_25fb5c8f94cf28c3"></a>
## `sgl_context_make_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Параметр исходного C-объявления. |
| `desc` | `const sg_pipeline_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL sgl_pipeline sgl_context_make_pipeline ( sgl_context ctx , const sg_pipeline_desc * desc )
```

**Native result:** `sgl_pipeline`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_context_make_pipeline(ctx := input_ctx; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:858](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L858)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1df259ab971c3aaa"></a>
## `sgl_default_context`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL sgl_context sgl_default_context ( void )
```

**Native result:** `sgl_context`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_default_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:844](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L844)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff35791416f95e1d"></a>
## `sgl_defaults`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_defaults ( void )
```

рендеринг function состояния

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_defaults()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:861](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L861) · [sokol_gl.h:862](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L862)


<a id="method-capi_1b1e43f67d853d6d"></a>
## `sgl_deg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rad` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL float sgl_deg ( float rad )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_deg(rad := input_rad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:835](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L835)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b036cec16ffaf27"></a>
## `sgl_destroy_context`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_destroy_context ( sgl_context ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_destroy_context(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:841](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L841)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38ca8a850fa82d96"></a>
## `sgl_destroy_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sgl_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_destroy_pipeline ( sgl_pipeline pip )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_destroy_pipeline(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:859](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L859)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79db40655edb8ff9"></a>
## `sgl_disable_texture`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_disable_texture ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_disable_texture()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:868](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L868)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5048fe8a00160d67"></a>
## `sgl_draw`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_draw ( void )
```

рисовать записанные команды (вызов внутри прохода рендеринга sokol-gfx)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_draw()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:850](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L850) · [sokol_gl.h:851](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L851)


<a id="method-capi_1a739532b9e0943e"></a>
## `sgl_draw_layer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer_id` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_draw_layer ( int layer_id )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_draw_layer(layer_id := input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:853](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L853)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c60d2dc2d5237eb"></a>
## `sgl_enable_texture`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_enable_texture ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_enable_texture()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:867](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L867)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ede828c53c755b2d"></a>
## `sgl_end`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_end ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_end()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:937](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L937)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3153398117d01318"></a>
## `sgl_error`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL sgl_error_t sgl_error ( void )
```

**Native result:** `sgl_error_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_error()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:836](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L836)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e054836e5104b3c"></a>
## `sgl_frustum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `float` | Параметр исходного C-объявления. |
| `r` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |
| `t` | `float` | Параметр исходного C-объявления. |
| `n` | `float` | Параметр исходного C-объявления. |
| `f` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_frustum ( float l , float r , float b , float t , float n , float f )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_frustum(l := input_l; r := input_r; b := input_b; t := input_t; n := input_n; f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:890](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L890)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_959fe8d6c4661cbd"></a>
## `sgl_get_context`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL sgl_context sgl_get_context ( void )
```

**Native result:** `sgl_context`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_get_context()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:843](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L843)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e7867dcf1ed726f9"></a>
## `sgl_layer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `layer_id` | `int` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_layer ( int layer_id )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_layer(layer_id := input_layer_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:870](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L870)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_42c7fa91916ee927"></a>
## `sgl_load_default_pipeline`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_load_default_pipeline ( void )
```

function stack конвейера

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_load_default_pipeline()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:872](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L872) · [sokol_gl.h:873](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L873)


<a id="method-capi_e6ea5810975c532d"></a>
## `sgl_load_identity`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_load_identity ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_load_identity()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:882](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L882)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_114204db07b44085"></a>
## `sgl_load_matrix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `const float [ 16 ]` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_load_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_load_matrix(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:883](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L883)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfa25dc48b097ed2"></a>
## `sgl_load_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pip` | `sgl_pipeline` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_load_pipeline ( sgl_pipeline pip )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_load_pipeline(pip := input_pip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:874](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L874)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52ab74fe47b08481"></a>
## `sgl_load_transpose_matrix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `const float [ 16 ]` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_load_transpose_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_load_transpose_matrix(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:884](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L884)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60f40314cb1fe33a"></a>
## `sgl_lookat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `eye_x` | `float` | Параметр исходного C-объявления. |
| `eye_y` | `float` | Параметр исходного C-объявления. |
| `eye_z` | `float` | Параметр исходного C-объявления. |
| `center_x` | `float` | Параметр исходного C-объявления. |
| `center_y` | `float` | Параметр исходного C-объявления. |
| `center_z` | `float` | Параметр исходного C-объявления. |
| `up_x` | `float` | Параметр исходного C-объявления. |
| `up_y` | `float` | Параметр исходного C-объявления. |
| `up_z` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_lookat ( float eye_x , float eye_y , float eye_z , float center_x , float center_y , float center_z , float up_x , float up_y , float up_z )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_lookat(eye_x := input_eye_x; eye_y := input_eye_y; eye_z := input_eye_z; center_x := input_center_x; center_y := input_center_y; center_z := input_center_z; up_x := input_up_x; up_y := input_up_y; up_z := input_up_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:893](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L893)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2424232952d893dd"></a>
## `sgl_make_context`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sgl_context_desc_t *` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL sgl_context sgl_make_context ( const sgl_context_desc_t * desc )
```

контекстные function

**Native result:** `sgl_context`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_make_context(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:839](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L839) · [sokol_gl.h:840](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L840)


<a id="method-capi_4e0c25d81ab4eef2"></a>
## `sgl_make_pipeline`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sg_pipeline_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL sgl_pipeline sgl_make_pipeline ( const sg_pipeline_desc * desc )
```

создавать и уничтожать object конвейера

**Native result:** `sgl_pipeline`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_make_pipeline(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:856](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L856) · [sokol_gl.h:857](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L857)


<a id="method-capi_f2c03cdfe2596e14"></a>
## `sgl_matrix_mode_modelview`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_modelview ( void )
```

function матричного stack

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_matrix_mode_modelview()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:878](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L878) · [sokol_gl.h:879](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L879)


<a id="method-capi_80f250092446b22c"></a>
## `sgl_matrix_mode_projection`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_projection ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_matrix_mode_projection()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:880](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L880)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe1209c2f68adfdf"></a>
## `sgl_matrix_mode_texture`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_matrix_mode_texture ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_matrix_mode_texture()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:881](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L881)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1390ad21c9340cb8"></a>
## `sgl_mult_matrix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `const float [ 16 ]` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_mult_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_mult_matrix(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:885](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L885)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4783de7923e0a49"></a>
## `sgl_mult_transpose_matrix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `const float [ 16 ]` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_mult_transpose_matrix ( const float m [ 16 ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_mult_transpose_matrix(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:886](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L886)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6dc6bb289b51c75"></a>
## `sgl_num_commands`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL int sgl_num_commands ( void )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_num_commands()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:848](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L848)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f329286b6de9c34"></a>
## `sgl_num_vertices`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL int sgl_num_vertices ( void )
```

получить информацию о записанных vertex и командах в текущем context

**Native result:** `int`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_num_vertices()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:846](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L846) · [sokol_gl.h:847](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L847)


<a id="method-capi_051856950e7a1a62"></a>
## `sgl_ortho`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `float` | Параметр исходного C-объявления. |
| `r` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |
| `t` | `float` | Параметр исходного C-объявления. |
| `n` | `float` | Параметр исходного C-объявления. |
| `f` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_ortho ( float l , float r , float b , float t , float n , float f )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_ortho(l := input_l; r := input_r; b := input_b; t := input_t; n := input_n; f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:891](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L891)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c46cb4ddf352ce7a"></a>
## `sgl_perspective`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fov_y` | `float` | Параметр исходного C-объявления. |
| `aspect` | `float` | Параметр исходного C-объявления. |
| `z_near` | `float` | Параметр исходного C-объявления. |
| `z_far` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_perspective ( float fov_y , float aspect , float z_near , float z_far )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_perspective(fov_y := input_fov_y; aspect := input_aspect; z_near := input_z_near; z_far := input_z_far)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:892](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L892)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef167be65ddc6c34"></a>
## `sgl_point_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_point_size ( float s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_point_size(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:904](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L904)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ab7cd9c4a2056b1a"></a>
## `sgl_pop_matrix`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_pop_matrix ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_pop_matrix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:895](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L895)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8529810bf5c52993"></a>
## `sgl_pop_pipeline`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_pop_pipeline ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_pop_pipeline()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:876](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L876)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5107f3af15bbc6e2"></a>
## `sgl_push_matrix`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_push_matrix ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_push_matrix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:894](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L894)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_008136473ccbe664"></a>
## `sgl_push_pipeline`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_push_pipeline ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_push_pipeline()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:875](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L875)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4faca2e3f5517be9"></a>
## `sgl_rad`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `deg` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL float sgl_rad ( float deg )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_rad(deg := input_deg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:834](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L834)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b373d66068341da0"></a>
## `sgl_rotate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `angle_rad` | `float` | Параметр исходного C-объявления. |
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_rotate ( float angle_rad , float x , float y , float z )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_rotate(angle_rad := input_angle_rad; x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:887](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L887)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f57fcb274e8f8044"></a>
## `sgl_scale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_scale ( float x , float y , float z )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_scale(x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:888](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L888)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b35f951c7a46b327"></a>
## `sgl_scissor_rect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_scissor_rect ( int x , int y , int w , int h , bool origin_top_left )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_scissor_rect(x := input_x; y := input_y; w := input_w; h := input_h; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:865](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L865)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46622a81d022613b"></a>
## `sgl_scissor_rectf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `w` | `float` | Параметр исходного C-объявления. |
| `h` | `float` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_scissor_rectf ( float x , float y , float w , float h , bool origin_top_left )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_scissor_rectf(x := input_x; y := input_y; w := input_w; h := input_h; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:866](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L866)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44240057f52ebd0d"></a>
## `sgl_set_context`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `sgl_context` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_set_context ( sgl_context ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_set_context(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:842](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L842)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a220f83c6ade6f9e"></a>
## `sgl_setup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `desc` | `const sgl_desc_t *` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_setup ( const sgl_desc_t * desc )
```

настройка/выключение/разное

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_setup(desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:831](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L831) · [sokol_gl.h:832](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L832)


<a id="method-capi_92e388445e1634fc"></a>
## `sgl_shutdown`

### Аргументы

Без аргументов.

```c
SOKOL_GL_API_DECL void sgl_shutdown ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_gl.h:833](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L833)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73998d482e47d47d"></a>
## `sgl_t2f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_t2f ( float u , float v )
```

эти function устанавливают только внутренний «текущий texcoord/цвет/размер точки» (действителен внутри или снаружи начала/конца)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_t2f(u := input_u; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:897](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L897) · [sokol_gl.h:898](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L898)


<a id="method-capi_63736a25f4896659"></a>
## `sgl_texture`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tex_view` | `sg_view` | Параметр исходного C-объявления. |
| `smp` | `sg_sampler` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_texture ( sg_view tex_view , sg_sampler smp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_texture(tex_view := input_tex_view; smp := input_smp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:869](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L869)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76b55558e06d95e2"></a>
## `sgl_translate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_translate ( float x , float y , float z )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_translate(x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:889](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L889)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee0973f9dfade5ca"></a>
## `sgl_v2f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f ( float x , float y )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f(x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:913](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L913)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee9cf01bcb40fc07"></a>
## `sgl_v2f_c1i`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `rgba` | `uint32_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f_c1i ( float x , float y , uint32_t rgba )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f_c1i(x := input_x; y := input_y; rgba := input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:921](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L921)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b3d96c9ab68e995"></a>
## `sgl_v2f_c3b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f_c3b ( float x , float y , uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f_c3b(x := input_x; y := input_y; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:918](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L918)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d045a13c4692322"></a>
## `sgl_v2f_c3f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f_c3f ( float x , float y , float r , float g , float b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f_c3f(x := input_x; y := input_y; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:917](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L917)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ab8d458d16e9d1bc"></a>
## `sgl_v2f_c4b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |
| `a` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f_c4b ( float x , float y , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f_c4b(x := input_x; y := input_y; r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:920](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L920)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_abea34de80cda221"></a>
## `sgl_v2f_c4f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |
| `a` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f_c4f ( float x , float y , float r , float g , float b , float a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f_c4f(x := input_x; y := input_y; r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:919](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L919)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b479e1e61293f51f"></a>
## `sgl_v2f_t2f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f ( float x , float y , float u , float v )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f_t2f(x := input_x; y := input_y; u := input_u; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:915](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L915)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11d2ce12ede08557"></a>
## `sgl_v2f_t2f_c1i`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |
| `rgba` | `uint32_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c1i ( float x , float y , float u , float v , uint32_t rgba )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c1i(x := input_x; y := input_y; u := input_u; v := input_v; rgba := input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:931](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L931)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2fbd110cbb945a0b"></a>
## `sgl_v2f_t2f_c3b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c3b ( float x , float y , float u , float v , uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c3b(x := input_x; y := input_y; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:928](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L928)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_583e272cf9f70dba"></a>
## `sgl_v2f_t2f_c3f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c3f ( float x , float y , float u , float v , float r , float g , float b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c3f(x := input_x; y := input_y; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:927](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L927)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_78cb902f46d32a3c"></a>
## `sgl_v2f_t2f_c4b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |
| `a` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c4b ( float x , float y , float u , float v , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c4b(x := input_x; y := input_y; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:930](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L930)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d331c9a0e1f74b92"></a>
## `sgl_v2f_t2f_c4f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |
| `a` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v2f_t2f_c4f ( float x , float y , float u , float v , float r , float g , float b , float a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v2f_t2f_c4f(x := input_x; y := input_y; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:929](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L929)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df8294107bc0a349"></a>
## `sgl_v3f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f ( float x , float y , float z )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f(x := input_x; y := input_y; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:914](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L914)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c328b4e009137b6"></a>
## `sgl_v3f_c1i`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `rgba` | `uint32_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f_c1i ( float x , float y , float z , uint32_t rgba )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f_c1i(x := input_x; y := input_y; z := input_z; rgba := input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:926](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L926)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9151ab5016ca9ec6"></a>
## `sgl_v3f_c3b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f_c3b ( float x , float y , float z , uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f_c3b(x := input_x; y := input_y; z := input_z; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:923](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L923)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e23b7a6f6bb414dc"></a>
## `sgl_v3f_c3f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f_c3f ( float x , float y , float z , float r , float g , float b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f_c3f(x := input_x; y := input_y; z := input_z; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:922](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L922)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4502c67976148b31"></a>
## `sgl_v3f_c4b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |
| `a` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f_c4b ( float x , float y , float z , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f_c4b(x := input_x; y := input_y; z := input_z; r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:925](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L925)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83a049ad7a835517"></a>
## `sgl_v3f_c4f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |
| `a` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f_c4f ( float x , float y , float z , float r , float g , float b , float a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f_c4f(x := input_x; y := input_y; z := input_z; r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:924](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L924)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_afb5342e99a5276d"></a>
## `sgl_v3f_t2f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f ( float x , float y , float z , float u , float v )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f_t2f(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:916](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L916)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a56160733d4fb787"></a>
## `sgl_v3f_t2f_c1i`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |
| `rgba` | `uint32_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c1i ( float x , float y , float z , float u , float v , uint32_t rgba )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c1i(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v; rgba := input_rgba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:936](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L936)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a103bb96d11440e5"></a>
## `sgl_v3f_t2f_c3b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c3b ( float x , float y , float z , float u , float v , uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c3b(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:933](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L933)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91a8ec0d9f572b51"></a>
## `sgl_v3f_t2f_c3f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c3f ( float x , float y , float z , float u , float v , float r , float g , float b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c3f(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:932](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L932)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d101696a3288d0a9"></a>
## `sgl_v3f_t2f_c4b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |
| `a` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c4b ( float x , float y , float z , float u , float v , uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c4b(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:935](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L935)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6c4bdebb1fcffcc"></a>
## `sgl_v3f_t2f_c4f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `z` | `float` | Параметр исходного C-объявления. |
| `u` | `float` | Параметр исходного C-объявления. |
| `v` | `float` | Параметр исходного C-объявления. |
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |
| `a` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_v3f_t2f_c4f ( float x , float y , float z , float u , float v , float r , float g , float b , float a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_v3f_t2f_c4f(x := input_x; y := input_y; z := input_z; u := input_u; v := input_v; r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:934](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L934)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d7c8c06e2cf9134"></a>
## `sgl_viewport`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_viewport ( int x , int y , int w , int h , bool origin_top_left )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_viewport(x := input_x; y := input_y; w := input_w; h := input_h; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:863](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L863)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca2b1b2fbbae3085"></a>
## `sgl_viewportf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |
| `y` | `float` | Параметр исходного C-объявления. |
| `w` | `float` | Параметр исходного C-объявления. |
| `h` | `float` | Параметр исходного C-объявления. |
| `origin_top_left` | `bool` | Параметр исходного C-объявления. |

```c
SOKOL_GL_API_DECL void sgl_viewportf ( float x , float y , float w , float h , bool origin_top_left )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sgl_viewportf(x := input_x; y := input_y; w := input_w; h := input_h; origin_top_left := input_origin_top_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_gl.h:864](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L864)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9220661c6864dfa0"></a>
## `sglue_environment`

### Аргументы

Без аргументов.

```c
SOKOL_GLUE_API_DECL sg_environment sglue_environment ( void )
```

**Native result:** `sg_environment`.

**Форма вызова:**

```lm2
image\gpu\sokol\sglue_environment()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_glue.h:106](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_glue.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb0c132190f9fbc9"></a>
## `sglue_swapchain`

### Аргументы

Без аргументов.

```c
SOKOL_GLUE_API_DECL sg_swapchain sglue_swapchain ( void )
```

**Native result:** `sg_swapchain`.

**Форма вызова:**

```lm2
image\gpu\sokol\sglue_swapchain()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_glue.h:107](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_glue.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae8f8b92a0a336f2"></a>
## `slbx_letterbox`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `desc` | `const slbx_letterbox_desc *` | Параметр исходного C-объявления. |

```c
SOKOL_LETTERBOX_API_DECL slbx_viewport slbx_letterbox ( int width , int height , const slbx_letterbox_desc * desc )
```

вычислить viewport для содержимого с фиксированным соотношением сторон 'letterboxing' во фреймбуфере с переменным соотношением сторон

**Native result:** `slbx_viewport`.

**Форма вызова:**

```lm2
image\gpu\sokol\slbx_letterbox(width := input_width; height := input_height; desc := input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_letterbox.h:173](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_letterbox.h#L173) · [sokol_letterbox.h:174](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_letterbox.h#L174)


<a id="method-capi_ccf8395681f46c77"></a>
## `slog_func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tag` | `const char *` | Параметр исходного C-объявления. |
| `log_level` | `uint32_t` | Параметр исходного C-объявления. |
| `log_item` | `uint32_t` | Параметр исходного C-объявления. |
| `message` | `const char *` | Параметр исходного C-объявления. |
| `line_nr` | `uint32_t` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
SOKOL_LOG_API_DECL void slog_func ( const char * tag , uint32_t log_level , uint32_t log_item , const char * message , uint32_t line_nr , const char * filename , void * user_data )
```

Подключите эту function к элементу структуры logger.func при инициализации любого из заголовков sokol. Например, для sokol_audio.h это будет выглядеть так:

saudio_setup(&(saudio_desc){ .logger = { .func = slog_func } });

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\slog_func(tag := input_tag; log_level := input_log_level; log_item := input_log_item; message := input_message; line_nr := input_line_nr; filename := input_filename; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_log.h:124](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_log.h#L124) · [sokol_log.h:134](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_log.h#L134)


<a id="method-capi_f062eb4c8d5d54b8"></a>
## `smemtrack_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
SOKOL_MEMTRACK_API_DECL void * smemtrack_alloc ( size_t size , void * user_data )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
image\gpu\sokol\smemtrack_alloc(size := input_size; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_memtrack.h:99](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_memtrack.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd3f3e121ed5bef6"></a>
## `smemtrack_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
SOKOL_MEMTRACK_API_DECL void smemtrack_free ( void * ptr , void * user_data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\smemtrack_free(ptr := input_ptr; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_memtrack.h:100](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_memtrack.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10e912279224607b"></a>
## `smemtrack_info`

### Аргументы

Без аргументов.

```c
SOKOL_MEMTRACK_API_DECL smemtrack_info_t smemtrack_info ( void )
```

**Native result:** `smemtrack_info_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\smemtrack_info()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_memtrack.h:98](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_memtrack.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88f4db49a709e7eb"></a>
## `sokol_main`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `argc` | `int` | Параметр исходного C-объявления. |
| `argv` | `char * [ ]` | Параметр исходного C-объявления. |

```c
extern sapp_desc sokol_main ( int argc , char * argv [ ] )
```

это всего лишь заглушка, поэтому linker не жалуется

**Native result:** `sapp_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sokol_main(argc := input_argc; argv := input_argv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_app.h:14565](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L14565) · [sokol_app.h:2196](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2196)


<a id="method-capi_b90bcb20ce8f55e8"></a>
## `sshape_box_sizes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tiles` | `uint32_t` | Параметр исходного C-объявления. |
| `vertex_size` | `size_t` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_box_sizes ( uint32_t tiles , size_t vertex_size )
```

**Native result:** `sshape_sizes_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_box_sizes(tiles := input_tiles; vertex_size := input_vertex_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:541](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L541)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb138bfb06eac307"></a>
## `sshape_build_box`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `sshape_state_t *` | Параметр исходного C-объявления. |
| `params` | `const sshape_box_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL void sshape_build_box ( sshape_state_t * state , const sshape_box_t * params )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_build_box(state := input_state; params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:531](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L531)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f3dfa252e28cfa1"></a>
## `sshape_build_cylinder`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `sshape_state_t *` | Параметр исходного C-объявления. |
| `params` | `const sshape_cylinder_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL void sshape_build_cylinder ( sshape_state_t * state , const sshape_cylinder_t * params )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_build_cylinder(state := input_state; params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:533](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L533)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88f769846cb783ff"></a>
## `sshape_build_plane`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `sshape_state_t *` | Параметр исходного C-объявления. |
| `params` | `const sshape_plane_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL void sshape_build_plane ( sshape_state_t * state , const sshape_plane_t * params )
```

function построения фигур

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_build_plane(state := input_state; params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:529](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L529) · [sokol_shape.h:530](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L530)


<a id="method-capi_d7ef51bc1e0c4333"></a>
## `sshape_build_sphere`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `sshape_state_t *` | Параметр исходного C-объявления. |
| `params` | `const sshape_sphere_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL void sshape_build_sphere ( sshape_state_t * state , const sshape_sphere_t * params )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_build_sphere(state := input_state; params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:532](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L532)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b5ece30fe812487b"></a>
## `sshape_build_torus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `sshape_state_t *` | Параметр исходного C-объявления. |
| `params` | `const sshape_torus_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL void sshape_build_torus ( sshape_state_t * state , const sshape_torus_t * params )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_build_torus(state := input_state; params := input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:534](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L534)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b86514e8d10be983"></a>
## `sshape_color_3b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_3b ( uint8_t r , uint8_t g , uint8_t b )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_color_3b(r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:560](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L560)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ae104dc3333aff7"></a>
## `sshape_color_3f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_3f ( float r , float g , float b )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_color_3f(r := input_r; g := input_g; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:558](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L558)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc5b69f5e5efd334"></a>
## `sshape_color_4b`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `uint8_t` | Параметр исходного C-объявления. |
| `g` | `uint8_t` | Параметр исходного C-объявления. |
| `b` | `uint8_t` | Параметр исходного C-объявления. |
| `a` | `uint8_t` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_color_4b(r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:559](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L559)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e44a5a10b236f44b"></a>
## `sshape_color_4f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `float` | Параметр исходного C-объявления. |
| `g` | `float` | Параметр исходного C-объявления. |
| `b` | `float` | Параметр исходного C-объявления. |
| `a` | `float` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL uint32_t sshape_color_4f ( float r , float g , float b , float a )
```

вспомогательные function для создания упакованного значения цвета из чисел с плавающей запятой или byte

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_color_4f(r := input_r; g := input_g; b := input_b; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:556](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L556) · [sokol_shape.h:557](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L557)


<a id="method-capi_20d4510bb5648212"></a>
## `sshape_color_vertex_attr_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const sshape_state_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_color_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_color_vertex_attr_state(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L554)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_57840825797312bf"></a>
## `sshape_cylinder_sizes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `slices` | `uint32_t` | Параметр исходного C-объявления. |
| `stacks` | `uint32_t` | Параметр исходного C-объявления. |
| `vertex_size` | `size_t` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_cylinder_sizes ( uint32_t slices , uint32_t stacks , size_t vertex_size )
```

**Native result:** `sshape_sizes_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_cylinder_sizes(slices := input_slices; stacks := input_stacks; vertex_size := input_vertex_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:543](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L543)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8fe70b4048cad60"></a>
## `sshape_element_range`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const sshape_state_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sshape_element_range_t sshape_element_range ( const sshape_state_t * state )
```

извлечь структуры desc sokol-gfx и диапазоны примитивов из состояния сборки

**Native result:** `sshape_element_range_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_element_range(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L546) · [sokol_shape.h:547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L547)


<a id="method-capi_10ddf5641d41d16f"></a>
## `sshape_index_buffer_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const sshape_state_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_index_buffer_desc ( const sshape_state_t * state )
```

**Native result:** `sg_buffer_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_index_buffer_desc(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L549)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33b57831e88b8c83"></a>
## `sshape_mat4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `const float [ 16 ]` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4 ( const float m [ 16 ] )
```

function адаптера для заполнения матричной структуры из универсального float[16] array

**Native result:** `sshape_mat4_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_mat4(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:562](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L562) · [sokol_shape.h:563](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L563)


<a id="method-capi_06a982e736453aa7"></a>
## `sshape_mat4_transpose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `const float [ 16 ]` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4_transpose ( const float m [ 16 ] )
```

**Native result:** `sshape_mat4_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_mat4_transpose(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:564](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L564)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_407b8db760dc964e"></a>
## `sshape_normal_vertex_attr_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const sshape_state_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_normal_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_normal_vertex_attr_state(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L552)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54817bff2d3a6f29"></a>
## `sshape_plane_sizes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tiles` | `uint32_t` | Параметр исходного C-объявления. |
| `vertex_size` | `size_t` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_plane_sizes ( uint32_t tiles , size_t vertex_size )
```

запросить требуемые размеры buffer vertex и index в byte

**Native result:** `sshape_sizes_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_plane_sizes(tiles := input_tiles; vertex_size := input_vertex_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:539](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L539) · [sokol_shape.h:540](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L540)


<a id="method-capi_861820bd17512a5b"></a>
## `sshape_position_vertex_attr_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const sshape_state_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_position_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_position_vertex_attr_state(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L551)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2a9c9a18b8afa52"></a>
## `sshape_sphere_sizes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `slices` | `uint32_t` | Параметр исходного C-объявления. |
| `stacks` | `uint32_t` | Параметр исходного C-объявления. |
| `vertex_size` | `size_t` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_sphere_sizes ( uint32_t slices , uint32_t stacks , size_t vertex_size )
```

**Native result:** `sshape_sizes_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_sphere_sizes(slices := input_slices; stacks := input_stacks; vertex_size := input_vertex_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:542](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L542)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02bef11f0222fa28"></a>
## `sshape_texcoord_vertex_attr_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const sshape_state_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_texcoord_vertex_attr_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_attr_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_texcoord_vertex_attr_state(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L553)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5499efa6c64e373b"></a>
## `sshape_torus_sizes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sides` | `uint32_t` | Параметр исходного C-объявления. |
| `rings` | `uint32_t` | Параметр исходного C-объявления. |
| `vertex_size` | `size_t` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_torus_sizes ( uint32_t sides , uint32_t rings , size_t vertex_size )
```

**Native result:** `sshape_sizes_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_torus_sizes(sides := input_sides; rings := input_rings; vertex_size := input_vertex_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:544](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L544)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a106733f86649417"></a>
## `sshape_vertex_buffer_desc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const sshape_state_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_vertex_buffer_desc ( const sshape_state_t * state )
```

**Native result:** `sg_buffer_desc`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_vertex_buffer_desc(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:548](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L548)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_021e4618d078fe8c"></a>
## `sshape_vertex_buffer_layout_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `const sshape_state_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL sg_vertex_buffer_layout_state sshape_vertex_buffer_layout_state ( const sshape_state_t * state )
```

**Native result:** `sg_vertex_buffer_layout_state`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_vertex_buffer_layout_state(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L550)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a85b158b48f1748e"></a>
## `sshape_vertex_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `components` | `const sshape_optional_components_t *` | Параметр исходного C-объявления. |

```c
SOKOL_SHAPE_API_DECL size_t sshape_vertex_size ( const sshape_optional_components_t * components )
```

вычислить размер vertex с учетом необязательных компонентов

**Native result:** `size_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\sshape_vertex_size(components := input_components)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_shape.h:536](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L536) · [sokol_shape.h:537](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L537)


<a id="method-capi_92a4a1aa930f5163"></a>
## `stm_diff`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `new_ticks` | `uint64_t` | Параметр исходного C-объявления. |
| `old_ticks` | `uint64_t` | Параметр исходного C-объявления. |

```c
SOKOL_TIME_API_DECL uint64_t stm_diff ( uint64_t new_ticks , uint64_t old_ticks )
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\stm_diff(new_ticks := input_new_ticks; old_ticks := input_old_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_time.h:130](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_766ba63b960c2ded"></a>
## `stm_laptime`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `last_time` | `uint64_t *` | Параметр исходного C-объявления. |

```c
SOKOL_TIME_API_DECL uint64_t stm_laptime ( uint64_t * last_time )
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\stm_laptime(last_time := input_last_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_time.h:132](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eccd8e7cba61f777"></a>
## `stm_ms`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ticks` | `uint64_t` | Параметр исходного C-объявления. |

```c
SOKOL_TIME_API_DECL double stm_ms ( uint64_t ticks )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
image\gpu\sokol\stm_ms(ticks := input_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_time.h:135](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8173e9ca0ee1262"></a>
## `stm_now`

### Аргументы

Без аргументов.

```c
SOKOL_TIME_API_DECL uint64_t stm_now ( void )
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\stm_now()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_time.h:129](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a4884222a1a3e19"></a>
## `stm_ns`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ticks` | `uint64_t` | Параметр исходного C-объявления. |

```c
SOKOL_TIME_API_DECL double stm_ns ( uint64_t ticks )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
image\gpu\sokol\stm_ns(ticks := input_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_time.h:137](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9f09852af8c33a50"></a>
## `stm_round_to_common_refresh_rate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `frame_ticks` | `uint64_t` | Параметр исходного C-объявления. |

```c
SOKOL_TIME_API_DECL uint64_t stm_round_to_common_refresh_rate ( uint64_t frame_ticks )
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\stm_round_to_common_refresh_rate(frame_ticks := input_frame_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_time.h:133](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L133)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73339a629a394836"></a>
## `stm_sec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ticks` | `uint64_t` | Параметр исходного C-объявления. |

```c
SOKOL_TIME_API_DECL double stm_sec ( uint64_t ticks )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
image\gpu\sokol\stm_sec(ticks := input_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_time.h:134](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b78c514d2e08d6aa"></a>
## `stm_setup`

### Аргументы

Без аргументов.

```c
SOKOL_TIME_API_DECL void stm_setup ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\gpu\sokol\stm_setup()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sokol_time.h:128](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa3bf4e26801c1a4"></a>
## `stm_since`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `start_ticks` | `uint64_t` | Параметр исходного C-объявления. |

```c
SOKOL_TIME_API_DECL uint64_t stm_since ( uint64_t start_ticks )
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
image\gpu\sokol\stm_since(start_ticks := input_start_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_time.h:131](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e89aa00c0473c88d"></a>
## `stm_us`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ticks` | `uint64_t` | Параметр исходного C-объявления. |

```c
SOKOL_TIME_API_DECL double stm_us ( uint64_t ticks )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
image\gpu\sokol\stm_us(ticks := input_ticks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sokol_time.h:136](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
