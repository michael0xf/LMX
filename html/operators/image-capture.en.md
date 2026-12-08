# Image capture

Image capture — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\capture`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L1488) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\capture\AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1680)

  Acquire a frame.

  **Result:** a new frame of video on success, NULL if none is currently
  available.

  **Call shape [`SDL_AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1680):**

  ```lm2
  image\capture\sdl\AcquireCameraFrame(input_camera input_timestampNS)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1274)

  Source: [SDL_camera.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L443) · [SDL_camera.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bcd0b3f8791c65b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AcquireCameraFrame](https://wiki.libsdl.org/SDL3/SDL_AcquireCameraFrame) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1666)

  Release a frame of video acquired from a camera.

  **Call shape [`SDL_ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1666):**

  ```lm2
  image\capture\sdl\ReleaseCameraFrame(input_camera input_frame)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1321)

  Source: [SDL_camera.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L486) · [SDL_camera.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69de6077883963b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReleaseCameraFrame](https://wiki.libsdl.org/SDL3/SDL_ReleaseCameraFrame) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`image\capture\CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L1746)

  Use this function to shut down camera processing and close the camera device.

  **Call shape [`SDL_CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L1746):**

  ```lm2
  image\capture\sdl\CloseCamera(input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-663)

  Source: [SDL_camera.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L514) · [SDL_camera.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30b61ed041e7f448).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseCamera](https://wiki.libsdl.org/SDL3/SDL_CloseCamera) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1611)

  Use this function to get the name of a built in camera driver.

  **Result:** the name of the camera driver at the requested index, or NULL if
  an invalid index was specified.

  **Call shape [`SDL_GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1611):**

  ```lm2
  image\capture\sdl\GetCameraDriver(input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-70)

  Source: [SDL_camera.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L177) · [SDL_camera.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bfea0071e53dcef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraDriver](https://wiki.libsdl.org/SDL3/SDL_GetCameraDriver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L1654)

  Get the spec that a camera is using when generating images.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L1654):**

  ```lm2
  image\capture\sdl\GetCameraFormat(input_camera input_spec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-669)

  Source: [SDL_camera.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L417) · [SDL_camera.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34a04da49b26cb75).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraFormat](https://wiki.libsdl.org/SDL3/SDL_GetCameraFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L1714)

  Get the instance ID of an opened camera.

  **Result:** the instance ID of the specified camera on success or 0 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L1714):**

  ```lm2
  image\capture\sdl\GetCameraID(input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1363)

  Source: [SDL_camera.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L389) · [SDL_camera.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5342cdf96d03741).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraID](https://wiki.libsdl.org/SDL3/SDL_GetCameraID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L1529)

  Get the human-readable device name for a camera.

  **Result:** a human-readable device name or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L1529):**

  ```lm2
  image\capture\sdl\GetCameraName(input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-694)

  Source: [SDL_camera.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L273) · [SDL_camera.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d69a0dd7bddd2857).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraName](https://wiki.libsdl.org/SDL3/SDL_GetCameraName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L1726)

  Query if camera access has been approved by the user.

  **Result:** an SDL_CameraPermissionState value indicating if access is
  granted, or `SDL_CAMERA_PERMISSION_STATE_PENDING` if the decision
  is still pending.

  **Call shape [`SDL_GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L1726):**

  ```lm2
  image\capture\sdl\GetCameraPermissionState(input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1400)

  Source: [SDL_camera.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L354) · [SDL_camera.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f384d518dfc1d80f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraPermissionState](https://wiki.libsdl.org/SDL3/SDL_GetCameraPermissionState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L1518)

  Get the position of the camera in relation to the system.

  **Result:** the position of the camera on the system hardware.

  **Call shape [`SDL_GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L1518):**

  ```lm2
  image\capture\sdl\GetCameraPosition(input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-705)

  Source: [SDL_camera.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L288) · [SDL_camera.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31594885ba8bebe8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraPosition](https://wiki.libsdl.org/SDL3/SDL_GetCameraPosition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L1737)

  Get the properties associated with an opened camera.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L1737):**

  ```lm2
  image\capture\sdl\GetCameraProperties(input_camera)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1380)

  Source: [SDL_camera.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L404) · [SDL_camera.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c36804611d811084).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraProperties](https://wiki.libsdl.org/SDL3/SDL_GetCameraProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L1640)

  Get the list of native formats/sizes a camera supports.

  **Result:** a NULL terminated array of pointers to SDL_CameraSpec or NULL on
  failure; call SDL_GetError() for more information. This is a
  single allocation that should be freed with SDL_free() when it is
  no longer needed.

  **Call shape [`SDL_GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L1640):**

  ```lm2
  image\capture\sdl\GetCameraSupportedFormats(input_instance_id input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-763)

  Source: [SDL_camera.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L234) · [SDL_camera.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8978671d92507780).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraSupportedFormats](https://wiki.libsdl.org/SDL3/SDL_GetCameraSupportedFormats) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameras`](../../docs/core_catalog/bindings/image.lm2#L1759)

  Get a list of currently connected camera devices.

  **Result:** a 0 terminated array of camera instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetCameras`](../../docs/core_catalog/bindings/image.lm2#L1759):**

  ```lm2
  image\capture\sdl\GetCameras(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-730)

  Source: [SDL_camera.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L217) · [SDL_camera.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee89de84fe64548e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameras](https://wiki.libsdl.org/SDL3/SDL_GetCameras) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1691)

  Get the name of the current camera driver.

  **Result:** the name of the current camera driver or NULL if no driver has
  been initialized.

  **Call shape [`SDL_GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1691):**

  ```lm2
  image\capture\sdl\GetCurrentCameraDriver()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_camera.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-79)

  Source: [SDL_camera.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L201) · [SDL_camera.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f96e13cd3f95bdc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentCameraDriver](https://wiki.libsdl.org/SDL3/SDL_GetCurrentCameraDriver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L1701)

  Use this function to get the number of built-in camera drivers.

  **Result:** the number of built-in camera drivers.

  **Call shape [`SDL_GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L1701):**

  ```lm2
  image\capture\sdl\GetNumCameraDrivers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_camera.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-65)

  Source: [SDL_camera.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L154) · [SDL_camera.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f15ddd576f7c122).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumCameraDrivers](https://wiki.libsdl.org/SDL3/SDL_GetNumCameraDrivers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L1625)

  Open a video recording device (a "camera").

  **Result:** an SDL_Camera object or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L1625):**

  ```lm2
  image\capture\sdl\OpenCamera(input_instance_id input_spec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_camera.c:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1202)

  Source: [SDL_camera.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L307) · [SDL_camera.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba6d0446f4450605).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenCamera](https://wiki.libsdl.org/SDL3/SDL_OpenCamera) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md)
