# Захват изображений

Захват изображений — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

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

- `image\capture\SDL_AcquireCameraFrame` — Получить доступный кадр камеры и его временную метку.
- `image\capture\SDL_ReleaseCameraFrame` — Освободить видеокадр, полученный с камеры.

<a id="purpose-devices"></a>
## Камеры и режимы

Сначала перечислите камеры и поддерживаемые форматы, затем откройте выбранную камеру. После разрешения доступа получайте кадры; завершив захват, закройте устройство.

- `image\capture\SDL_CloseCamera` — Завершить обработку камеры и закрыть её устройство.
- `image\capture\SDL_GetCameraDriver` — Получить имя встроенного драйвера камеры.
- `image\capture\SDL_GetCameraFormat` — Получить параметры изображений, выдаваемых камерой.
- `image\capture\SDL_GetCameraID` — Получить идентификатор экземпляра открытой камеры.
- `image\capture\SDL_GetCameraName` — Получить читаемое имя камеры.
- `image\capture\SDL_GetCameraPermissionState` — Проверить, разрешил ли пользователь доступ к камере.
- `image\capture\SDL_GetCameraPosition` — Получить расположение камеры относительно устройства.
- `image\capture\SDL_GetCameraProperties` — Получить свойства открытой камеры.
- `image\capture\SDL_GetCameraSupportedFormats` — Получить список форматов и размеров, поддерживаемых камерой.
- `image\capture\SDL_GetCameras` — Получить список подключённых камер.
- `image\capture\SDL_GetCurrentCameraDriver` — Получить имя текущего драйвера камеры.
- `image\capture\SDL_GetNumCameraDrivers` — Получить число встроенных драйверов камеры.
- `image\capture\SDL_OpenCamera` — Открыть устройство видеозахвата — камеру.

[Все группы операторов](../operators.ru.md)
