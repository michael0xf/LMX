# Захват изображений

Захват изображений — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `image\capture`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Содержание

- [Получение кадров](#purpose-capture)
- [Камеры и режимы](#purpose-devices)

<a id="purpose-capture"></a>
## Получение кадров

- [`image\capture\SDL_AcquireCameraFrame`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4632)
- [`image\capture\SDL_ReleaseCameraFrame`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5745) — Освободить видеокадр, полученный с камеры.

<a id="purpose-devices"></a>
## Камеры и режимы

- [`image\capture\SDL_CloseCamera`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4750) — Завершить обработку камеры и закрыть её устройство.
- [`image\capture\SDL_GetCameraDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5057) — Получить имя встроенного драйвера камеры.
- [`image\capture\SDL_GetCameraFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5058) — Получить параметры изображений, выдаваемых камерой.
- [`image\capture\SDL_GetCameraID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5059) — Получить идентификатор экземпляра открытой камеры.
- [`image\capture\SDL_GetCameraName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5060) — Получить читаемое имя камеры.
- [`image\capture\SDL_GetCameraPermissionState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5061) — Проверить, разрешил ли пользователь доступ к камере.
- [`image\capture\SDL_GetCameraPosition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5062) — Получить расположение камеры относительно устройства.
- [`image\capture\SDL_GetCameraProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5063) — Получить свойства открытой камеры.
- [`image\capture\SDL_GetCameraSupportedFormats`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5064) — Получить список форматов и размеров, поддерживаемых камерой.
- [`image\capture\SDL_GetCameras`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5065) — Получить список подключённых камер.
- [`image\capture\SDL_GetCurrentCameraDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5074) — Получить имя текущего драйвера камеры.
- [`image\capture\SDL_GetNumCameraDrivers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5234) — Получить число встроенных драйверов камеры.
- [`image\capture\SDL_OpenCamera`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5647) — Открыть устройство видеозахвата — камеру.

[Все группы операторов](../operators.ru.md)
