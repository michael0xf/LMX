# Operating system

Operating system — the Apache APR, Apache APR-util, gb and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os`.

System operations expose processes, environment settings, platform information and application resources. Choose a section by resource: loading a module, running a process, logging and time each have their own setup and completion steps.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

A process receives arguments and an environment at startup; the environment is also available as named values.

### Application lifecycle

Entry points and notifications connect application startup, event handling and shutdown.

| Arguments | Meaning and use |
| --- | --- |
| `argc`, `argv`, `mainFunction`, `reserved` | Command line and application entry function. Pass `NULL` for `RunApp` parameter `reserved`. |
| `appinit`, `appiter`, `appevent`, `appquit`, `appstate` | Application callbacks and state: init writes the state address through `appstate`, and the remaining callbacks receive that address. |
| `event`, `result` | Input event for AppEvent and application result for AppQuit. |
| `callback`, `userdata`, `wait_complete` | Function to run on the main thread and its data; `wait_complete` selects whether to wait for completion. |
| `name`, `style`, `hInst` | Windows window-class name, class-style flags and application instance handle for RegisterApp. |

- [`os\SDL_AppEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43534) — App-implemented event entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\SDL_AppInit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43547) — App-implemented initial entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\SDL_AppIterate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43561) — App-implemented iteration entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\SDL_AppQuit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43573) — App-implemented deinit entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\SDL_EnterAppMainCallbacks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45738) — An entry point for SDL's use in SDL_MAIN_USE_CALLBACKS.
- [`os\SDL_IsMainThread`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51379)
- [`os\SDL_RegisterApp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52907) — Register a win32 window class for SDL's use.
- [`os\SDL_RunApp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53734) — Initializes and launches an SDL application, by doing platform-specific initialization before calling your mainFunction and cleanups after it returns, if that is needed for a specific platform, otherwise it just calls mainFunction.
- [`os\SDL_RunOnMainThread`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53763) — Call a function on the main thread during event processing.
- [`os\SDL_SetMainReady`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41846) — Circumvent failure of SDL_Init() when not using SDL_main() as an entry point.
- [`os\SDL_UnregisterApp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41864) — Deregister the win32 window class from an SDL_RegisterApp call.
- [`os\SDL_main`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57820) — An app-supplied function for program entry.

### Environment and application properties

Named parameters store environment values, settings and application properties.

| Arguments | Purpose and use |
| --- | --- |
| `env`, `populated` | An SDL environment holds variables; populated selects copying the current process environment on creation. |
| `name`, `envvar`, `value`, `overwrite` | A name selects a variable; a setter stores value, and overwrite permits replacement. APR env_get writes the found value through output value. |
| `pool` | The APR pool owns a returned string-value copy. |

- [`os\SDL_CreateEnvironment`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44612) — Create a set of environment variables
- [`os\SDL_DestroyEnvironment`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45270) — Destroy a set of environment variables.
- [`os\SDL_GetEnvironment`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47186) — Get the process environment.
- [`os\SDL_GetEnvironmentVariable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47197) — Get the value of a variable in the environment.
- [`os\SDL_GetEnvironmentVariables`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47210) — Get all variables in the environment.
- [`os\SDL_SetEnvironmentVariable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54250) — Set the value of a variable in the environment.
- [`os\SDL_UnsetEnvironmentVariable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56517) — Clear a variable from the environment.
- [`os\SDL_getenv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57395) — Get the value of a variable in the environment.
- [`os\SDL_getenv_unsafe`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57407) — Get the value of a variable in the environment.
- [`os\SDL_setenv_unsafe`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58059) — Set the value of a variable in the environment.
- [`os\SDL_unsetenv_unsafe`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58557) — Clear a variable from the environment.
- [`os\apr_env_delete`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6140) — Delete a variable from the environment
- [`os\apr_env_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6153) — Get the value of an environment variable
- [`os\apr_env_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6167) — Set the value of an environment variable
- [`os\gb_set_env`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5377)
- [`os\gb_unset_env`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6217)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

There are no arguments: SDL_GDKSuspendComplete notifies the system that suspend preparation is complete; SDL_GetAndroidJNIEnv returns the current thread’s JNI environment.

- [`os\SDL_GDKSuspendComplete`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41639) — Callback from the application to let the suspend continue.
- [`os\SDL_GetAndroidJNIEnv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46343) — Get the Android Java Native Interface Environment of the current thread.

### Process creation and completion

Start a process with arguments and an environment; separate methods access its streams and wait for completion.

| Arguments | Purpose and use |
| --- | --- |
| `ospmutex`, `pmutex`, `mech`, `cont`, `register_cleanup` | APR converts native and APR process-mutex forms; mech selects the mechanism, cont the pool, and register_cleanup cleanup registration. |
| `dll`, `proc_name` | A GB DLL handle and exported-function name; the result is the found function’s address. |

- [`os\apr_os_proc_mutex_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8102) — Convert the proc mutex from apr type to os specific type
- [`os\apr_os_proc_mutex_get_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8115) — Convert the proc mutex from apr type to os specific type, also providing the mechanism used by the apr mutex.
- [`os\apr_os_proc_mutex_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8129) — Convert the proc mutex from os specific type to apr type
- [`os\apr_os_proc_mutex_put_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8143) — Convert the proc mutex from os specific type to apr type, using the specified mechanism.
- [`os\gb_dll_proc_address`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3594)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

`code` is the process exit code passed to gb_exit.

- [`os\gb_exit`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3655)

<a id="purpose-libraries"></a>
## Dynamic modules

Load a module, locate a named symbol and keep the module loaded while using the returned address.

| Arguments | Purpose and use |
| --- | --- |
| `handle`, `name`, `sofile`, `path`, `ctx`, `pool` | Load opens a dynamic module by path; symbol lookup takes a handle and export name. Pool/ctx owns an APR module. |
| `dso`, `res_handle`, `ressym`, `symname`, `aprdso`, `thedso` | Outputs receive a module/symbol; get/put converts between APR DSO and native handles. |
| `buf`, `bufsize` | Dso_error writes error text into a buffer of the specified byte capacity. |

- [`os\SDL_LoadFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51525) — Look up the address of the named function in a shared object.
- [`os\SDL_LoadObject`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51538) — Dynamically load a shared object.
- [`os\SDL_UnloadObject`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56408) — Unload a shared object from memory.
- [`os\apr_dso_error`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5990) — Report more information when a DSO function fails.
- [`os\apr_dso_load`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6004) — Load a DSO library.
- [`os\apr_dso_sym`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6018) — Load a symbol from a DSO handle.
- [`os\apr_dso_unload`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6032) — Close a DSO library.
- [`os\apr_os_dso_handle_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7939) — convert the apr dso handle into an os specific one
- [`os\apr_os_dso_handle_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7952) — convert the dso handle from os specific to apr

<a id="purpose-platform"></a>
## Platform information

Queries return properties of the current OS, processor and platform resources.

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

| Arguments | Purpose and use |
| --- | --- |
| `displayID`, `adapterIndex`, `outputIndex`, `outUserHandle`, `outTaskQueue` | Display ID selects a monitor; outputs receive native adapter/output indices or a GDK user/task queue. |
| `seconds`, `percent` | SDL_GetPowerInfo writes estimated remaining seconds and charge percent; -1 indicates an unknown estimate. |
| `permission`, `cb`, `userdata`, `command`, `param` | An Android permission request takes a permission name and callback with user data; SendAndroidMessage passes command and param to the platform handler. |
| `message`, `duration`, `gravity`, `xoffset`, `yoffset` | An Android toast takes text, display duration, gravity and pixel offsets. |
| `p`, `a`, `window_title`, `width`, `height`, `window_flags`, `major`, `minor`, `core`, `compatible` | GB platform p is created with allocator a, window size and flags; the OpenGL form also selects version and profile. |
| `str`, `index`, `left_motor`, `right_motor`, `x`, `y` | Clipboard/title takes a string; controller vibration selects an index and motor strengths, and positioning takes coordinates. |
| `fullscreen_desktop`, `show`, `varargs` | `fullscreen_desktop` selects desktop fullscreen mode; `show` controls cursor visibility. `varargs` supplies values for the window-title format string. |

- [`os\SDL_GetAndroidActivity`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46288) — Retrieve the Java instance of the Android activity class.
- [`os\SDL_GetAndroidCachePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46299) — Get the path used for caching data for this Android application.
- [`os\SDL_GetAndroidExternalStoragePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46310) — Get the path used for external storage for this Android application.
- [`os\SDL_GetAndroidExternalStorageState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46321) — Get the current state of external storage for this Android application.
- [`os\SDL_GetAndroidInternalStoragePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46332) — Get the path used for internal storage for this Android application.
- [`os\SDL_GetAndroidSDKVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41654) — Query Android API level of the current device.
- [`os\SDL_GetCPUCacheLineSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41660) — Determine the L1 cache line size of the CPU.
- [`os\SDL_GetDXGIOutputInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46979) — Get the DXGI Adapter and Output indices for the specified display.
- [`os\SDL_GetDirect3D9AdapterIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47064) — Get the D3D9 adapter index that matches the specified display.
- [`os\SDL_GetGDKDefaultUser`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47287) — Gets a reference to the default user handle for GDK.
- [`os\SDL_GetGDKTaskQueue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47299) — Gets a reference to the global async task queue handle for GDK, initializing if needed.
- [`os\SDL_GetPowerInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49007) — Get the current power supply details.
- [`os\SDL_GetRevision`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49594) — Get the code revision of the SDL library that is linked against your program.
- [`os\SDL_GetSIMDAlignment`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41737) — Report the alignment this system needs for SIMD allocations.
- [`os\SDL_GetSystemPageSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41743) — Report the size of a page of memory.
- [`os\SDL_GetSystemRAM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41749) — Get the amount of RAM configured in the system.
- [`os\SDL_GetVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41755) — Get the version of SDL that is linked against your program.
- [`os\SDL_HasARMSIMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50813) — Determine whether the CPU has ARM SIMD (ARMv6) features.
- [`os\SDL_HasAVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50824) — Determine whether the CPU has AVX features.
- [`os\SDL_HasAVX2`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50835) — Determine whether the CPU has AVX2 features.
- [`os\SDL_HasAVX512F`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50846) — Determine whether the CPU has AVX-512F (foundation) features.
- [`os\SDL_HasAltiVec`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50857) — Determine whether the CPU has AltiVec features.
- [`os\SDL_HasLASX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50961) — Determine whether the CPU has LASX (LOONGARCH SIMD) features.
- [`os\SDL_HasLSX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50972) — Determine whether the CPU has LSX (LOONGARCH SIMD) features.
- [`os\SDL_HasMMX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50983) — Determine whether the CPU has MMX features.
- [`os\SDL_HasNEON`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51005) — Determine whether the CPU has NEON (ARM SIMD) features.
- [`os\SDL_HasSSE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51066) — Determine whether the CPU has SSE features.
- [`os\SDL_HasSSE2`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51077) — Determine whether the CPU has SSE2 features.
- [`os\SDL_HasSSE3`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51088) — Determine whether the CPU has SSE3 features.
- [`os\SDL_HasSSE41`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51099) — Determine whether the CPU has SSE4.1 features.
- [`os\SDL_HasSSE42`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51110) — Determine whether the CPU has SSE4.2 features.
- [`os\SDL_RequestAndroidPermission`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53587) — Request permissions at runtime, asynchronously.
- [`os\SDL_SendAndroidBackButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41841) — Trigger the Android system back button behavior.
- [`os\SDL_SendAndroidMessage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53912) — Send a user command to SDLActivity.
- [`os\SDL_ShowAndroidToast`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55814) — Shows an Android toast notification.
- [`os\gb_platform_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4614)
- [`os\gb_platform_display`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4626)
- [`os\gb_platform_get_clipboard_text`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4638)
- [`os\gb_platform_has_clipboard_text`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4651)
- [`os\gb_platform_hide_window`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4663)
- [`os\gb_platform_init_with_opengl`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4675)
- [`os\gb_platform_init_with_software`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4695)
- [`os\gb_platform_make_opengl_context_current`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4711)
- [`os\gb_platform_set_clipboard_text`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4723)
- [`os\gb_platform_set_controller_vibration`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4736)
- [`os\gb_platform_set_mouse_position`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4751)
- [`os\gb_platform_set_window_position`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4765)
- [`os\gb_platform_set_window_title`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4779)
- [`os\gb_platform_show_cursor`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4793)
- [`os\gb_platform_show_window`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4806)
- [`os\gb_platform_toggle_borderless`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4818)
- [`os\gb_platform_toggle_fullscreen`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4830)
- [`os\gb_platform_update`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4843)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

| Arguments | Purpose and use |
| --- | --- |
| `threadID`, `priority`, `sdlPriority`, `schedPolicy` | A Linux thread ID selects a thread; priority/policy configures the native scheduler, while sdlPriority supplies the SDL priority for the corresponding function. |
| `callback`, `userdata`, `window`, `interval`, `callbackParam`, `enabled` | Platform hooks take a callback and user data; an iOS animation callback is associated with a window and frame interval. Enabled controls the iOS event pump. |
| `pvsn`, `x` | APR version writes its version into pvsn; gb_is_power_of_two tests integer x. |

- [`os\SDL_GetSandbox`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49605) — Get the application sandbox environment, if any.
- [`os\SDL_IsChromebook`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51321) — Query if the application is running on a Chromebook.
- [`os\SDL_IsDeXMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51332) — Query if the application is running on a Samsung DeX docking station.
- [`os\SDL_IsTV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51401) — Query if the current device is a TV.
- [`os\SDL_IsTablet`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51412) — Query if the current device is a tablet.
- [`os\SDL_SetLinuxThreadPriority`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54715) — Sets the UNIX nice value for a thread.
- [`os\SDL_SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54728) — Sets the priority (not nice level) and scheduling policy for a thread.
- [`os\SDL_SetWindowsMessageHook`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55737) — Set a callback for every Windows message, run before TranslateMessage().
- [`os\SDL_SetX11EventHook`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55750) — Set a callback for every X11 event.
- [`os\SDL_SetiOSAnimationCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55763)
- [`os\SDL_SetiOSEventPump`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55778) — Use this function to enable or disable the SDL event pump on Apple iOS.
- [`os\apr_version`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12477)
- [`os\apu_version`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7198)
- [`os\gb_is_power_of_two`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4282)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`flags` is an SDL_INIT_* bitmask; the selected subsystems are initialized or shut down.

- [`os\SDL_InitSubSystem`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51257) — Compatibility function to initialize the SDL library.
- [`os\SDL_QuitSubSystem`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52528) — Shut down specific SDL subsystems.

### Application lifecycle

Entry points and notifications connect application startup, event handling and shutdown.

There are no arguments; each function notifies SDL of the application-lifecycle event named by that function.

- [`os\SDL_OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41776) — Let iOS apps with external event handling report onApplicationDidChangeStatusBarOrientation.
- [`os\SDL_OnApplicationDidEnterBackground`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41781) — Let iOS apps with external event handling report onApplicationDidEnterBackground.
- [`os\SDL_OnApplicationDidEnterForeground`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41786) — Let iOS apps with external event handling report onApplicationDidBecomeActive.
- [`os\SDL_OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41791) — Let iOS apps with external event handling report onApplicationDidReceiveMemoryWarning.
- [`os\SDL_OnApplicationWillEnterBackground`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41796) — Let iOS apps with external event handling report onApplicationWillResignActive.
- [`os\SDL_OnApplicationWillEnterForeground`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41801) — Let iOS apps with external event handling report onApplicationWillEnterForeground.
- [`os\SDL_OnApplicationWillTerminate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41806) — Let iOS apps with external event handling report onApplicationWillTerminate.

### Characters, strings and conversions

Supporting functions compare and convert textual values.

There are no arguments; the result is the APR or APR-util version string.

- [`os\apr_version_string`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12489)
- [`os\apu_version_string`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7210)

<a id="purpose-timing"></a>
## Time, delays and scheduling

These functions handle time and waiting; units and clock kinds are defined by each method contract.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `value`, `priority` | An SDL hint takes a name, value and replacement priority. |
| `ostime`, `aprtime`, `cont` | APR native-time get/put converts between native and APR time; cont owns a created representation. |
| `ms` | Gb_sleep_ms takes a delay in milliseconds; yield and utc_time_now take no arguments. |

- [`os\SDL_SetHintWithPriority`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54573) — Set a hint with a specific priority.
- [`os\apr_os_exp_time_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7966) — Get the exploded time in the platforms native format.
- [`os\apr_os_exp_time_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7979) — Put the exploded time in the APR format.
- [`os\apr_os_imp_time_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8034) — Get the imploded time in the platforms native format.
- [`os\apr_os_imp_time_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8047) — Put the imploded time in the APR format.
- [`os\gb_sleep_ms`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5415)
- [`os\gb_utc_time_now`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6229)
- [`os\gb_yield`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6457)
- [`os\gb_yield_thread`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6468)

<a id="purpose-hooks"></a>
## Signals, events and callbacks

Register a handler for an event or parameter change and remove the registration before its data becomes unavailable.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `value`, `default_value`, `callback`, `userdata` | An SDL hint is selected by name; a callback receives changes with user data, and default_value is used for boolean lookup. |
| `fmt`, `varargs`, `ap`, `statcode`, `buf`, `bufsize` | SetError formats error text; apr_strerror converts statcode to a string with explicit byte capacity. |
| `szName`, `szHookName`, `pfn`, `nOrder`, `aszPre`, `aszSucc`, `aHooks` | APR hooks are registered by name with a function, order and before/after dependencies; aHooks selects the collection to sort. |

- [`os\SDL_AddHintCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43464) — Add a function to watch a particular hint.
- [`os\SDL_GetHint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48086) — Get the value of a hint.
- [`os\SDL_GetHintBoolean`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48098) — Get the boolean value of a hint variable.
- [`os\SDL_RemoveHintCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53087) — Remove a function watching a particular hint.
- [`os\SDL_ResetHint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53601) — Reset a hint to the default value.
- [`os\SDL_ResetHints`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41826) — Reset all hints to the default values.
- [`os\SDL_SetError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54265) — Set the SDL error message for the current thread.
- [`os\SDL_SetErrorV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54278) — Set the SDL error message for the current thread.
- [`os\SDL_SetHint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54560) — Set a hint with normal priority.
- [`os\apr_hook_debug_show`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4783) — Print all of the information about the current hook.
- [`os\apr_hook_deregister_all`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4797) — Remove all currently registered functions.
- [`os\apr_hook_sort_all`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4808) — Sort all of the registered functions for a given hook.
- [`os\apr_hook_sort_register`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4819) — Register a hook function to be sorted.
- [`os\apr_optional_hook_add`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5497)
- [`os\apr_optional_hook_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5513)
- [`os\apr_strerror`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11336)

<a id="purpose-initialization"></a>
## Initialization and shutdown

Initialization creates shared application resources; shutdown releases them after dependent operations stop.

### Environment and application properties

Named parameters store environment values, settings and application properties.

`appname`, `appversion`, `appidentifier` supply basic application metadata. For an individual property, `name` selects the key and `value` supplies its value; the getter returns the stored string.

- [`os\SDL_GetAppMetadataProperty`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46354) — Get metadata about your app.
- [`os\SDL_SetAppMetadata`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53969) — Specify basic metadata about your app.
- [`os\SDL_SetAppMetadataProperty`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53983) — Specify metadata about your app through a set of properties.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `flags`, `argc`, `argv`, `env` | SDL flags selects subsystems; APR app init takes argv/environment and updates parameters for platform startup. |
| `a`, `core`, `thread` | GB affinity a holds CPU topology; core/thread selects an available hardware thread for affinity. |

- [`os\SDL_Init`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51233) — Initialize the SDL library.
- [`os\SDL_Quit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41816) — Clean up all initialized subsystems.
- [`os\SDL_WasInit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56930) — Get a mask of the specified subsystems which are currently initialized.
- [`os\apr_app_initialize`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5157) — Set up an application with normalized argc, argv (and optionally env) in order to deal with platform-specific oddities, such as Win32 services, code pages and signals.
- [`os\apr_initialize`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7658) — Setup any APR internal data structures.
- [`os\apr_terminate`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11719) — Tear down any APR internal data structures which aren't torn down automatically. apr_terminate must be called once for every call to apr_initialize() or apr_app_initialize(). @remark An APR program must call this function at termination once it has stopped using APR services.
- [`os\apr_terminate2`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11730) — Tear down any APR internal data structures which aren't torn down automatically, same as apr_terminate() @remark An APR program must call either the apr_terminate() or apr_terminate2 function once it it has finished using APR services.
- [`os\gb_affinity_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2680)
- [`os\gb_affinity_set`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2692)
- [`os\gb_affinity_thread_count_for_core`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2706)

### LDAP directories

LDAP context and options prepare a connection and parse directory-service addresses.

| Arguments | Meaning and use |
| --- | --- |
| `pool`, `ldap` | APR pool and LDAP connection. `init` writes the new connection through `ldap`; get/set-option use an existing handle. |
| `hostname`, `portno`, `secure` | Server, port number and `APR_LDAP_*` security mode. |
| `option`, `invalue`, `outvalue` | Option identifier; set reads `invalue`, while get writes `outvalue`. The option determines the value type. |
| `cert_auth_file`, `cert_file_type` | Trusted-CA file and certificate type/format for TLS setup. |
| `result_err` | Output result/error description allocated from the pool. |

- [`os\apr_ldap_get_option`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4832) — APR LDAP get option function
- [`os\apr_ldap_info`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4848) — APR LDAP info function
- [`os\apr_ldap_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4861) — APR LDAP initialise function
- [`os\apr_ldap_rebind_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4929) — APR LDAP initialize rebind lock
- [`os\apr_ldap_set_option`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4953) — APR LDAP set option function
- [`os\apr_ldap_ssl_deinit`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4969) — APR LDAP SSL De-Initialise function
- [`os\apr_ldap_ssl_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4980)

### Ordered storage and lookup

A skip list retains elements under a comparison order and supports lookup, insertion and deletion.

| Arguments | Purpose and use |
| --- | --- |
| `sl`, `p`, `to` | Sl is the skiplist; init creates it in pool p, and preheight takes integer to. |
| `XXX1`, `XXX2`, `myfree` | XXX1/XXX2 are APR comparator functions for element order and lookup; myfree is called for a released element. |

- [`os\apr_skiplist_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10474) — Remove each element from the skip list.
- [`os\apr_skiplist_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10565) — Allocate a new skip list
- [`os\apr_skiplist_set_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10795) — Set the comparison functions to be used for searching the skip list.
- [`os\apr_skiplist_set_preheight`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10809) — Set a predefined maximum height for the skip list.

### Characters, strings and conversions

Supporting functions compare and convert textual values.

`a` is the gbAffinity whose resources are released by gb_affinity_destroy.

- [`os\gb_affinity_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2668)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

`mask` is a 64-bit integer; the result is its number of set bits.

- [`os\gb_count_set_bits`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3516)

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

`s` is a gbScratchMemory; `start` and `size` supply an external memory region and its byte length for the scratch allocator.

- [`os\gb_scratch_memory_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5289)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

`modes` is an output gbVideoMode array, and `max_mode_count` is its element capacity. Get_fullscreen_modes returns the number of written modes; get_desktop takes no arguments and returns the desktop mode.

- [`os\gb_video_mode_get_desktop`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6345)
- [`os\gb_video_mode_get_fullscreen_modes`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6356)

<a id="purpose-support"></a>
## System support operations

Supporting families handle logging, environment values and value conversions.

### Logging and error messages

A category and priority characterize a log entry; an error message describes the latest operation failure.

| Arguments | Purpose and use |
| --- | --- |
| `category`, `priority`, `fmt`, `varargs`, `ap` | Log takes a category, level and format string with arguments; SetLogPriority sets a category’s message filter. |
| `prefix`, `callback`, `userdata` | Prefix supplies a level string; callback/userdata sets or retrieves the log-output function. |

- [`os\SDL_Log`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51744) — Log a message with SDL_LOG_CATEGORY_APPLICATION and SDL_LOG_PRIORITY_INFO.
- [`os\SDL_LogCritical`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51757) — Log a message with SDL_LOG_PRIORITY_CRITICAL.
- [`os\SDL_LogDebug`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51771) — Log a message with SDL_LOG_PRIORITY_DEBUG.
- [`os\SDL_LogInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51799) — Log a message with SDL_LOG_PRIORITY_INFO.
- [`os\SDL_LogMessage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51813) — Log a message with the specified category and priority.
- [`os\SDL_LogMessageV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51828) — Log a message with the specified category and priority.
- [`os\SDL_LogTrace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51843) — Log a message with SDL_LOG_PRIORITY_TRACE.
- [`os\SDL_LogVerbose`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51857) — Log a message with SDL_LOG_PRIORITY_VERBOSE.
- [`os\SDL_LogWarn`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51871) — Log a message with SDL_LOG_PRIORITY_WARN.
- [`os\SDL_GetNumLogicalCPUCores`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41719) — Get the number of logical CPU cores available.
- [`os\SDL_GetLogPriority`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48630) — Get the priority of a particular log category.
- [`os\SDL_SetLogPriority`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54767) — Set the priority of a particular log category.
- [`os\SDL_SetLogPriorityPrefix`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54780) — Set the text prepended to log messages of a given priority.
- [`os\SDL_ClearError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44122) — Clear any previous error message for this thread.
- [`os\SDL_GetError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47222) — Retrieve a message about the last error that occurred on the current thread.
- [`os\SDL_LogError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51785) — Log a message with SDL_LOG_PRIORITY_ERROR.
- [`os\SDL_OutOfMemory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52240) — Set an error indicating that memory allocation failed.
- [`os\SDL_GetDefaultLogOutputFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47028) — Get the default log output function.
- [`os\SDL_GetLogOutputFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48617) — Get the current log output function.
- [`os\SDL_ResetLogPriorities`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41836) — Reset all priorities to default.
- [`os\SDL_SetLogOutputFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54742) — Replace the default log output function with one of your own.
- [`os\SDL_SetLogPriorities`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54755) — Set the priority of all log categories.

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

| Arguments | Purpose and use |
| --- | --- |
| `szName`, `pfn`, `dll`, `filepath` | A name selects a registered dynamic function; DLL load/unload takes a path or handle. |
| `ptr`, `alignment`, `bytes`, `begin`, `end`, `lead_size`, `size` | Pointer arithmetic and alignment use byte offsets; memory/VM operations take a span address and length. |
| `base`, `count`, `key`, `compare_proc` | Binary search/reverse/shuffle takes an array, element count and element size; search additionally takes a key and comparator. |
| `a`, `old_size`, `new_size`, `buf`, `length`, `s`, `c`, `n` | Resize uses allocator a and old/new byte sizes; random fills buf, and memchr searches for byte c in n bytes of s. |
| `i`, `is_down`, `prefix`, `condition`, `file`, `line`, `msg`, `varargs` | Endian swap takes integer i; key_state_update takes the new press state. The assert handler takes a condition, location and message. |
| `vm` | The gb virtual-memory region to purge or trim. `lead_size` and `size` give the retained region’s offset and size in bytes. |

- [`os\apr_dynamic_fn_register`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4758)
- [`os\apr_dynamic_fn_retrieve`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4771)
- [`os\apr_generate_random_bytes`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7168)
- [`os\gb_align_forward`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2719)
- [`os\gb_assert_handler`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2963)
- [`os\gb_binary_search`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3364)
- [`os\gb_default_resize_align`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3554)
- [`os\gb_dll_load`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3582)
- [`os\gb_dll_unload`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3607)
- [`os\gb_endian_swap16`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3619)
- [`os\gb_endian_swap32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3631)
- [`os\gb_endian_swap64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3643)
- [`os\gb_key_state_update`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4294)
- [`os\gb_lfence`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4307)
- [`os\gb_mfence`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4416)
- [`os\gb_pointer_add`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4855)
- [`os\gb_pointer_add_const`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4868)
- [`os\gb_pointer_diff`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4881)
- [`os\gb_pointer_sub`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4894)
- [`os\gb_pointer_sub_const`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4907)
- [`os\gb_rdtsc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5203)
- [`os\gb_reverse`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5245)
- [`os\gb_sfence`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5390)
- [`os\gb_shuffle`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5401)
- [`os\gb_vm_purge`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6431)
- [`os\gb_vm_trim`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6443)
- [`os\gb_zero_size`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6479)
- [`os\memchr`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12544)

### Users and groups

User or group identifiers and names are converted using operating-system information.

| Arguments | Meaning and use |
| --- | --- |
| `userid`, `groupid`, `username`, `groupname` | User/group identifiers and names. `*_get` finds an ID by name, `*_name_get` returns a name by ID, and `uid_current` outputs the current user/group IDs. |
| `dirname`, `p` | `dirname` receives the named user’s home directory; output strings are allocated from APR pool `p`. |
| `left`, `right` | Two identifiers of the same kind to compare. |

- [`os\apr_gid_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7267)
- [`os\apr_gid_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7280) — Get the groupid for a specified group name
- [`os\apr_gid_name_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7294) — Get the group name for a specified groupid
- [`os\apr_uid_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12358)
- [`os\apr_uid_current`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12371) — Get the userid (and groupid) of the calling process
- [`os\apr_uid_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12385) — Get the userid (and groupid) for the specified username
- [`os\apr_uid_homepath_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12400) — Get the home directory for the named user
- [`os\apr_uid_name_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12414) — Get the user name for a specified userid

### LDAP directories

LDAP context and options prepare a connection and parse directory-service addresses.

| Arguments | Meaning and use |
| --- | --- |
| `url`, `url_in`, `ludpp` | Input LDAP URL; parse functions write its parsed descriptor through `ludpp`. |
| `ld`, `bindDN`, `bindPW` | LDAP connection and bind name/password for rebinding when following a referral. |
| `pool`, `result_err` | APR pool for created data and output result/error details. |

- [`os\apr_ldap_is_ldap_url`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4878) — Is this URL an ldap url? ldap://
- [`os\apr_ldap_is_ldapi_url`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4890) — Is this URL an ldap socket url? ldapi://
- [`os\apr_ldap_is_ldaps_url`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4902) — Is this URL an SSL ldap url? ldaps://
- [`os\apr_ldap_rebind_add`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4914) — APR LDAP rebind_add function
- [`os\apr_ldap_rebind_remove`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4941) — APR LDAP rebind_remove function
- [`os\apr_ldap_url_parse`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4995) — Parse an LDAP URL.
- [`os\apr_ldap_url_parse_ext`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5010) — Parse an LDAP URL.

### Platform handles

Conversions associate a portable resource representation with its platform handle.

| Arguments | Purpose and use |
| --- | --- |
| `thedir`, `dir`, `thefile`, `file`, `thesock`, `sock`, `apr_sock`, `os_sock_info` | APR get/put converts file/directory/socket handles between APR and the native OS. Make takes a native-socket description. |
| `ospmutex`, `pmutex`, `osshm`, `shm`, `thethd`, `thd`, `thekey`, `key` | Corresponding pairs represent a process mutex, shared memory, thread and thread-local key. |
| `pool`, `cont`, `flags`, `register_cleanup` | A pool owns the wrapper; flags select file behavior, and register_cleanup selects cleanup when the pool ends. |
| `tid1`, `tid2`, `uuid_data` | Thread_equal compares two native thread IDs; uuid_data receives a 16-byte UUID. |

- [`os\apr_os_default_encoding`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7900) — Get the name of the system default character set.
- [`os\apr_os_dir_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7912) — convert the dir from apr type to os specific type.
- [`os\apr_os_dir_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7925) — convert the dir from os specific type to apr type.
- [`os\apr_os_file_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7993) — convert the file from apr type to os specific type.
- [`os\apr_os_file_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8006)
- [`os\apr_os_global_mutex_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8021)
- [`os\apr_os_locale_encoding`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8061) — Get the name of the current locale character set.
- [`os\apr_os_pipe_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8073) — convert the file from os specific type to apr type.
- [`os\apr_os_pipe_put_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8087) — convert the file from os specific type to apr type.
- [`os\apr_os_shm_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8159) — convert the shm from apr type to os specific type.
- [`os\apr_os_shm_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8172) — convert the shared memory from os specific type to apr type.
- [`os\apr_os_sock_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8186) — Convert the socket from an apr type to an OS specific socket
- [`os\apr_os_sock_make`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8199) — Create a socket from an existing descriptor and local and remote socket addresses.
- [`os\apr_os_sock_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8213) — Convert a socket from the os specific type to the APR type.
- [`os\apr_os_thread_current`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8227) — Get the thread ID
- [`os\apr_os_thread_equal`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8238) — Compare two thread id's
- [`os\apr_os_thread_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8251) — convert the thread to os specific type from apr type.
- [`os\apr_os_thread_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8264) — convert the thread from os specific type to apr type.
- [`os\apr_os_threadkey_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8278)
- [`os\apr_os_threadkey_put`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8291)
- [`os\apr_os_uuid_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8305)

### Ordered storage and lookup

A skip list retains elements under a comparison order and supports lookup, insertion and deletion.

| Arguments | Meaning and use |
| --- | --- |
| `sl`, `data` | Skip list and element to add or lookup/removal key. The list’s comparison functions define element ordering. |
| `comp`, `func`, `XXX1`, `XXX2` | Comparison functions. `XXX1/XXX2` define an additional index; `find_compare` uses `func` for lookup comparison. |
| `iter` | List node; lookup writes the found node through `iter`, and next/previous update the current position. `element/remove_node` take the node itself. |
| `myfree` | Callback to release removed element data. |
| `mem`, `size` | Memory block and byte size for allocation/release through the skip list. |
| `sl1`, `sl2` | Lists to merge: elements move into `sl1`, leaving `sl2` empty. |

- [`os\apr_skiplist_add`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10420) — Add an element into the skip list using the existing comparison function allowing for duplicates.
- [`os\apr_skiplist_add_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10433) — Add an element into the skip list using the specified comparison function allowing for duplicates.
- [`os\apr_skiplist_add_index`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10447) — Set the indexing functions to the specified comparison functions and rebuild the index.
- [`os\apr_skiplist_alloc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10461) — Allocate memory using the same mechanism as the skip list.
- [`os\apr_skiplist_element`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10487)
- [`os\apr_skiplist_find`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10499)
- [`os\apr_skiplist_find_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10513)
- [`os\apr_skiplist_free`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10528) — Free memory using the same mechanism as the skip list.
- [`os\apr_skiplist_getlist`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10541)
- [`os\apr_skiplist_height`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10553)
- [`os\apr_skiplist_insert`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10578) — Insert an element into the skip list using the existing comparison function if it does not already exist.
- [`os\apr_skiplist_insert_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10591) — Insert an element into the skip list using the specified comparison function if it does not already exist.
- [`os\apr_skiplist_last`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10605)
- [`os\apr_skiplist_last_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10619)
- [`os\apr_skiplist_merge`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10634) — Merge two skip lists.
- [`os\apr_skiplist_next`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10647)
- [`os\apr_skiplist_peek`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10660)
- [`os\apr_skiplist_pop`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10672)
- [`os\apr_skiplist_preheight`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10685)
- [`os\apr_skiplist_previous`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10697)
- [`os\apr_skiplist_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10710)
- [`os\apr_skiplist_remove_all`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10724) — Remove all elements from the skip list.
- [`os\apr_skiplist_remove_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10737)
- [`os\apr_skiplist_remove_node`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10752) — Remove a node from the skip list.
- [`os\apr_skiplist_replace`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10766) — Add an element into the skip list using the existing comparison function removing the existing duplicates.
- [`os\apr_skiplist_replace_compare`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10780) — Add an element into the skip list using the specified comparison function removing the existing duplicates.
- [`os\apr_skiplist_size`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10822)

### Characters, strings and conversions

Supporting functions compare and convert textual values.

| Arguments | Purpose and use |
| --- | --- |
| `str`, `string`, `c`, `value`, `base` | Character helpers take a character code; first/last occurrence searches for c in str. Integer-to-string takes a number and radix base. |
| `buffer`, `len` | UCS-2 → UTF-8 writes buffer with byte capacity len. |
| `a`, `b`, `n` | Case-insensitive comparison takes two strings; n limits comparison to their first n bytes. |

- [`os\gb_char_first_occurence`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3406)
- [`os\gb_char_is_alpha`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3419)
- [`os\gb_char_is_alphanumeric`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3431)
- [`os\gb_char_is_digit`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3443)
- [`os\gb_char_is_hex_digit`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3455)
- [`os\gb_char_is_space`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3467)
- [`os\gb_char_last_occurence`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3479)
- [`os\gb_char_to_lower`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3492)
- [`os\gb_char_to_upper`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3504)
- [`os\gb_digit_to_int`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3570)
- [`os\gb_hex_digit_to_int`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4216)
- [`os\gb_i64_to_str`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4228)
- [`os\gb_u64_to_str`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6177)
- [`os\gb_ucs2_to_utf8`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6191)
- [`os\gb_ucs2_to_utf8_buf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6205)
- [`os\strcasecmp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12558)
- [`os\strncasecmp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12571)

<a id="example-capi_c74dca6e262e96e0"></a>
#### Example: `os\gb_char_to_lower`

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

[LMX example](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx#L62)


### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `arena`, `tmp_mem` | Scratch memory or an arena selects temporary storage; begin returns checkpoint tmp_mem, and end releases allocations made after it. |
| `allocator_data`, `type`, `size`, `alignment`, `old_memory`, `old_size`, `flags` | The allocator callback takes the operation type, byte size/alignment and the old allocation for resize. |
| `addr`, `vm`, `ptr` | VM alloc/free takes a requested address/mapping description; scratch is_in_use checks whether ptr belongs to an active scratch allocation. |

- [`os\gb_scratch_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5259)
- [`os\gb_scratch_allocator_proc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5271)
- [`os\gb_scratch_memory_is_in_use`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5303)
- [`os\gb_temp_arena_memory_begin`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6041)
- [`os\gb_temp_arena_memory_end`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6053)
- [`os\gb_vm_alloc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6406)
- [`os\gb_vm_free`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6419)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

| Arguments | Purpose and use |
| --- | --- |
| `width`, `height`, `bits_per_pixel` | Pixel dimensions and bits per pixel form a gbVideoMode value. |
| `mode` | A gbVideoMode value is passed to the mode-availability check. |

- [`os\gb_video_mode`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6331)
- [`os\gb_video_mode_is_valid`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6369)

[All operator groups](../operators.en.md)
