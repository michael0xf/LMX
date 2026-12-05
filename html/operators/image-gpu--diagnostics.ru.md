# Диагностика и сведения о реализации

Диагностика и сведения о реализации — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L62738) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\InsertGPUDebugLabel`](../../docs/core_catalog/bindings/image.lm2#L26961) — Вставить произвольную текстовую метку в поток команд командного буфера.
- [`image\gpu\PopGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L26918) — Завершить последнюю открытую отладочную группу.
- [`image\gpu\PushGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L26950) — Начать отладочную группу с произвольным именем.
- [`image\gpu\glAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L30317)
- [`image\gpu\glDeleteAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L8786)
- [`image\gpu\glGenAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L3415)
- [`image\gpu\glGetObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L18751)
- [`image\gpu\glGetObjectLabelEXT`](../../docs/core_catalog/bindings/image.lm2#L18826)
- [`image\gpu\glGetObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L18756)
- [`image\gpu\glGetObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L7480)
- [`image\gpu\glGetObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L7485)
- [`image\gpu\glInsertEventMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L4650)
- [`image\gpu\glIsAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L30322)
- [`image\gpu\glLabelObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L18709)
- [`image\gpu\glObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L18457)
- [`image\gpu\glObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L18462)
- [`image\gpu\glObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L7425)
- [`image\gpu\glObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L7430)
- [`image\gpu\glPopDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L24797)
- [`image\gpu\glPopDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L24802)
- [`image\gpu\glPopGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L24807)
- [`image\gpu\glPushDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L18488)
- [`image\gpu\glPushDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L18493)
- [`image\gpu\glPushGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L4655)
- [`image\gpu\glStringMarkerGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L4639)
- [`image\gpu\sg_pop_debug_group`](../../docs/core_catalog/bindings/image.lm2#L64447)
- [`image\gpu\sg_push_debug_group`](../../docs/core_catalog/bindings/image.lm2#L65615)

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

- [`image\gpu\RenderDebugText`](../../docs/core_catalog/bindings/image.lm2#L7295) — Вывести отладочный текст через SDL_Renderer.
- [`image\gpu\RenderDebugTextFormat`](../../docs/core_catalog/bindings/image.lm2#L7310) — Вывести отладочный текст через SDL_Renderer.
- [`image\gpu\glDebugMessageCallback`](../../docs/core_catalog/bindings/image.lm2#L5935)
- [`image\gpu\glDebugMessageCallbackAMD`](../../docs/core_catalog/bindings/image.lm2#L5940)
- [`image\gpu\glDebugMessageCallbackARB`](../../docs/core_catalog/bindings/image.lm2#L5945)
- [`image\gpu\glDebugMessageCallbackKHR`](../../docs/core_catalog/bindings/image.lm2#L5950)
- [`image\gpu\glDebugMessageControl`](../../docs/core_catalog/bindings/image.lm2#L22904)
- [`image\gpu\glDebugMessageControlARB`](../../docs/core_catalog/bindings/image.lm2#L22909)
- [`image\gpu\glDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L22914)
- [`image\gpu\glDebugMessageEnableAMD`](../../docs/core_catalog/bindings/image.lm2#L18930)
- [`image\gpu\glDebugMessageInsert`](../../docs/core_catalog/bindings/image.lm2#L24264)
- [`image\gpu\glDebugMessageInsertAMD`](../../docs/core_catalog/bindings/image.lm2#L22674)
- [`image\gpu\glDebugMessageInsertARB`](../../docs/core_catalog/bindings/image.lm2#L24269)
- [`image\gpu\glDebugMessageInsertKHR`](../../docs/core_catalog/bindings/image.lm2#L24274)
- [`image\gpu\glGetDebugMessageLog`](../../docs/core_catalog/bindings/image.lm2#L12060)
- [`image\gpu\glGetDebugMessageLogAMD`](../../docs/core_catalog/bindings/image.lm2#L12008)
- [`image\gpu\glGetDebugMessageLogARB`](../../docs/core_catalog/bindings/image.lm2#L12065)
- [`image\gpu\glGetDebugMessageLogKHR`](../../docs/core_catalog/bindings/image.lm2#L12070)
- [`image\gpu\glGetError`](../../docs/core_catalog/bindings/image.lm2#L24727)
- [`image\gpu\sgl_context_error`](../../docs/core_catalog/bindings/image.lm2#L64855)
- [`image\gpu\sgl_error`](../../docs/core_catalog/bindings/image.lm2#L64582)
- [`image\gpu\slog_func`](../../docs/core_catalog/bindings/image.lm2#L63978)

<a id="family-diagnostics-capabilities"></a>
### Драйверы и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `name`, `index` | Запрашиваемая строка возможностей/драйвера и её индекс. |
| `driverControl`, `driverControls`, `num`, `size` | Идентификатор настройки драйвера либо выходной список, его ёмкость и количество. |
| `driverControlString`, `bufSize`, `length` | Буфер описания настройки, его ёмкость и фактическая длина строки. |

- [`image\gpu\GetGPUDriver`](../../docs/core_catalog/bindings/image.lm2#L3298) — Получить имя встроенного драйвера GPU.
- [`image\gpu\GetNumGPUDrivers`](../../docs/core_catalog/bindings/image.lm2#L32737) — Получить число драйверов GPU, включённых в SDL.
- [`image\gpu\GetNumRenderDrivers`](../../docs/core_catalog/bindings/image.lm2#L32739) — Получить число драйверов двумерной отрисовки, доступных для текущего дисплея.
- [`image\gpu\GetRenderDriver`](../../docs/core_catalog/bindings/image.lm2#L3303) — Получить имя встроенного драйвера двумерного рендеринга.
- [`image\gpu\glDisableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L29612)
- [`image\gpu\glEnableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L29617)
- [`image\gpu\glGetDriverControlStringQCOM`](../../docs/core_catalog/bindings/image.lm2#L12097)
- [`image\gpu\glGetDriverControlsQCOM`](../../docs/core_catalog/bindings/image.lm2#L7401)
- [`image\gpu\glGetString`](../../docs/core_catalog/bindings/image.lm2#L30603)
- [`image\gpu\glGetStringi`](../../docs/core_catalog/bindings/image.lm2#L30624)

<a id="family-diagnostics-names"></a>
### Имена графических ресурсов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `buffer`, `text` | Устройство SDL, его буфер и отладочное имя, присваиваемое этому буферу. |

- [`image\gpu\SetGPUBufferName`](../../docs/core_catalog/bindings/image.lm2#L27272) — Задать произвольную строковую метку буфера.

<a id="family-diagnostics-valid"></a>
### Состояние подсистемы

**Аргументы**

Аргументов нет: sg_isvalid проверяет, подготовлена ли текущая графическая подсистема Sokol.

- [`image\gpu\sg_isvalid`](../../docs/core_catalog/bindings/image.lm2#L64422)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
