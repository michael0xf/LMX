# Operating system

Operating system — the Apache APR, Apache APR-util, gb and SDL 3 libraries.

[All operator groups](../operators.en.md)

Group: `os`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Related groups

- [Memory](os-memory.en.md) — `os\memory`.
- [Filesystem paths](os-path.en.md) — `os\path`.
- [Threads and synchronization](os-thread.en.md) — `os\thread`.
- [Time](os-time.en.md) — `os\time`.

## Contents

- [Processes and environment](#purpose-process)
- [Dynamic modules](#purpose-libraries)
- [Platform information](#purpose-platform)
- [Time, delays and scheduling](#purpose-timing)
- [Signals, events and callbacks](#purpose-hooks)
- [Initialization and shutdown](#purpose-initialization)
- [System support operations](#purpose-support)

<a id="purpose-process"></a>
## Processes and environment

- [`os\SDL_AppEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4657) — App-implemented event entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\SDL_AppInit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4659) — App-implemented initial entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\SDL_AppIterate`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4661) — App-implemented iteration entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\SDL_AppQuit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4663) — App-implemented deinit entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\SDL_CreateEnvironment`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4789) — Create a set of environment variables
- [`os\SDL_DestroyEnvironment`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4862) — Destroy a set of environment variables.
- [`os\SDL_EnterAppMainCallbacks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4909) — An entry point for SDL's use in SDL_MAIN_USE_CALLBACKS.
- [`os\SDL_GDKSuspendComplete`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4942) — Callback from the application to let the suspend continue.
- [`os\SDL_GetAndroidJNIEnv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5025) — Get the Android Java Native Interface Environment of the current thread.
- [`os\SDL_GetEnvironment`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5104) — Get the process environment.
- [`os\SDL_GetEnvironmentVariable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5105) — Get the value of a variable in the environment.
- [`os\SDL_GetEnvironmentVariables`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5106) — Get all variables in the environment.
- [`os\SDL_IsMainThread`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5508)
- [`os\SDL_RegisterApp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5743) — Register a win32 window class for SDL's use.
- [`os\SDL_RunApp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5841) — Initializes and launches an SDL application, by doing platform-specific initialization before calling your mainFunction and cleanups after it returns, if that is needed for a specific platform, otherwise it just calls mainFunction.
- [`os\SDL_RunOnMainThread`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5843) — Call a function on the main thread during event processing.
- [`os\SDL_SetEnvironmentVariable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5904) — Set the value of a variable in the environment.
- [`os\SDL_SetMainReady`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5944) — Circumvent failure of SDL_Init() when not using SDL_main() as an entry point.
- [`os\SDL_UnregisterApp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6107) — Deregister the win32 window class from an SDL_RegisterApp call.
- [`os\SDL_UnsetEnvironmentVariable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6108) — Clear a variable from the environment.
- [`os\SDL_getenv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6234) — Get the value of a variable in the environment.
- [`os\SDL_getenv_unsafe`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6235) — Get the value of a variable in the environment.
- [`os\SDL_main`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6297) — An app-supplied function for program entry.
- [`os\SDL_setenv_unsafe`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6328) — Set the value of a variable in the environment.
- [`os\SDL_unsetenv_unsafe`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6387) — Clear a variable from the environment.
- [`os\apr_env_delete`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L331) — Delete a variable from the environment
- [`os\apr_env_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L332) — Get the value of an environment variable
- [`os\apr_env_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L333) — Set the value of an environment variable
- [`os\apr_os_proc_mutex_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L504) — Convert the proc mutex from apr type to os specific type
- [`os\apr_os_proc_mutex_get_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L505) — Convert the proc mutex from apr type to os specific type, also providing the mechanism used by the apr mutex.
- [`os\apr_os_proc_mutex_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L506) — Convert the proc mutex from os specific type to apr type
- [`os\apr_os_proc_mutex_put_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L507) — Convert the proc mutex from os specific type to apr type, using the specified mechanism.
- [`os\gb_dll_proc_address`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L453)
- [`os\gb_exit`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L458)
- [`os\gb_set_env`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L609)
- [`os\gb_unset_env`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L680)

<a id="purpose-libraries"></a>
## Dynamic modules

- [`os\SDL_LoadFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5566) — Look up the address of the named function in a shared object.
- [`os\SDL_LoadObject`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5567) — Dynamically load a shared object.
- [`os\SDL_UnloadObject`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6097) — Unload a shared object from memory.
- [`os\apr_dso_error`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L321) — Report more information when a DSO function fails.
- [`os\apr_dso_load`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L322) — Load a DSO library.
- [`os\apr_dso_sym`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L323) — Load a symbol from a DSO handle.
- [`os\apr_dso_unload`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L324) — Close a DSO library.
- [`os\apr_os_dso_handle_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L491) — convert the apr dso handle into an os specific one
- [`os\apr_os_dso_handle_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L492) — convert the dso handle from os specific to apr

<a id="purpose-platform"></a>
## Platform information

- [`os\SDL_GetAndroidActivity`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5020) — Retrieve the Java instance of the Android activity class.
- [`os\SDL_GetAndroidCachePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5021) — Get the path used for caching data for this Android application.
- [`os\SDL_GetAndroidExternalStoragePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5022) — Get the path used for external storage for this Android application.
- [`os\SDL_GetAndroidExternalStorageState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5023) — Get the current state of external storage for this Android application.
- [`os\SDL_GetAndroidInternalStoragePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5024) — Get the path used for internal storage for this Android application.
- [`os\SDL_GetAndroidSDKVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5026) — Query Android API level of the current device.
- [`os\SDL_GetCPUCacheLineSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5055) — Determine the L1 cache line size of the CPU.
- [`os\SDL_GetDXGIOutputInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5083) — Get the DXGI Adapter and Output indices for the specified display.
- [`os\SDL_GetDirect3D9AdapterIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5093) — Get the D3D9 adapter index that matches the specified display.
- [`os\SDL_GetGDKDefaultUser`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5112) — Gets a reference to the default user handle for GDK.
- [`os\SDL_GetGDKTaskQueue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5113) — Gets a reference to the global async task queue handle for GDK, initializing if needed.
- [`os\SDL_GetNumLogicalCPUCores`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5243) — Get the number of logical CPU cores available.
- [`os\SDL_GetPowerInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5259) — Get the current power supply details.
- [`os\SDL_GetRevision`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5305) — Get the code revision of the SDL library that is linked against your program.
- [`os\SDL_GetSIMDAlignment`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5306) — Report the alignment this system needs for SIMD allocations.
- [`os\SDL_GetSandbox`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5307) — Get the application sandbox environment, if any.
- [`os\SDL_GetSystemPageSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5337) — Report the size of a page of memory.
- [`os\SDL_GetSystemRAM`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5338) — Get the amount of RAM configured in the system.
- [`os\SDL_GetVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5371) — Get the version of SDL that is linked against your program.
- [`os\SDL_HasARMSIMD`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5432) — Determine whether the CPU has ARM SIMD (ARMv6) features.
- [`os\SDL_HasAVX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5433) — Determine whether the CPU has AVX features.
- [`os\SDL_HasAVX2`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5434) — Determine whether the CPU has AVX2 features.
- [`os\SDL_HasAVX512F`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5435) — Determine whether the CPU has AVX-512F (foundation) features.
- [`os\SDL_HasAltiVec`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5436) — Determine whether the CPU has AltiVec features.
- [`os\SDL_HasLASX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5448) — Determine whether the CPU has LASX (LOONGARCH SIMD) features.
- [`os\SDL_HasLSX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5449) — Determine whether the CPU has LSX (LOONGARCH SIMD) features.
- [`os\SDL_HasMMX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5450) — Determine whether the CPU has MMX features.
- [`os\SDL_HasNEON`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5452) — Determine whether the CPU has NEON (ARM SIMD) features.
- [`os\SDL_HasSSE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5457) — Determine whether the CPU has SSE features.
- [`os\SDL_HasSSE2`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5458) — Determine whether the CPU has SSE2 features.
- [`os\SDL_HasSSE3`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5459) — Determine whether the CPU has SSE3 features.
- [`os\SDL_HasSSE41`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5460) — Determine whether the CPU has SSE4.1 features.
- [`os\SDL_HasSSE42`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5461) — Determine whether the CPU has SSE4.2 features.
- [`os\SDL_InitSubSystem`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5492) — Compatibility function to initialize the SDL library.
- [`os\SDL_IsChromebook`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5502) — Query if the application is running on a Chromebook.
- [`os\SDL_IsDeXMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5503) — Query if the application is running on a Samsung DeX docking station.
- [`os\SDL_IsTV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5512) — Query if the current device is a TV.
- [`os\SDL_IsTablet`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5513) — Query if the current device is a tablet.
- [`os\SDL_OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5637) — Let iOS apps with external event handling report onApplicationDidChangeStatusBarOrientation.
- [`os\SDL_OnApplicationDidEnterBackground`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5638) — Let iOS apps with external event handling report onApplicationDidEnterBackground.
- [`os\SDL_OnApplicationDidEnterForeground`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5639) — Let iOS apps with external event handling report onApplicationDidBecomeActive.
- [`os\SDL_OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5640) — Let iOS apps with external event handling report onApplicationDidReceiveMemoryWarning.
- [`os\SDL_OnApplicationWillEnterBackground`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5641) — Let iOS apps with external event handling report onApplicationWillResignActive.
- [`os\SDL_OnApplicationWillEnterForeground`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5642) — Let iOS apps with external event handling report onApplicationWillEnterForeground.
- [`os\SDL_OnApplicationWillTerminate`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5644) — Let iOS apps with external event handling report onApplicationWillTerminate.
- [`os\SDL_QuitSubSystem`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5693) — Shut down specific SDL subsystems.
- [`os\SDL_RequestAndroidPermission`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5825) — Request permissions at runtime, asynchronously.
- [`os\SDL_SendAndroidBackButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5867) — Trigger the Android system back button behavior.
- [`os\SDL_SendAndroidMessage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5868) — Send a user command to SDLActivity.
- [`os\SDL_SetLinuxThreadPriority`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5938) — Sets the UNIX nice value for a thread.
- [`os\SDL_SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5939) — Sets the priority (not nice level) and scheduling policy for a thread.
- [`os\SDL_SetWindowsMessageHook`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6017) — Set a callback for every Windows message, run before TranslateMessage().
- [`os\SDL_SetX11EventHook`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6018) — Set a callback for every X11 event.
- [`os\SDL_SetiOSAnimationCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6019)
- [`os\SDL_SetiOSEventPump`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6020) — Use this function to enable or disable the SDL event pump on Apple iOS.
- [`os\SDL_ShowAndroidToast`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6023) — Shows an Android toast notification.
- [`os\apr_version`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L860)
- [`os\apr_version_string`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L861)
- [`os\apu_version`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L474)
- [`os\apu_version_string`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L475)
- [`os\gb_is_power_of_two`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L512)
- [`os\gb_platform_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L550)
- [`os\gb_platform_display`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L551)
- [`os\gb_platform_get_clipboard_text`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L552)
- [`os\gb_platform_has_clipboard_text`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L553)
- [`os\gb_platform_hide_window`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L554)
- [`os\gb_platform_init_with_opengl`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L555)
- [`os\gb_platform_init_with_software`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L556)
- [`os\gb_platform_make_opengl_context_current`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L557)
- [`os\gb_platform_set_clipboard_text`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L558)
- [`os\gb_platform_set_controller_vibration`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L559)
- [`os\gb_platform_set_mouse_position`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L560)
- [`os\gb_platform_set_window_position`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L561)
- [`os\gb_platform_set_window_title`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L562)
- [`os\gb_platform_show_cursor`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L563)
- [`os\gb_platform_show_window`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L564)
- [`os\gb_platform_toggle_borderless`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L565)
- [`os\gb_platform_toggle_fullscreen`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L566)
- [`os\gb_platform_update`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L567)

<a id="purpose-timing"></a>
## Time, delays and scheduling

- [`os\SDL_GetLogPriority`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5221) — Get the priority of a particular log category.
- [`os\SDL_SetHintWithPriority`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5928) — Set a hint with a specific priority.
- [`os\SDL_SetLogPriority`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5942) — Set the priority of a particular log category.
- [`os\SDL_SetLogPriorityPrefix`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5943) — Set the text prepended to log messages of a given priority.
- [`os\apr_os_exp_time_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L493) — Get the exploded time in the platforms native format.
- [`os\apr_os_exp_time_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L494) — Put the exploded time in the APR format.
- [`os\apr_os_imp_time_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L499) — Get the imploded time in the platforms native format.
- [`os\apr_os_imp_time_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L500) — Put the imploded time in the APR format.
- [`os\gb_sleep_ms`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L614)
- [`os\gb_utc_time_now`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L682)
- [`os\gb_yield`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L700)
- [`os\gb_yield_thread`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L701)

<a id="purpose-hooks"></a>
## Signals, events and callbacks

- [`os\SDL_AddHintCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4641) — Add a function to watch a particular hint.
- [`os\SDL_ClearError`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4742) — Clear any previous error message for this thread.
- [`os\SDL_GetError`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5107) — Retrieve a message about the last error that occurred on the current thread.
- [`os\SDL_GetHint`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5177) — Get the value of a hint.
- [`os\SDL_GetHintBoolean`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5178) — Get the boolean value of a hint variable.
- [`os\SDL_LogError`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5588) — Log a message with SDL_LOG_PRIORITY_ERROR.
- [`os\SDL_OutOfMemory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5660) — Set an error indicating that memory allocation failed.
- [`os\SDL_RemoveHintCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5757) — Remove a function watching a particular hint.
- [`os\SDL_ResetHint`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5828) — Reset a hint to the default value.
- [`os\SDL_ResetHints`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5829) — Reset all hints to the default values.
- [`os\SDL_SetError`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5905) — Set the SDL error message for the current thread.
- [`os\SDL_SetErrorV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5906) — Set the SDL error message for the current thread.
- [`os\SDL_SetHint`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5927) — Set a hint with normal priority.
- [`os\apr_hook_debug_show`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L289) — Print all of the information about the current hook.
- [`os\apr_hook_deregister_all`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L290) — Remove all currently registered functions.
- [`os\apr_hook_sort_all`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L291) — Sort all of the registered functions for a given hook.
- [`os\apr_hook_sort_register`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L292) — Register a hook function to be sorted.
- [`os\apr_optional_hook_add`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L344)
- [`os\apr_optional_hook_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L345)
- [`os\apr_strerror`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L762)

<a id="purpose-initialization"></a>
## Initialization and shutdown

- [`os\SDL_GetAppMetadataProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5027) — Get metadata about your app.
- [`os\SDL_GetDefaultLogOutputFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5090) — Get the default log output function.
- [`os\SDL_GetLogOutputFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5220) — Get the current log output function.
- [`os\SDL_Init`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5490) — Initialize the SDL library.
- [`os\SDL_Quit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5692) — Clean up all initialized subsystems.
- [`os\SDL_ResetLogPriorities`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5831) — Reset all priorities to default.
- [`os\SDL_SetAppMetadata`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5881) — Specify basic metadata about your app.
- [`os\SDL_SetAppMetadataProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5882) — Specify metadata about your app through a set of properties.
- [`os\SDL_SetLogOutputFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5940) — Replace the default log output function with one of your own.
- [`os\SDL_SetLogPriorities`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5941) — Set the priority of all log categories.
- [`os\SDL_WasInit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6157) — Get a mask of the specified subsystems which are currently initialized.
- [`os\apr_app_initialize`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L254) — Set up an application with normalized argc, argv (and optionally env) in order to deal with platform-specific oddities, such as Win32 services, code pages and signals.
- [`os\apr_initialize`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L457) — Setup any APR internal data structures.
- [`os\apr_ldap_get_option`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L293) — APR LDAP get option function
- [`os\apr_ldap_info`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L294) — APR LDAP info function
- [`os\apr_ldap_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L295) — APR LDAP initialise function
- [`os\apr_ldap_rebind_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L300) — APR LDAP initialize rebind lock
- [`os\apr_ldap_set_option`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L302) — APR LDAP set option function
- [`os\apr_ldap_ssl_deinit`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L303) — APR LDAP SSL De-Initialise function
- [`os\apr_ldap_ssl_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L304)
- [`os\apr_skiplist_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L698) — Remove each element from the skip list.
- [`os\apr_skiplist_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L706) — Allocate a new skip list
- [`os\apr_skiplist_set_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L723) — Set the comparison functions to be used for searching the skip list.
- [`os\apr_skiplist_set_preheight`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L724) — Set a predefined maximum height for the skip list.
- [`os\apr_terminate`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L791) — Tear down any APR internal data structures which aren't torn down automatically. apr_terminate must be called once for every call to apr_initialize() or apr_app_initialize(). @remark An APR program must call this function at termination once it has stopped using APR services.
- [`os\apr_terminate2`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L792) — Tear down any APR internal data structures which aren't torn down automatically, same as apr_terminate() @remark An APR program must call either the apr_terminate() or apr_terminate2 function once it it has finished using APR services.
- [`os\gb_affinity_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L352)
- [`os\gb_affinity_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L353)
- [`os\gb_affinity_set`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L354)
- [`os\gb_affinity_thread_count_for_core`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L355)
- [`os\gb_count_set_bits`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L447)
- [`os\gb_scratch_memory_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L602)
- [`os\gb_video_mode_get_desktop`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L691)
- [`os\gb_video_mode_get_fullscreen_modes`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L692)

<a id="purpose-support"></a>
## System support operations

- [`os\SDL_Log`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5585) — Log a message with SDL_LOG_CATEGORY_APPLICATION and SDL_LOG_PRIORITY_INFO.
- [`os\SDL_LogCritical`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5586) — Log a message with SDL_LOG_PRIORITY_CRITICAL.
- [`os\SDL_LogDebug`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5587) — Log a message with SDL_LOG_PRIORITY_DEBUG.
- [`os\SDL_LogInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5591) — Log a message with SDL_LOG_PRIORITY_INFO.
- [`os\SDL_LogMessage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5592) — Log a message with the specified category and priority.
- [`os\SDL_LogMessageV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5593) — Log a message with the specified category and priority.
- [`os\SDL_LogTrace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5599) — Log a message with SDL_LOG_PRIORITY_TRACE.
- [`os\SDL_LogVerbose`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5600) — Log a message with SDL_LOG_PRIORITY_VERBOSE.
- [`os\SDL_LogWarn`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5601) — Log a message with SDL_LOG_PRIORITY_WARN.
- [`os\apr_dynamic_fn_register`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L287)
- [`os\apr_dynamic_fn_retrieve`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L288)
- [`os\apr_generate_random_bytes`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L405)
- [`os\apr_gid_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L415)
- [`os\apr_gid_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L417) — Get the groupid for a specified group name
- [`os\apr_gid_name_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L418) — Get the group name for a specified groupid
- [`os\apr_ldap_is_ldap_url`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L296) — Is this URL an ldap url? ldap://
- [`os\apr_ldap_is_ldapi_url`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L297) — Is this URL an ldap socket url? ldapi://
- [`os\apr_ldap_is_ldaps_url`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L298) — Is this URL an SSL ldap url? ldaps://
- [`os\apr_ldap_rebind_add`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L299) — APR LDAP rebind_add function
- [`os\apr_ldap_rebind_remove`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L301) — APR LDAP rebind_remove function
- [`os\apr_ldap_url_parse`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L305) — Parse an LDAP URL.
- [`os\apr_ldap_url_parse_ext`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L306) — Parse an LDAP URL.
- [`os\apr_os_default_encoding`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L488) — Get the name of the system default character set.
- [`os\apr_os_dir_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L489) — convert the dir from apr type to os specific type.
- [`os\apr_os_dir_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L490) — convert the dir from os specific type to apr type.
- [`os\apr_os_file_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L495) — convert the file from apr type to os specific type.
- [`os\apr_os_file_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L496)
- [`os\apr_os_global_mutex_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L498)
- [`os\apr_os_locale_encoding`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L501) — Get the name of the current locale character set.
- [`os\apr_os_pipe_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L502) — convert the file from os specific type to apr type.
- [`os\apr_os_pipe_put_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L503) — convert the file from os specific type to apr type.
- [`os\apr_os_shm_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L508) — convert the shm from apr type to os specific type.
- [`os\apr_os_shm_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L509) — convert the shared memory from os specific type to apr type.
- [`os\apr_os_sock_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L510) — Convert the socket from an apr type to an OS specific socket
- [`os\apr_os_sock_make`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L511) — Create a socket from an existing descriptor and local and remote socket addresses.
- [`os\apr_os_sock_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L512) — Convert a socket from the os specific type to the APR type.
- [`os\apr_os_thread_current`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L513) — Get the thread ID
- [`os\apr_os_thread_equal`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L514) — Compare two thread id's
- [`os\apr_os_thread_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L515) — convert the thread to os specific type from apr type.
- [`os\apr_os_thread_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L516) — convert the thread from os specific type to apr type.
- [`os\apr_os_threadkey_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L517)
- [`os\apr_os_threadkey_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L518)
- [`os\apr_os_uuid_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L519)
- [`os\apr_skiplist_add`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L693) — Add an element into the skip list using the existing comparison function allowing for duplicates.
- [`os\apr_skiplist_add_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L694) — Add an element into the skip list using the specified comparison function allowing for duplicates.
- [`os\apr_skiplist_add_index`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L695) — Set the indexing functions to the specified comparison functions and rebuild the index.
- [`os\apr_skiplist_alloc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L696) — Allocate memory using the same mechanism as the skip list.
- [`os\apr_skiplist_element`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L699)
- [`os\apr_skiplist_find`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L700)
- [`os\apr_skiplist_find_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L701)
- [`os\apr_skiplist_free`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L702) — Free memory using the same mechanism as the skip list.
- [`os\apr_skiplist_getlist`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L704)
- [`os\apr_skiplist_height`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L705)
- [`os\apr_skiplist_insert`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L707) — Insert an element into the skip list using the existing comparison function if it does not already exist.
- [`os\apr_skiplist_insert_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L708) — Insert an element into the skip list using the specified comparison function if it does not already exist.
- [`os\apr_skiplist_last`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L709)
- [`os\apr_skiplist_last_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L710)
- [`os\apr_skiplist_merge`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L711) — Merge two skip lists.
- [`os\apr_skiplist_next`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L712)
- [`os\apr_skiplist_peek`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L713)
- [`os\apr_skiplist_pop`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L714)
- [`os\apr_skiplist_preheight`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L715)
- [`os\apr_skiplist_previous`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L716)
- [`os\apr_skiplist_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L717)
- [`os\apr_skiplist_remove_all`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L718) — Remove all elements from the skip list.
- [`os\apr_skiplist_remove_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L719)
- [`os\apr_skiplist_remove_node`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L720) — Remove a node from the skip list.
- [`os\apr_skiplist_replace`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L721) — Add an element into the skip list using the existing comparison function removing the existing duplicates.
- [`os\apr_skiplist_replace_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L722) — Add an element into the skip list using the specified comparison function removing the existing duplicates.
- [`os\apr_skiplist_size`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L725)
- [`os\apr_uid_compare`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L851)
- [`os\apr_uid_current`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L853) — Get the userid (and groupid) of the calling process
- [`os\apr_uid_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L854) — Get the userid (and groupid) for the specified username
- [`os\apr_uid_homepath_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L855) — Get the home directory for the named user
- [`os\apr_uid_name_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L856) — Get the user name for a specified userid
- [`os\gb_align_forward`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L356)
- [`os\gb_assert_handler`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L391)
- [`os\gb_binary_search`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L422)
- [`os\gb_char_first_occurence`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L435)
- [`os\gb_char_is_alpha`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L436)
- [`os\gb_char_is_alphanumeric`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L437)
- [`os\gb_char_is_digit`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L438)
- [`os\gb_char_is_hex_digit`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L439)
- [`os\gb_char_is_space`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L440)
- [`os\gb_char_last_occurence`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L441)
- [`os\gb_char_to_lower`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L442)
- [`os\gb_char_to_upper`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L443)
- [`os\gb_default_resize_align`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L450)
- [`os\gb_digit_to_int`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L451)
- [`os\gb_dll_load`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L452)
- [`os\gb_dll_unload`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L454)
- [`os\gb_endian_swap16`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L455)
- [`os\gb_endian_swap32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L456)
- [`os\gb_endian_swap64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L457)
- [`os\gb_hex_digit_to_int`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L503)
- [`os\gb_i64_to_str`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L507)
- [`os\gb_key_state_update`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L514)
- [`os\gb_lfence`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L516)
- [`os\gb_mfence`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L530)
- [`os\gb_pointer_add`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L568)
- [`os\gb_pointer_add_const`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L569)
- [`os\gb_pointer_diff`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L570)
- [`os\gb_pointer_sub`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L571)
- [`os\gb_pointer_sub_const`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L572)
- [`os\gb_rdtsc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L595)
- [`os\gb_reverse`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L598)
- [`os\gb_scratch_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L600)
- [`os\gb_scratch_allocator_proc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L601)
- [`os\gb_scratch_memory_is_in_use`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L603)
- [`os\gb_sfence`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L610)
- [`os\gb_shuffle`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L611)
- [`os\gb_temp_arena_memory_begin`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L665)
- [`os\gb_temp_arena_memory_end`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L666)
- [`os\gb_u64_to_str`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L677)
- [`os\gb_ucs2_to_utf8`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L678)
- [`os\gb_ucs2_to_utf8_buf`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L679)
- [`os\gb_video_mode`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L690)
- [`os\gb_video_mode_is_valid`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L693)
- [`os\gb_vm_alloc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L696)
- [`os\gb_vm_free`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L697)
- [`os\gb_vm_purge`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L698)
- [`os\gb_vm_trim`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L699)
- [`os\gb_zero_size`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L704)
- [`os\memchr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L865)
- [`os\strcasecmp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L867)
- [`os\strncasecmp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L869)

<a id="example-capi_c74dca6e262e96e0"></a>
### Example: `os\gb_char_to_lower`

Convert the ASCII letter A to its lowercase code point.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_gb\capi_c74dca6e262e96e0(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `c` | `65` — The native char value 65, ASCII A. |

Conditions of this example:

- This fixture uses the ASCII execution character set of the supported build profile.

The example check expects: `97`.

[Example and result check](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx)

[All operator groups](../operators.en.md)
