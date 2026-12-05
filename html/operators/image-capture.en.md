# Image capture

[All operator groups](../operators.en.md)

Group: `image\capture`.

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\capture\SDL_AcquireCameraFrame`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L484) | `extern SDL_DECLSPEC SDL_Surface * SDLCALL SDL_AcquireCameraFrame ( SDL_Camera * camera , Uint64 * timestampNS )` |
| [`image\capture\SDL_CloseCamera`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L527) | Use this function to shut down camera processing and close the camera device. `extern SDL_DECLSPEC void SDLCALL SDL_CloseCamera ( SDL_Camera * camera )` |
| [`image\capture\SDL_GetCameraDriver`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L199) | Use this function to get the name of a built in camera driver. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetCameraDriver ( int index )` |
| [`image\capture\SDL_GetCameraFormat`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L441) | Get the spec that a camera is using when generating images. `extern SDL_DECLSPEC bool SDLCALL SDL_GetCameraFormat ( SDL_Camera * camera , SDL_CameraSpec * spec )` |
| [`image\capture\SDL_GetCameraID`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L402) | Get the instance ID of an opened camera. `extern SDL_DECLSPEC SDL_CameraID SDLCALL SDL_GetCameraID ( SDL_Camera * camera )` |
| [`image\capture\SDL_GetCameraName`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L286) | Get the human-readable device name for a camera. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetCameraName ( SDL_CameraID instance_id )` |
| [`image\capture\SDL_GetCameraPermissionState`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L387) | Query if camera access has been approved by the user. `extern SDL_DECLSPEC SDL_CameraPermissionState SDLCALL SDL_GetCameraPermissionState ( SDL_Camera * camera )` |
| [`image\capture\SDL_GetCameraPosition`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L305) | Get the position of the camera in relation to the system. `extern SDL_DECLSPEC SDL_CameraPosition SDLCALL SDL_GetCameraPosition ( SDL_CameraID instance_id )` |
| [`image\capture\SDL_GetCameraProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L415) | Get the properties associated with an opened camera. `extern SDL_DECLSPEC SDL_PropertiesID SDLCALL SDL_GetCameraProperties ( SDL_Camera * camera )` |
| [`image\capture\SDL_GetCameraSupportedFormats`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L271) | Get the list of native formats/sizes a camera supports. `extern SDL_DECLSPEC SDL_CameraSpec * * SDLCALL SDL_GetCameraSupportedFormats ( SDL_CameraID instance_id , int * count )` |
| [`image\capture\SDL_GetCameras`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L232) | Get a list of currently connected camera devices. `extern SDL_DECLSPEC SDL_CameraID * SDLCALL SDL_GetCameras ( int * count )` |
| [`image\capture\SDL_GetCurrentCameraDriver`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L215) | Get the name of the current camera driver. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetCurrentCameraDriver ( void )` |
| [`image\capture\SDL_GetNumCameraDrivers`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L175) | Use this function to get the number of built-in camera drivers. `extern SDL_DECLSPEC int SDLCALL SDL_GetNumCameraDrivers ( void )` |
| [`image\capture\SDL_OpenCamera`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L352) | Open a video recording device (a "camera"). `extern SDL_DECLSPEC SDL_Camera * SDLCALL SDL_OpenCamera ( SDL_CameraID instance_id , const SDL_CameraSpec * spec )` |
| [`image\capture\SDL_ReleaseCameraFrame`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_camera.h#L512) | Release a frame of video acquired from a camera. `extern SDL_DECLSPEC void SDLCALL SDL_ReleaseCameraFrame ( SDL_Camera * camera , SDL_Surface * frame )` |

[All operator groups](../operators.en.md)
