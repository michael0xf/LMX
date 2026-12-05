# Диагностика и сведения о реализации

Диагностика и сведения о реализации — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-diagnostics"></a>
## Диагностика и сведения о реализации

Сведения о драйвере и доступных возможностях помогают выбрать параметры работы. Метки и группы отладки связывают сообщения GPU с конкретными объектами и этапами кадра; callback получает сообщения диагностики.

Например, дайте буферу понятную метку и обрамите построение кадра группой отладки. Сообщение драйвера тогда можно сопоставить с именованным ресурсом и этапом работы.

<a id="family-diagnostics-markers"></a>
### Метки объектов и группы сообщений

- `image\gpu\SDL_InsertGPUDebugLabel` — Вставить произвольную текстовую метку в поток команд командного буфера.
- `image\gpu\SDL_PopGPUDebugGroup` — Завершить последнюю открытую отладочную группу.
- `image\gpu\SDL_PushGPUDebugGroup` — Начать отладочную группу с произвольным именем.
- `image\gpu\glAsyncMarkerSGIX`
- `image\gpu\glDeleteAsyncMarkersSGIX`
- `image\gpu\glGenAsyncMarkersSGIX`
- `image\gpu\glGetObjectLabel`
- `image\gpu\glGetObjectLabelEXT`
- `image\gpu\glGetObjectLabelKHR`
- `image\gpu\glGetObjectPtrLabel`
- `image\gpu\glGetObjectPtrLabelKHR`
- `image\gpu\glInsertEventMarkerEXT`
- `image\gpu\glIsAsyncMarkerSGIX`
- `image\gpu\glLabelObjectEXT`
- `image\gpu\glObjectLabel`
- `image\gpu\glObjectLabelKHR`
- `image\gpu\glObjectPtrLabel`
- `image\gpu\glObjectPtrLabelKHR`
- `image\gpu\glPopDebugGroup`
- `image\gpu\glPopDebugGroupKHR`
- `image\gpu\glPopGroupMarkerEXT`
- `image\gpu\glPushDebugGroup`
- `image\gpu\glPushDebugGroupKHR`
- `image\gpu\glPushGroupMarkerEXT`
- `image\gpu\glStringMarkerGREMEDY`
- `image\gpu\sg_pop_debug_group`
- `image\gpu\sg_push_debug_group`

<a id="family-diagnostics-messages"></a>
### Получение и управление сообщениями

- `image\gpu\SDL_RenderDebugText` — Вывести отладочный текст через SDL_Renderer.
- `image\gpu\SDL_RenderDebugTextFormat` — Вывести отладочный текст через SDL_Renderer.
- `image\gpu\glDebugMessageCallback`
- `image\gpu\glDebugMessageCallbackAMD`
- `image\gpu\glDebugMessageCallbackARB`
- `image\gpu\glDebugMessageCallbackKHR`
- `image\gpu\glDebugMessageControl`
- `image\gpu\glDebugMessageControlARB`
- `image\gpu\glDebugMessageControlKHR`
- `image\gpu\glDebugMessageEnableAMD`
- `image\gpu\glDebugMessageInsert`
- `image\gpu\glDebugMessageInsertAMD`
- `image\gpu\glDebugMessageInsertARB`
- `image\gpu\glDebugMessageInsertKHR`
- `image\gpu\glGetDebugMessageLog`
- `image\gpu\glGetDebugMessageLogAMD`
- `image\gpu\glGetDebugMessageLogARB`
- `image\gpu\glGetDebugMessageLogKHR`
- `image\gpu\glGetError`
- `image\gpu\sgl_context_error`
- `image\gpu\sgl_error`
- `image\gpu\slog_func`

<a id="family-diagnostics-capabilities"></a>
### Драйверы и возможности

- `image\gpu\SDL_GetGPUDriver` — Получить имя встроенного драйвера GPU.
- `image\gpu\SDL_GetNumGPUDrivers` — Получить число драйверов GPU, включённых в SDL.
- `image\gpu\SDL_GetNumRenderDrivers` — Получить число драйверов двумерной отрисовки, доступных для текущего дисплея.
- `image\gpu\SDL_GetRenderDriver` — Получить имя встроенного драйвера двумерного рендеринга.
- `image\gpu\glDisableDriverControlQCOM`
- `image\gpu\glEnableDriverControlQCOM`
- `image\gpu\glGetDriverControlStringQCOM`
- `image\gpu\glGetDriverControlsQCOM`
- `image\gpu\glGetString`
- `image\gpu\glGetStringi`

<a id="family-diagnostics-names"></a>
### Имена графических ресурсов

- `image\gpu\SDL_SetGPUBufferName` — Задать произвольную строковую метку буфера.

<a id="family-diagnostics-valid"></a>
### Состояние подсистемы

- `image\gpu\sg_isvalid`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
