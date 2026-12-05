# Захват изображений

Захват изображений — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\capture`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Получение кадров](#purpose-capture)
- [Камеры и режимы](#purpose-devices)

<a id="purpose-capture"></a>
## Получение кадров

Полученный кадр предоставляется камерой во временное пользование. Обработайте его и верните через SDL_ReleaseCameraFrame; время получения кадра можно использовать для синхронизации с другими потоками данных.

Например, для обработки одного кадра получите его через SDL_AcquireCameraFrame, прочитайте пиксели и верните тот же кадр через SDL_ReleaseCameraFrame. Следующий кадр получают отдельным вызовом.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `camera` | Открытая камера. Полученный от неё кадр возвращается той же камере после использования. |
| `timestampNS` | Выходная временная метка кадра в наносекундах. |
| `frame` | Поверхность кадра, полученная через AcquireCameraFrame. |

- [`image\capture\SDL_AcquireCameraFrame`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43347) — Получить доступный кадр камеры и его временную метку.
- [`image\capture\SDL_ReleaseCameraFrame`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52933) — Освободить видеокадр, полученный с камеры.

<a id="purpose-devices"></a>
## Камеры и режимы

Сначала перечислите камеры и поддерживаемые форматы, затем откройте выбранную камеру. После разрешения доступа получайте кадры; завершив захват, закройте устройство.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `instance_id`, `camera` | Идентификатор найденной камеры или уже открытая камера. |
| `spec` | Желаемый режим при открытии или выходное описание фактически выбранного режима. |
| `count` | Место для количества найденных устройств или режимов. |
| `index` | Индекс драйвера в перечисляемом списке. |

- [`image\capture\SDL_CloseCamera`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44201) — Завершить обработку камеры и закрыть её устройство.
- [`image\capture\SDL_GetCameraDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46700) — Получить имя встроенного драйвера камеры.
- [`image\capture\SDL_GetCameraFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46712) — Получить параметры изображений, выдаваемых камерой.
- [`image\capture\SDL_GetCameraID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46725) — Получить идентификатор экземпляра открытой камеры.
- [`image\capture\SDL_GetCameraName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46737) — Получить читаемое имя камеры.
- [`image\capture\SDL_GetCameraPermissionState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46749) — Проверить, разрешил ли пользователь доступ к камере.
- [`image\capture\SDL_GetCameraPosition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46761) — Получить расположение камеры относительно устройства.
- [`image\capture\SDL_GetCameraProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46773) — Получить свойства открытой камеры.
- [`image\capture\SDL_GetCameraSupportedFormats`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46785) — Получить список форматов и размеров, поддерживаемых камерой.
- [`image\capture\SDL_GetCameras`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46798) — Получить список подключённых камер.
- [`image\capture\SDL_GetCurrentCameraDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46874) — Получить имя текущего драйвера камеры.
- [`image\capture\SDL_GetNumCameraDrivers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41707) — Получить число встроенных драйверов камеры.
- [`image\capture\SDL_OpenCamera`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52079) — Открыть устройство видеозахвата — камеру.

[Все группы операторов](../operators.ru.md)
