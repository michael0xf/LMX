# Захват изображений

Захват изображений — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\capture`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L1328) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\capture\AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1430)

  Acquire a frame.

  **Результат:** a new frame of video on success, NULL if none is currently
  available.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\AcquireCameraFrame(camera := input_camera; timestampNS := input_timestampNS)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L443) · [SDL_camera.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bcd0b3f8791c65b).

- [`image\capture\ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1416)

  Release a frame of video acquired from a camera.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\ReleaseCameraFrame(camera := input_camera; frame := input_frame)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L486) · [SDL_camera.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69de6077883963b4).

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

- [`image\capture\CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L1496)

  Use this function to shut down camera processing and close the camera device.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\CloseCamera(camera := input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L514) · [SDL_camera.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30b61ed041e7f448).

- [`image\capture\GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1361)

  Use this function to get the name of a built in camera driver.

  **Результат:** the name of the camera driver at the requested index, or NULL if
  an invalid index was specified.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\GetCameraDriver(index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L177) · [SDL_camera.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bfea0071e53dcef).

- [`image\capture\GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L1404)

  Get the spec that a camera is using when generating images.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\GetCameraFormat(camera := input_camera; spec := input_spec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L417) · [SDL_camera.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34a04da49b26cb75).

- [`image\capture\GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L1464)

  Get the instance ID of an opened camera.

  **Результат:** the instance ID of the specified camera on success or 0 on
  failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\GetCameraID(camera := input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L389) · [SDL_camera.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5342cdf96d03741).

- [`image\capture\GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L1349)

  Get the human-readable device name for a camera.

  **Результат:** a human-readable device name or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\GetCameraName(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L273) · [SDL_camera.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d69a0dd7bddd2857).

- [`image\capture\GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L1476)

  Query if camera access has been approved by the user.

  **Результат:** an SDL_CameraPermissionState value indicating if access is
  granted, or `SDL_CAMERA_PERMISSION_STATE_PENDING` if the decision
  is still pending.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\GetCameraPermissionState(camera := input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L354) · [SDL_camera.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f384d518dfc1d80f).

- [`image\capture\GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L1338)

  Get the position of the camera in relation to the system.

  **Результат:** the position of the camera on the system hardware.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\GetCameraPosition(instance_id := input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L288) · [SDL_camera.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31594885ba8bebe8).

- [`image\capture\GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L1487)

  Get the properties associated with an opened camera.

  **Результат:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\GetCameraProperties(camera := input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L404) · [SDL_camera.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c36804611d811084).

- [`image\capture\GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L1390)

  Get the list of native formats/sizes a camera supports.

  **Результат:** a NULL terminated array of pointers to SDL_CameraSpec or NULL on
  failure; call SDL_GetError() for more information. This is a
  single allocation that should be freed with SDL_free() when it is
  no longer needed.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\GetCameraSupportedFormats(instance_id := input_instance_id; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L234) · [SDL_camera.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8978671d92507780).

- [`image\capture\GetCameras`](../../docs/core_catalog/bindings/image.lm2#L1509)

  Get a list of currently connected camera devices.

  **Результат:** a 0 terminated array of camera instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\GetCameras(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L217) · [SDL_camera.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee89de84fe64548e).

- [`image\capture\GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1441)

  Get the name of the current camera driver.

  **Результат:** the name of the current camera driver or NULL if no driver has
  been initialized.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\GetCurrentCameraDriver()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_camera.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L201) · [SDL_camera.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f96e13cd3f95bdc).

- [`image\capture\GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L1451)

  Use this function to get the number of built-in camera drivers.

  **Результат:** the number of built-in camera drivers.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\GetNumCameraDrivers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_camera.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L154) · [SDL_camera.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f15ddd576f7c122).

- [`image\capture\OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L1375)

  Open a video recording device (a "camera").

  **Результат:** an SDL_Camera object or NULL on failure; call SDL_GetError() for
  more information.

  **Форма вызова:**

  ```lm2
  image\capture\sdl\OpenCamera(instance_id := input_instance_id; spec := input_spec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_camera.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L307) · [SDL_camera.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba6d0446f4450605).

[Все группы операторов](../operators.ru.md)
