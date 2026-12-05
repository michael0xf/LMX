# Захват изображений

Захват изображений — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\capture`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L1790) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\capture\AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L2083) — Получить доступный кадр камеры и его временную метку.
- [`image\capture\ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L2097) — Освободить видеокадр, полученный с камеры.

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

- [`image\capture\CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L2084) — Завершить обработку камеры и закрыть её устройство.
- [`image\capture\GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L2085) — Получить имя встроенного драйвера камеры.
- [`image\capture\GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L2086) — Получить параметры изображений, выдаваемых камерой.
- [`image\capture\GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L2087) — Получить идентификатор экземпляра открытой камеры.
- [`image\capture\GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L2088) — Получить читаемое имя камеры.
- [`image\capture\GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L2089) — Проверить, разрешил ли пользователь доступ к камере.
- [`image\capture\GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L2090) — Получить расположение камеры относительно устройства.
- [`image\capture\GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L2091) — Получить свойства открытой камеры.
- [`image\capture\GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L2092) — Получить список форматов и размеров, поддерживаемых камерой.
- [`image\capture\GetCameras`](../../docs/core_catalog/bindings/image.lm2#L2093) — Получить список подключённых камер.
- [`image\capture\GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L2094) — Получить имя текущего драйвера камеры.
- [`image\capture\GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L2095) — Получить число встроенных драйверов камеры.
- [`image\capture\OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L2096) — Открыть устройство видеозахвата — камеру.

[Все группы операторов](../operators.ru.md)
