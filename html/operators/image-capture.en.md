# Image capture

Image capture — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\capture`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L1328) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Contents

- [Frame acquisition](#purpose-capture)
- [Cameras and modes](#purpose-devices)

<a id="purpose-capture"></a>
## Frame acquisition

A captured frame is borrowed from the camera. Process it and return it with SDL_ReleaseCameraFrame; its timestamp can synchronize it with other data streams.

For one frame, acquire it with SDL_AcquireCameraFrame, inspect the pixels and return that same frame with SDL_ReleaseCameraFrame. Acquire the next frame separately.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `camera` | Open camera. Release an acquired frame back to the same camera. |
| `timestampNS` | Output frame timestamp in nanoseconds. |
| `frame` | Frame surface obtained through AcquireCameraFrame. |

- [`image\capture\AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1430)

  Acquire a frame.

  **Result:** a new frame of video on success, NULL if none is currently
  available.

  **Call shape [`SDL_AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1430):**

  ```lm2
  image\capture\sdl\AcquireCameraFrame(input_camera input_timestampNS)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L443) · [SDL_camera.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bcd0b3f8791c65b).

- [`image\capture\ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1416)

  Release a frame of video acquired from a camera.

  **Call shape [`SDL_ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1416):**

  ```lm2
  image\capture\sdl\ReleaseCameraFrame(input_camera input_frame)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L486) · [SDL_camera.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69de6077883963b4).

<a id="purpose-devices"></a>
## Cameras and modes

Enumerate cameras and supported formats, then open the chosen camera. Once access is permitted, acquire frames; close the device when capture is complete.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `instance_id`, `camera` | Discovered camera ID or an open camera. |
| `spec` | Requested mode when opening, or output description of the selected mode. |
| `count` | Storage for the number of discovered devices or modes. |
| `index` | Driver index in the enumerated list. |

- [`image\capture\CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L1496)

  Use this function to shut down camera processing and close the camera device.

  **Call shape [`SDL_CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L1496):**

  ```lm2
  image\capture\sdl\CloseCamera(input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L514) · [SDL_camera.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30b61ed041e7f448).

- [`image\capture\GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1361)

  Use this function to get the name of a built in camera driver.

  **Result:** the name of the camera driver at the requested index, or NULL if
  an invalid index was specified.

  **Call shape [`SDL_GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1361):**

  ```lm2
  image\capture\sdl\GetCameraDriver(input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L177) · [SDL_camera.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bfea0071e53dcef).

- [`image\capture\GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L1404)

  Get the spec that a camera is using when generating images.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L1404):**

  ```lm2
  image\capture\sdl\GetCameraFormat(input_camera input_spec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L417) · [SDL_camera.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34a04da49b26cb75).

- [`image\capture\GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L1464)

  Get the instance ID of an opened camera.

  **Result:** the instance ID of the specified camera on success or 0 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L1464):**

  ```lm2
  image\capture\sdl\GetCameraID(input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L389) · [SDL_camera.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5342cdf96d03741).

- [`image\capture\GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L1349)

  Get the human-readable device name for a camera.

  **Result:** a human-readable device name or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L1349):**

  ```lm2
  image\capture\sdl\GetCameraName(input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L273) · [SDL_camera.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d69a0dd7bddd2857).

- [`image\capture\GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L1476)

  Query if camera access has been approved by the user.

  **Result:** an SDL_CameraPermissionState value indicating if access is
  granted, or `SDL_CAMERA_PERMISSION_STATE_PENDING` if the decision
  is still pending.

  **Call shape [`SDL_GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L1476):**

  ```lm2
  image\capture\sdl\GetCameraPermissionState(input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L354) · [SDL_camera.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f384d518dfc1d80f).

- [`image\capture\GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L1338)

  Get the position of the camera in relation to the system.

  **Result:** the position of the camera on the system hardware.

  **Call shape [`SDL_GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L1338):**

  ```lm2
  image\capture\sdl\GetCameraPosition(input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L288) · [SDL_camera.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31594885ba8bebe8).

- [`image\capture\GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L1487)

  Get the properties associated with an opened camera.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L1487):**

  ```lm2
  image\capture\sdl\GetCameraProperties(input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L404) · [SDL_camera.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c36804611d811084).

- [`image\capture\GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L1390)

  Get the list of native formats/sizes a camera supports.

  **Result:** a NULL terminated array of pointers to SDL_CameraSpec or NULL on
  failure; call SDL_GetError() for more information. This is a
  single allocation that should be freed with SDL_free() when it is
  no longer needed.

  **Call shape [`SDL_GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L1390):**

  ```lm2
  image\capture\sdl\GetCameraSupportedFormats(input_instance_id input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L234) · [SDL_camera.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8978671d92507780).

- [`image\capture\GetCameras`](../../docs/core_catalog/bindings/image.lm2#L1509)

  Get a list of currently connected camera devices.

  **Result:** a 0 terminated array of camera instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetCameras`](../../docs/core_catalog/bindings/image.lm2#L1509):**

  ```lm2
  image\capture\sdl\GetCameras(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L217) · [SDL_camera.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee89de84fe64548e).

- [`image\capture\GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1441)

  Get the name of the current camera driver.

  **Result:** the name of the current camera driver or NULL if no driver has
  been initialized.

  **Call shape [`SDL_GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1441):**

  ```lm2
  image\capture\sdl\GetCurrentCameraDriver()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_camera.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L201) · [SDL_camera.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f96e13cd3f95bdc).

- [`image\capture\GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L1451)

  Use this function to get the number of built-in camera drivers.

  **Result:** the number of built-in camera drivers.

  **Call shape [`SDL_GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L1451):**

  ```lm2
  image\capture\sdl\GetNumCameraDrivers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_camera.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L154) · [SDL_camera.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f15ddd576f7c122).

- [`image\capture\OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L1375)

  Open a video recording device (a "camera").

  **Result:** an SDL_Camera object or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L1375):**

  ```lm2
  image\capture\sdl\OpenCamera(input_instance_id input_spec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_camera.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L307) · [SDL_camera.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba6d0446f4450605).

[All operator groups](../operators.en.md)
