# Image capture

Image capture — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\capture`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\capture\SDL_AcquireCameraFrame`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43347) — Acquire an available camera frame and its timestamp.
- [`image\capture\SDL_ReleaseCameraFrame`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52933) — Release a frame of video acquired from a camera.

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

- [`image\capture\SDL_CloseCamera`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44201) — Use this function to shut down camera processing and close the camera device.
- [`image\capture\SDL_GetCameraDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46700) — Use this function to get the name of a built in camera driver.
- [`image\capture\SDL_GetCameraFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46712) — Get the spec that a camera is using when generating images.
- [`image\capture\SDL_GetCameraID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46725) — Get the instance ID of an opened camera.
- [`image\capture\SDL_GetCameraName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46737) — Get the human-readable device name for a camera.
- [`image\capture\SDL_GetCameraPermissionState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46749) — Query if camera access has been approved by the user.
- [`image\capture\SDL_GetCameraPosition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46761) — Get the position of the camera in relation to the system.
- [`image\capture\SDL_GetCameraProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46773) — Get the properties associated with an opened camera.
- [`image\capture\SDL_GetCameraSupportedFormats`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46785) — Get the list of native formats/sizes a camera supports.
- [`image\capture\SDL_GetCameras`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46798) — Get a list of currently connected camera devices.
- [`image\capture\SDL_GetCurrentCameraDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46874) — Get the name of the current camera driver.
- [`image\capture\SDL_GetNumCameraDrivers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41707) — Use this function to get the number of built-in camera drivers.
- [`image\capture\SDL_OpenCamera`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52079) — Open a video recording device (a "camera").

[All operator groups](../operators.en.md)
