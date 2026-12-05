# Диагностика и сведения о реализации

Диагностика и сведения о реализации — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `identifier`, `object`, `name`, `ptr`, `id` | Вид/идентификатор объекта, адрес sync или номер группы сообщений. |
| `label`, `message`, `marker`, `string`, `text`, `length`, `len`, `bufSize` | Текст метки/сообщения и длина; при чтении bufSize ограничивает выходной буфер, length возвращает фактическую длину. |
| `source`, `type`, `range`, `command_buffer` | Источник/вид сообщения, область именованных объектов либо командный буфер, в который вставляется метка. |

- [`image\gpu\SDL_InsertGPUDebugLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51269) — Вставить произвольную текстовую метку в поток команд командного буфера.
- [`image\gpu\SDL_PopGPUDebugGroup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52355) — Завершить последнюю открытую отладочную группу.
- [`image\gpu\SDL_PushGPUDebugGroup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52427) — Начать отладочную группу с произвольным именем.
- [`image\gpu\glAsyncMarkerSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61428)
- [`image\gpu\glDeleteAsyncMarkersSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67685)
- [`image\gpu\glGenAsyncMarkersSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72159)
- [`image\gpu\glGetObjectLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75630)
- [`image\gpu\glGetObjectLabelEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75646)
- [`image\gpu\glGetObjectLabelKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75662)
- [`image\gpu\glGetObjectPtrLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75721)
- [`image\gpu\glGetObjectPtrLabelKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75736)
- [`image\gpu\glInsertEventMarkerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80432)
- [`image\gpu\glIsAsyncMarkerSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80609)
- [`image\gpu\glLabelObjectEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81326)
- [`image\gpu\glObjectLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86830)
- [`image\gpu\glObjectLabelKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86845)
- [`image\gpu\glObjectPtrLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86860)
- [`image\gpu\glObjectPtrLabelKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86874)
- [`image\gpu\glPopDebugGroup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88092)
- [`image\gpu\glPopDebugGroupKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88103)
- [`image\gpu\glPopGroupMarkerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88114)
- [`image\gpu\glPushDebugGroup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91217)
- [`image\gpu\glPushDebugGroupKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91232)
- [`image\gpu\glPushGroupMarkerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91247)
- [`image\gpu\glStringMarkerGREMEDY`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94661)
- [`image\gpu\sg_pop_debug_group`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6902)
- [`image\gpu\sg_push_debug_group`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6913)

<a id="family-diagnostics-messages"></a>
### Получение и управление сообщениями

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `callback`, `userParam`, `user_data`, `ctx` | Обработчик сообщения и его пользовательские данные/контекст. Данные сохраняются до отключения обработчика. |
| `source`, `sources`, `type`, `types`, `severity`, `severities`, `category`, `categories`, `id`, `ids`, `count`, `enabled` | Фильтры источника, вида, важности и номера сообщения; enabled включает выбранные сообщения, count задаёт число записей. |
| `message`, `messageLog`, `buf`, `bufSize`, `length`, `lengths` | Текст сообщения или буфер журнала, ёмкость в байтах и длины возвращённых сообщений. |
| `renderer`, `str`, `x`, `y` | Renderer, текст и экранные координаты для отладочной печати. |
| `fmt`, `varargs`, `filename`, `line_nr`, `tag`, `log_item`, `log_level` | Формат и аргументы сообщения, файл/строка, подсистема и код/уровень записи журнала. |

- [`image\gpu\SDL_RenderDebugText`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53245) — Вывести отладочный текст через SDL_Renderer.
- [`image\gpu\SDL_RenderDebugTextFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53260) — Вывести отладочный текст через SDL_Renderer.
- [`image\gpu\glDebugMessageCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67437)
- [`image\gpu\glDebugMessageCallbackAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67450)
- [`image\gpu\glDebugMessageCallbackARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67463)
- [`image\gpu\glDebugMessageCallbackKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67476)
- [`image\gpu\glDebugMessageControl`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67489)
- [`image\gpu\glDebugMessageControlARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67506)
- [`image\gpu\glDebugMessageControlKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67523)
- [`image\gpu\glDebugMessageEnableAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67540)
- [`image\gpu\glDebugMessageInsert`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67556)
- [`image\gpu\glDebugMessageInsertAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67573)
- [`image\gpu\glDebugMessageInsertARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67589)
- [`image\gpu\glDebugMessageInsertKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67606)
- [`image\gpu\glGetDebugMessageLog`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73596)
- [`image\gpu\glGetDebugMessageLogAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73615)
- [`image\gpu\glGetDebugMessageLogARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73633)
- [`image\gpu\glGetDebugMessageLogKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73652)
- [`image\gpu\glGetError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73768)
- [`image\gpu\sgl_context_error`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7965)
- [`image\gpu\sgl_error`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8104)
- [`image\gpu\slog_func`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9048)

<a id="family-diagnostics-capabilities"></a>
### Драйверы и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `name`, `index` | Запрашиваемая строка возможностей/драйвера и её индекс. |
| `driverControl`, `driverControls`, `num`, `size` | Идентификатор настройки драйвера либо выходной список, его ёмкость и количество. |
| `driverControlString`, `bufSize`, `length` | Буфер описания настройки, его ёмкость и фактическая длина строки. |

- [`image\gpu\SDL_GetGPUDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47335) — Получить имя встроенного драйвера GPU.
- [`image\gpu\SDL_GetNumGPUDrivers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41713) — Получить число драйверов GPU, включённых в SDL.
- [`image\gpu\SDL_GetNumRenderDrivers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41725) — Получить число драйверов двумерной отрисовки, доступных для текущего дисплея.
- [`image\gpu\SDL_GetRenderDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49377) — Получить имя встроенного драйвера двумерного рендеринга.
- [`image\gpu\glDisableDriverControlQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68554)
- [`image\gpu\glEnableDriverControlQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69906)
- [`image\gpu\glGetDriverControlStringQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73739)
- [`image\gpu\glGetDriverControlsQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73754)
- [`image\gpu\glGetString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77406)
- [`image\gpu\glGetStringi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77418)

<a id="family-diagnostics-names"></a>
### Имена графических ресурсов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `buffer`, `text` | Устройство SDL, его буфер и отладочное имя, присваиваемое этому буферу. |

- [`image\gpu\SDL_SetGPUBufferName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54357) — Задать произвольную строковую метку буфера.

<a id="family-diagnostics-valid"></a>
### Состояние подсистемы

**Аргументы**

Аргументов нет: sg_isvalid проверяет, подготовлена ли текущая графическая подсистема Sokol.

- [`image\gpu\sg_isvalid`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6673)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
