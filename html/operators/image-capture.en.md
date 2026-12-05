# Image capture

Image capture — the SDL 3 library.

[All operator groups](../operators.en.md)

Group: `image\capture`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Contents

- [Frame acquisition](#purpose-capture)
- [Cameras and modes](#purpose-devices)

<a id="purpose-capture"></a>
## Frame acquisition

- [`image\capture\SDL_AcquireCameraFrame`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4632)
- [`image\capture\SDL_ReleaseCameraFrame`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5745) — Release a frame of video acquired from a camera.

<a id="purpose-devices"></a>
## Cameras and modes

- [`image\capture\SDL_CloseCamera`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4750) — Use this function to shut down camera processing and close the camera device.
- [`image\capture\SDL_GetCameraDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5057) — Use this function to get the name of a built in camera driver.
- [`image\capture\SDL_GetCameraFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5058) — Get the spec that a camera is using when generating images.
- [`image\capture\SDL_GetCameraID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5059) — Get the instance ID of an opened camera.
- [`image\capture\SDL_GetCameraName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5060) — Get the human-readable device name for a camera.
- [`image\capture\SDL_GetCameraPermissionState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5061) — Query if camera access has been approved by the user.
- [`image\capture\SDL_GetCameraPosition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5062) — Get the position of the camera in relation to the system.
- [`image\capture\SDL_GetCameraProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5063) — Get the properties associated with an opened camera.
- [`image\capture\SDL_GetCameraSupportedFormats`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5064) — Get the list of native formats/sizes a camera supports.
- [`image\capture\SDL_GetCameras`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5065) — Get a list of currently connected camera devices.
- [`image\capture\SDL_GetCurrentCameraDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5074) — Get the name of the current camera driver.
- [`image\capture\SDL_GetNumCameraDrivers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5234) — Use this function to get the number of built-in camera drivers.
- [`image\capture\SDL_OpenCamera`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5647) — Open a video recording device (a "camera").

[All operator groups](../operators.en.md)
