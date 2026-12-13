# Image capture

Image capture — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\capture`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L1472) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\capture\AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1654)

  Acquire a frame.

  **Result:** a new frame of video on success, NULL if none is currently
  available.

  **Call shape [`SDL_AcquireCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1654):**

  ```lm2
  image\capture\sdl\AcquireCameraFrame(input_camera input_timestampNS)
  ```

  <a id="worked-capi_9bcd0b3f8791c65b"></a>
  **LMX example · `SDL_AcquireCameraFrame`**

  Save the address returned by `AcquireCameraFrame` and check it before accessing the data.

  ```lm2
  @image\capture\sdl\SDL_Surface: address := image\capture\sdl\AcquireCameraFrame(camera timestampNS)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The frame is a memory pointer to the image data, whose size and format are
  given by the spec requested when opening the device.

  This is a non blocking API. If there is a frame available, a non-NULL
  surface is returned, and timestampNS will be filled with a non-zero value.

  Note that an error case can also return NULL, but a NULL by itself is
  normal and just signifies that a new frame is not yet available. Note that
  even if a camera device fails outright (a USB camera is unplugged while in
  use, etc), SDL will send an event separately to notify the app, but
  continue to provide blank frames at ongoing intervals until
  SDL_CloseCamera() is called, so real failure here is almost always an out
  of memory condition.

  After use, the frame should be released with SDL_ReleaseCameraFrame(). If
  you don't do this, the system may stop providing more video!

  Do not call SDL_DestroySurface() on the returned surface! It must be given
  back to the camera subsystem with SDL_ReleaseCameraFrame!

  If the system is waiting for the user to approve access to the camera, as
  some platforms require, this will return NULL (no frames available); you
  should either wait for an SDL_EVENT_CAMERA_DEVICE_APPROVED (or
  SDL_EVENT_CAMERA_DEVICE_DENIED) event, or poll
  SDL_GetCameraPermissionState() occasionally until it returns non-zero.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ReleaseCameraFrame

  </details>

  **C implementation:** [SDL_camera.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1274)

  Source: [SDL_camera.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-443) · [LMX adapter: image.lm2:1645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1645) · [SDL_camera.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-484) · [LMX adapter: image.lm2:1645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1645)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bcd0b3f8791c65b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AcquireCameraFrame](https://wiki.libsdl.org/SDL3/SDL_AcquireCameraFrame) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1640)

  Release a frame of video acquired from a camera.

  **Call shape [`SDL_ReleaseCameraFrame`](../../docs/core_catalog/bindings/image.lm2#L1640):**

  ```lm2
  image\capture\sdl\ReleaseCameraFrame(input_camera input_frame)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Let the back-end re-use the internal buffer for camera.

  This function _must_ be called only on surface objects returned by
  SDL_AcquireCameraFrame(). This function should be called as quickly as
  possible after acquisition, as SDL keeps a small FIFO queue of surfaces for
  video frames; if surfaces aren't released in a timely manner, SDL may drop
  upcoming video frames from the camera.

  If the app needs to keep the surface for a significant time, they should
  make a copy of it and release the original.

  The app should not use the surface again after calling this function;
  assume the surface is freed and the pointer is invalid.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AcquireCameraFrame

  </details>

  **C implementation:** [SDL_camera.c:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1321)

  Source: [SDL_camera.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-486) · [LMX adapter: image.lm2:1633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1633) · [SDL_camera.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-512) · [LMX adapter: image.lm2:1633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1633)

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

- [`image\capture\CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L1720)

  Use this function to shut down camera processing and close the camera device.

  **Call shape [`SDL_CloseCamera`](../../docs/core_catalog/bindings/image.lm2#L1720):**

  ```lm2
  image\capture\sdl\CloseCamera(input_camera)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread, but no
  thread may reference `device` once this function is called.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenCamera

  </details>

  **C implementation:** [SDL_camera.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-663)

  Source: [SDL_camera.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-514) · [LMX adapter: image.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1715) · [SDL_camera.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-527) · [LMX adapter: image.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30b61ed041e7f448).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseCamera](https://wiki.libsdl.org/SDL3/SDL_CloseCamera) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1585)

  Use this function to get the name of a built in camera driver.

  **Result:** the name of the camera driver at the requested index, or NULL if
  an invalid index was specified.

  **Call shape [`SDL_GetCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1585):**

  ```lm2
  image\capture\sdl\GetCameraDriver(input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The list of camera drivers is given in the order that they are normally
  initialized by default; the drivers that seem more reasonable to choose
  first (as far as the SDL developers believe) are earlier in the list.

  The names of drivers are all simple, low-ASCII identifiers, like "v4l2",
  "coremedia" or "android". These never have Unicode characters, and are not
  meant to be proper names.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumCameraDrivers

  </details>

  **C implementation:** [SDL_camera.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-70)

  Source: [SDL_camera.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-177) · [LMX adapter: image.lm2:1578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1578) · [SDL_camera.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-199) · [LMX adapter: image.lm2:1578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1578)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bfea0071e53dcef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraDriver](https://wiki.libsdl.org/SDL3/SDL_GetCameraDriver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L1628)

  Get the spec that a camera is using when generating images.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetCameraFormat`](../../docs/core_catalog/bindings/image.lm2#L1628):**

  ```lm2
  image\capture\sdl\GetCameraFormat(input_camera input_spec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that this might not be the native format of the hardware, as SDL might
  be converting to this format behind the scenes.

  If the system is waiting for the user to approve access to the camera, as
  some platforms require, this will return false, but this isn't necessarily
  a fatal error; you should either wait for an
  SDL_EVENT_CAMERA_DEVICE_APPROVED (or SDL_EVENT_CAMERA_DEVICE_DENIED) event,
  or poll SDL_GetCameraPermissionState() occasionally until it returns
  non-zero.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenCamera

  </details>

  **C implementation:** [SDL_camera.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-669)

  Source: [SDL_camera.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-417) · [LMX adapter: image.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1619) · [SDL_camera.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-441) · [LMX adapter: image.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1619)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34a04da49b26cb75).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraFormat](https://wiki.libsdl.org/SDL3/SDL_GetCameraFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L1688)

  Get the instance ID of an opened camera.

  **Result:** the instance ID of the specified camera on success or 0 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetCameraID`](../../docs/core_catalog/bindings/image.lm2#L1688):**

  ```lm2
  image\capture\sdl\GetCameraID(input_camera)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenCamera

  </details>

  **C implementation:** [SDL_camera.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1363)

  Source: [SDL_camera.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-389) · [LMX adapter: image.lm2:1680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1680) · [SDL_camera.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-402) · [LMX adapter: image.lm2:1680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1680)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5342cdf96d03741).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraID](https://wiki.libsdl.org/SDL3/SDL_GetCameraID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L1513)

  Get the human-readable device name for a camera.

  **Result:** a human-readable device name or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetCameraName`](../../docs/core_catalog/bindings/image.lm2#L1513):**

  ```lm2
  image\capture\sdl\GetCameraName(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetCameras

  </details>

  **C implementation:** [SDL_camera.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-694)

  Source: [SDL_camera.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-273) · [LMX adapter: image.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1506) · [SDL_camera.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-286) · [LMX adapter: image.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1506)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d69a0dd7bddd2857).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraName](https://wiki.libsdl.org/SDL3/SDL_GetCameraName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L1700)

  Query if camera access has been approved by the user.

  **Result:** an SDL_CameraPermissionState value indicating if access is
  granted, or `SDL_CAMERA_PERMISSION_STATE_PENDING` if the decision
  is still pending.

  **Call shape [`SDL_GetCameraPermissionState`](../../docs/core_catalog/bindings/image.lm2#L1700):**

  ```lm2
  image\capture\sdl\GetCameraPermissionState(input_camera)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Cameras will not function between when the device is opened by the app and
  when the user permits access to the hardware. On some platforms, this
  presents as a popup dialog where the user has to explicitly approve access;
  on others the approval might be implicit and not alert the user at all.

  This function can be used to check the status of that approval. It will
  return SDL_CAMERA_PERMISSION_STATE_PENDING if waiting for user response,
  SDL_CAMERA_PERMISSION_STATE_APPROVED if the camera is approved for use, and
  SDL_CAMERA_PERMISSION_STATE_DENIED if the user denied access.

  Instead of polling with this function, you can wait for a
  SDL_EVENT_CAMERA_DEVICE_APPROVED (or SDL_EVENT_CAMERA_DEVICE_DENIED) event
  in the standard SDL event loop, which is guaranteed to be sent once when
  permission to use the camera is decided.

  If a camera is declined, there's nothing to be done but call
  SDL_CloseCamera() to dispose of it.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenCamera
  sa: SDL_CloseCamera

  </details>

  **C implementation:** [SDL_camera.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1400)

  Source: [SDL_camera.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-354) · [LMX adapter: image.lm2:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1692) · [SDL_camera.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-387) · [LMX adapter: image.lm2:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1692)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f384d518dfc1d80f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraPermissionState](https://wiki.libsdl.org/SDL3/SDL_GetCameraPermissionState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L1502)

  Get the position of the camera in relation to the system.

  **Result:** the position of the camera on the system hardware.

  **Call shape [`SDL_GetCameraPosition`](../../docs/core_catalog/bindings/image.lm2#L1502):**

  ```lm2
  image\capture\sdl\GetCameraPosition(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Most platforms will report UNKNOWN, but mobile devices, like phones, can
  often make a distinction between cameras on the front of the device (that
  points towards the user, for taking "selfies") and cameras on the back (for
  filming in the direction the user is facing).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetCameras

  </details>

  **C implementation:** [SDL_camera.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-705)

  Source: [SDL_camera.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-288) · [LMX adapter: image.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1495) · [SDL_camera.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-305) · [LMX adapter: image.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31594885ba8bebe8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraPosition](https://wiki.libsdl.org/SDL3/SDL_GetCameraPosition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L1711)

  Get the properties associated with an opened camera.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetCameraProperties`](../../docs/core_catalog/bindings/image.lm2#L1711):**

  ```lm2
  image\capture\sdl\GetCameraProperties(input_camera)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_camera.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1380)

  Source: [SDL_camera.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-404) · [LMX adapter: image.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1704) · [SDL_camera.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-415) · [LMX adapter: image.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1704)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c36804611d811084).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraProperties](https://wiki.libsdl.org/SDL3/SDL_GetCameraProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L1614)

  Get the list of native formats/sizes a camera supports.

  **Result:** a NULL terminated array of pointers to SDL_CameraSpec or NULL on
  failure; call SDL_GetError() for more information. This is a
  single allocation that should be freed with SDL_free() when it is
  no longer needed.

  **Call shape [`SDL_GetCameraSupportedFormats`](../../docs/core_catalog/bindings/image.lm2#L1614):**

  ```lm2
  image\capture\sdl\GetCameraSupportedFormats(input_instance_id input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This returns a list of all formats and frame sizes that a specific camera
  can offer. This is useful if your app can accept a variety of image formats
  and sizes and so want to find the optimal spec that doesn't require
  conversion.

  This function isn't strictly required; if you call SDL_OpenCamera with a
  NULL spec, SDL will choose a native format for you, and if you instead
  specify a desired format, it will transparently convert to the requested
  format on your behalf.

  If `count` is not NULL, it will be filled with the number of elements in
  the returned array.

  Note that it's legal for a camera to supply an empty list. This is what
  will happen on Emscripten builds, since that platform won't tell _anything_
  about available cameras until you've opened one, and won't even tell if
  there _is_ a camera until the user has given you permission to check
  through a scary warning popup.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetCameras
  sa: SDL_OpenCamera

  </details>

  **C implementation:** [SDL_camera.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-763)

  Source: [SDL_camera.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-234) · [LMX adapter: image.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1604) · [SDL_camera.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-271) · [LMX adapter: image.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8978671d92507780).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameraSupportedFormats](https://wiki.libsdl.org/SDL3/SDL_GetCameraSupportedFormats) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCameras`](../../docs/core_catalog/bindings/image.lm2#L1733)

  Get a list of currently connected camera devices.

  **Result:** a 0 terminated array of camera instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetCameras`](../../docs/core_catalog/bindings/image.lm2#L1733):**

  ```lm2
  image\capture\sdl\GetCameras(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenCamera

  </details>

  **C implementation:** [SDL_camera.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-730)

  Source: [SDL_camera.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-217) · [LMX adapter: image.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1725) · [SDL_camera.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-232) · [LMX adapter: image.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1725)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee89de84fe64548e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCameras](https://wiki.libsdl.org/SDL3/SDL_GetCameras) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1665)

  Get the name of the current camera driver.

  **Result:** the name of the current camera driver or NULL if no driver has
  been initialized.

  **Call shape [`SDL_GetCurrentCameraDriver`](../../docs/core_catalog/bindings/image.lm2#L1665):**

  ```lm2
  image\capture\sdl\GetCurrentCameraDriver()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The names of drivers are all simple, low-ASCII identifiers, like "v4l2",
  "coremedia" or "android". These never have Unicode characters, and are not
  meant to be proper names.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_camera.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-79)

  Source: [SDL_camera.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-201) · [LMX adapter: image.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1658) · [SDL_camera.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-215) · [LMX adapter: image.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1658)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f96e13cd3f95bdc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentCameraDriver](https://wiki.libsdl.org/SDL3/SDL_GetCurrentCameraDriver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L1675)

  Use this function to get the number of built-in camera drivers.

  **Result:** the number of built-in camera drivers.

  **Call shape [`SDL_GetNumCameraDrivers`](../../docs/core_catalog/bindings/image.lm2#L1675):**

  ```lm2
  image\capture\sdl\GetNumCameraDrivers()
  ```

  <a id="worked-capi_0f15ddd576f7c122"></a>
  **LMX example · `SDL_GetNumCameraDrivers`**

  Compare the result of `GetNumCameraDrivers` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := image\capture\sdl\GetNumCameraDrivers()
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  This function returns a hardcoded number. This never returns a negative
  value; if there are no drivers compiled into this build of SDL, this
  function returns zero. The presence of a driver in this list does not mean
  it will function, it just means SDL is capable of interacting with that
  interface. For example, a build of SDL might have v4l2 support, but if
  there's no kernel support available, SDL's v4l2 driver would fail if used.

  By default, SDL tries all drivers, in its preferred order, until one is
  found to be usable.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetCameraDriver

  </details>

  **C implementation:** [SDL_camera.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-65)

  Source: [SDL_camera.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-154) · [LMX adapter: image.lm2:1668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1668) · [SDL_camera.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-175) · [LMX adapter: image.lm2:1668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1668)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f15ddd576f7c122).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumCameraDrivers](https://wiki.libsdl.org/SDL3/SDL_GetNumCameraDrivers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\capture\OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L1599)

  Open a video recording device (a "camera").

  **Result:** an SDL_Camera object or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_OpenCamera`](../../docs/core_catalog/bindings/image.lm2#L1599):**

  ```lm2
  image\capture\sdl\OpenCamera(input_instance_id input_spec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can open the device with any reasonable spec, and if the hardware can't
  directly support it, it will convert data seamlessly to the requested
  format. This might incur overhead, including scaling of image data.

  If you would rather accept whatever format the device offers, you can pass
  a NULL spec here and it will choose one for you (and you can use
  SDL_Surface's conversion/scaling functions directly if necessary).

  You can call SDL_GetCameraFormat() to get the actual data format if passing
  a NULL spec here. You can see the exact specs a device can support without
  conversion with SDL_GetCameraSupportedFormats().

  SDL will not attempt to emulate framerate; it will try to set the hardware
  to the rate closest to the requested speed, but it won't attempt to limit
  or duplicate frames artificially; call SDL_GetCameraFormat() to see the
  actual framerate of the opened the device, and check your timestamps if
  this is crucial to your app!

  Note that the camera is not usable until the user approves its use! On some
  platforms, the operating system will prompt the user to permit access to
  the camera, and they can choose Yes or No at that point. Until they do, the
  camera will not be usable. The app should either wait for an
  SDL_EVENT_CAMERA_DEVICE_APPROVED (or SDL_EVENT_CAMERA_DEVICE_DENIED) event,
  or poll SDL_GetCameraPermissionState() occasionally until it returns
  non-zero. On platforms that don't require explicit user approval (and
  perhaps in places where the user previously permitted access), the approval
  event might come immediately, but it might come seconds, minutes, or hours
  later!

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetCameras
  sa: SDL_GetCameraFormat

  </details>

  **C implementation:** [SDL_camera.c:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcamera%2FSDL_camera.c&lang=en#line-1202)

  Source: [SDL_camera.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-307) · [LMX adapter: image.lm2:1590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1590) · [SDL_camera.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_camera.h&lang=en#line-352) · [LMX adapter: image.lm2:1590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-1590)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba6d0446f4450605).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenCamera](https://wiki.libsdl.org/SDL3/SDL_OpenCamera) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md)
