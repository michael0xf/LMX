# Image capture

Image capture — the SDL 3 library.

[All operator groups](../operators.en.md)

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

- `image\capture\SDL_AcquireCameraFrame` — Acquire an available camera frame and its timestamp.
- `image\capture\SDL_ReleaseCameraFrame` — Release a frame of video acquired from a camera.

<a id="purpose-devices"></a>
## Cameras and modes

Enumerate cameras and supported formats, then open the chosen camera. Once access is permitted, acquire frames; close the device when capture is complete.

- `image\capture\SDL_CloseCamera` — Use this function to shut down camera processing and close the camera device.
- `image\capture\SDL_GetCameraDriver` — Use this function to get the name of a built in camera driver.
- `image\capture\SDL_GetCameraFormat` — Get the spec that a camera is using when generating images.
- `image\capture\SDL_GetCameraID` — Get the instance ID of an opened camera.
- `image\capture\SDL_GetCameraName` — Get the human-readable device name for a camera.
- `image\capture\SDL_GetCameraPermissionState` — Query if camera access has been approved by the user.
- `image\capture\SDL_GetCameraPosition` — Get the position of the camera in relation to the system.
- `image\capture\SDL_GetCameraProperties` — Get the properties associated with an opened camera.
- `image\capture\SDL_GetCameraSupportedFormats` — Get the list of native formats/sizes a camera supports.
- `image\capture\SDL_GetCameras` — Get a list of currently connected camera devices.
- `image\capture\SDL_GetCurrentCameraDriver` — Get the name of the current camera driver.
- `image\capture\SDL_GetNumCameraDrivers` — Use this function to get the number of built-in camera drivers.
- `image\capture\SDL_OpenCamera` — Open a video recording device (a "camera").

[All operator groups](../operators.en.md)
