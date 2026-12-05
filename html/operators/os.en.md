# Operating system

Operating system — the Apache APR, Apache APR-util, gb and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os`.

System operations expose processes, environment settings, platform information and application resources. Choose a section by resource: loading a module, running a process, logging and time each have their own setup and completion steps.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L2139) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L16) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L1683) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L7492) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`os\AppEvent`](../../docs/core_catalog/bindings/os.lm2#L8163) — App-implemented event entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\AppInit`](../../docs/core_catalog/bindings/os.lm2#L7811) — App-implemented initial entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\AppIterate`](../../docs/core_catalog/bindings/os.lm2#L8152) — App-implemented iteration entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\AppQuit`](../../docs/core_catalog/bindings/os.lm2#L7853) — App-implemented deinit entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\EnterAppMainCallbacks`](../../docs/core_catalog/bindings/os.lm2#L7547) — An entry point for SDL's use in SDL_MAIN_USE_CALLBACKS.
- [`os\IsMainThread`](../../docs/core_catalog/bindings/os.lm2#L8068)
- [`os\RegisterApp`](../../docs/core_catalog/bindings/os.lm2#L7866) — Register a win32 window class for SDL's use.
- [`os\RunApp`](../../docs/core_catalog/bindings/os.lm2#L7561) — Initializes and launches an SDL application, by doing platform-specific initialization before calling your mainFunction and cleanups after it returns, if that is needed for a specific platform, otherwise it just calls mainFunction.
- [`os\RunOnMainThread`](../../docs/core_catalog/bindings/os.lm2#L7679) — Call a function on the main thread during event processing.
- [`os\SetMainReady`](../../docs/core_catalog/bindings/os.lm2#L8370) — Circumvent failure of SDL_Init() when not using SDL_main() as an entry point.
- [`os\UnregisterApp`](../../docs/core_catalog/bindings/os.lm2#L8372) — Deregister the win32 window class from an SDL_RegisterApp call.
- [`os\main`](../../docs/core_catalog/bindings/os.lm2#L7531) — An app-supplied function for program entry.

### Environment and application properties

Named parameters store environment values, settings and application properties.

| Arguments | Purpose and use |
| --- | --- |
| `env`, `populated` | An SDL environment holds variables; populated selects copying the current process environment on creation. |
| `name`, `envvar`, `value`, `overwrite` | A name selects a variable; a setter stores value, and overwrite permits replacement. APR env_get writes the found value through output value. |
| `pool` | The APR pool owns a returned string-value copy. |

- [`os\CreateEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7508) — Create a set of environment variables
- [`os\DestroyEnvironment`](../../docs/core_catalog/bindings/os.lm2#L8184) — Destroy a set of environment variables.
- [`os\GetEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7968) — Get the process environment.
- [`os\GetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L8200) — Get the value of a variable in the environment.
- [`os\GetEnvironmentVariables`](../../docs/core_catalog/bindings/os.lm2#L8189) — Get all variables in the environment.
- [`os\SetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7906) — Set the value of a variable in the environment.
- [`os\UnsetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L8205) — Clear a variable from the environment.
- [`os\getenv`](../../docs/core_catalog/bindings/os.lm2#L8251) — Get the value of a variable in the environment.
- [`os\getenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L8256) — Get the value of a variable in the environment.
- [`os\setenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7879) — Set the value of a variable in the environment.
- [`os\unsetenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L8261) — Clear a variable from the environment.
- [`os\env_delete`](../../docs/core_catalog/bindings/os.lm2#L469) — Delete a variable from the environment
- [`os\env_get`](../../docs/core_catalog/bindings/os.lm2#L903) — Get the value of an environment variable
- [`os\env_set`](../../docs/core_catalog/bindings/os.lm2#L481) — Set the value of an environment variable
- [`os\set_env`](../../docs/core_catalog/bindings/os.lm2#L2802)
- [`os\unset_env`](../../docs/core_catalog/bindings/os.lm2#L2791)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

There are no arguments: SDL_GDKSuspendComplete notifies the system that suspend preparation is complete; SDL_GetAndroidJNIEnv returns the current thread’s JNI environment.

- [`os\GDKSuspendComplete`](../../docs/core_catalog/bindings/os.lm2#L8346) — Callback from the application to let the suspend continue.
- [`os\GetAndroidJNIEnv`](../../docs/core_catalog/bindings/os.lm2#L7958) — Get the Android Java Native Interface Environment of the current thread.

### Process creation and completion

Start a process with arguments and an environment; separate methods access its streams and wait for completion.

| Arguments | Purpose and use |
| --- | --- |
| `ospmutex`, `pmutex`, `mech`, `cont`, `register_cleanup` | APR converts native and APR process-mutex forms; mech selects the mechanism, cont the pool, and register_cleanup cleanup registration. |
| `dll`, `proc_name` | A GB DLL handle and exported-function name; the result is the found function’s address. |

- [`os\os_proc_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L553) — Convert the proc mutex from apr type to os specific type
- [`os\os_proc_mutex_get_ex`](../../docs/core_catalog/bindings/os.lm2#L565) — Convert the proc mutex from apr type to os specific type, also providing the mechanism used by the apr mutex.
- [`os\os_proc_mutex_put`](../../docs/core_catalog/bindings/os.lm2#L604) — Convert the proc mutex from os specific type to apr type
- [`os\os_proc_mutex_put_ex`](../../docs/core_catalog/bindings/os.lm2#L273) — Convert the proc mutex from os specific type to apr type, using the specified mechanism.
- [`os\dll_proc_address`](../../docs/core_catalog/bindings/os.lm2#L2210)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

`code` is the process exit code passed to gb_exit.

- [`os\exit`](../../docs/core_catalog/bindings/os.lm2#L2637)

<a id="purpose-libraries"></a>
## Dynamic modules

Load a module, locate a named symbol and keep the module loaded while using the returned address.

| Arguments | Purpose and use |
| --- | --- |
| `handle`, `name`, `sofile`, `path`, `ctx`, `pool` | Load opens a dynamic module by path; symbol lookup takes a handle and export name. Pool/ctx owns an APR module. |
| `dso`, `res_handle`, `ressym`, `symname`, `aprdso`, `thedso` | Outputs receive a module/symbol; get/put converts between APR DSO and native handles. |
| `buf`, `bufsize` | Dso_error writes error text into a buffer of the specified byte capacity. |

- [`os\LoadFunction`](../../docs/core_catalog/bindings/os.lm2#L8226) — Look up the address of the named function in a shared object.
- [`os\LoadObject`](../../docs/core_catalog/bindings/os.lm2#L8318) — Dynamically load a shared object.
- [`os\UnloadObject`](../../docs/core_catalog/bindings/os.lm2#L8215) — Unload a shared object from memory.
- [`os\dso_error`](../../docs/core_catalog/bindings/os.lm2#L212) — Report more information when a DSO function fails.
- [`os\dso_load`](../../docs/core_catalog/bindings/os.lm2#L641) — Load a DSO library.
- [`os\dso_sym`](../../docs/core_catalog/bindings/os.lm2#L653) — Load a symbol from a DSO handle.
- [`os\dso_unload`](../../docs/core_catalog/bindings/os.lm2#L515) — Close a DSO library.
- [`os\os_dso_handle_get`](../../docs/core_catalog/bindings/os.lm2#L458) — convert the apr dso handle into an os specific one
- [`os\os_dso_handle_put`](../../docs/core_catalog/bindings/os.lm2#L114) — convert the dso handle from os specific to apr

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

- [`os\GetAndroidActivity`](../../docs/core_catalog/bindings/os.lm2#L7933) — Retrieve the Java instance of the Android activity class.
- [`os\GetAndroidCachePath`](../../docs/core_catalog/bindings/os.lm2#L7938) — Get the path used for caching data for this Android application.
- [`os\GetAndroidExternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7943) — Get the path used for external storage for this Android application.
- [`os\GetAndroidExternalStorageState`](../../docs/core_catalog/bindings/os.lm2#L7948) — Get the current state of external storage for this Android application.
- [`os\GetAndroidInternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7953) — Get the path used for internal storage for this Android application.
- [`os\GetAndroidSDKVersion`](../../docs/core_catalog/bindings/os.lm2#L8327) — Query Android API level of the current device.
- [`os\GetCPUCacheLineSize`](../../docs/core_catalog/bindings/os.lm2#L8329) — Determine the L1 cache line size of the CPU.
- [`os\GetDXGIOutputInfo`](../../docs/core_catalog/bindings/os.lm2#L7740) — Get the DXGI Adapter and Output indices for the specified display.
- [`os\GetDirect3D9AdapterIndex`](../../docs/core_catalog/bindings/os.lm2#L8094) — Get the D3D9 adapter index that matches the specified display.
- [`os\GetGDKDefaultUser`](../../docs/core_catalog/bindings/os.lm2#L8297) — Gets a reference to the default user handle for GDK.
- [`os\GetGDKTaskQueue`](../../docs/core_catalog/bindings/os.lm2#L8287) — Gets a reference to the global async task queue handle for GDK, initializing if needed.
- [`os\GetPowerInfo`](../../docs/core_catalog/bindings/os.lm2#L8308) — Get the current power supply details.
- [`os\GetRevision`](../../docs/core_catalog/bindings/os.lm2#L7978) — Get the code revision of the SDL library that is linked against your program.
- [`os\GetSIMDAlignment`](../../docs/core_catalog/bindings/os.lm2#L8342) — Report the alignment this system needs for SIMD allocations.
- [`os\GetSystemPageSize`](../../docs/core_catalog/bindings/os.lm2#L8333) — Report the size of a page of memory.
- [`os\GetSystemRAM`](../../docs/core_catalog/bindings/os.lm2#L8335) — Get the amount of RAM configured in the system.
- [`os\GetVersion`](../../docs/core_catalog/bindings/os.lm2#L8337) — Get the version of SDL that is linked against your program.
- [`os\HasARMSIMD`](../../docs/core_catalog/bindings/os.lm2#L7988) — Determine whether the CPU has ARM SIMD (ARMv6) features.
- [`os\HasAVX`](../../docs/core_catalog/bindings/os.lm2#L7993) — Determine whether the CPU has AVX features.
- [`os\HasAVX2`](../../docs/core_catalog/bindings/os.lm2#L7998) — Determine whether the CPU has AVX2 features.
- [`os\HasAVX512F`](../../docs/core_catalog/bindings/os.lm2#L8003) — Determine whether the CPU has AVX-512F (foundation) features.
- [`os\HasAltiVec`](../../docs/core_catalog/bindings/os.lm2#L8008) — Determine whether the CPU has AltiVec features.
- [`os\HasLASX`](../../docs/core_catalog/bindings/os.lm2#L8013) — Determine whether the CPU has LASX (LOONGARCH SIMD) features.
- [`os\HasLSX`](../../docs/core_catalog/bindings/os.lm2#L8018) — Determine whether the CPU has LSX (LOONGARCH SIMD) features.
- [`os\HasMMX`](../../docs/core_catalog/bindings/os.lm2#L8023) — Determine whether the CPU has MMX features.
- [`os\HasNEON`](../../docs/core_catalog/bindings/os.lm2#L8028) — Determine whether the CPU has NEON (ARM SIMD) features.
- [`os\HasSSE`](../../docs/core_catalog/bindings/os.lm2#L8033) — Determine whether the CPU has SSE features.
- [`os\HasSSE2`](../../docs/core_catalog/bindings/os.lm2#L8038) — Determine whether the CPU has SSE2 features.
- [`os\HasSSE3`](../../docs/core_catalog/bindings/os.lm2#L8043) — Determine whether the CPU has SSE3 features.
- [`os\HasSSE41`](../../docs/core_catalog/bindings/os.lm2#L8048) — Determine whether the CPU has SSE4.1 features.
- [`os\HasSSE42`](../../docs/core_catalog/bindings/os.lm2#L8053) — Determine whether the CPU has SSE4.2 features.
- [`os\RequestAndroidPermission`](../../docs/core_catalog/bindings/os.lm2#L7841) — Request permissions at runtime, asynchronously.
- [`os\SendAndroidBackButton`](../../docs/core_catalog/bindings/os.lm2#L8368) — Trigger the Android system back button behavior.
- [`os\SendAndroidMessage`](../../docs/core_catalog/bindings/os.lm2#L7691) — Send a user command to SDLActivity.
- [`os\ShowAndroidToast`](../../docs/core_catalog/bindings/os.lm2#L7784) — Shows an Android toast notification.
- [`os\platform_destroy`](../../docs/core_catalog/bindings/os.lm2#L2812)
- [`os\platform_display`](../../docs/core_catalog/bindings/os.lm2#L2817)
- [`os\platform_get_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2426)
- [`os\platform_has_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2822)
- [`os\platform_hide_window`](../../docs/core_catalog/bindings/os.lm2#L2827)
- [`os\platform_init_with_opengl`](../../docs/core_catalog/bindings/os.lm2#L2555)
- [`os\platform_init_with_software`](../../docs/core_catalog/bindings/os.lm2#L2570)
- [`os\platform_make_opengl_context_current`](../../docs/core_catalog/bindings/os.lm2#L2832)
- [`os\platform_set_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2858)
- [`os\platform_set_controller_vibration`](../../docs/core_catalog/bindings/os.lm2#L2356)
- [`os\platform_set_mouse_position`](../../docs/core_catalog/bindings/os.lm2#L2489)
- [`os\platform_set_window_position`](../../docs/core_catalog/bindings/os.lm2#L2494)
- [`os\platform_set_window_title`](../../docs/core_catalog/bindings/os.lm2#L2507)
- [`os\platform_show_cursor`](../../docs/core_catalog/bindings/os.lm2#L2448)
- [`os\platform_show_window`](../../docs/core_catalog/bindings/os.lm2#L2837)
- [`os\platform_toggle_borderless`](../../docs/core_catalog/bindings/os.lm2#L2842)
- [`os\platform_toggle_fullscreen`](../../docs/core_catalog/bindings/os.lm2#L2437)
- [`os\platform_update`](../../docs/core_catalog/bindings/os.lm2#L2847)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

| Arguments | Purpose and use |
| --- | --- |
| `threadID`, `priority`, `sdlPriority`, `schedPolicy` | A Linux thread ID selects a thread; priority/policy configures the native scheduler, while sdlPriority supplies the SDL priority for the corresponding function. |
| `callback`, `userdata`, `window`, `interval`, `callbackParam`, `enabled` | Platform hooks take a callback and user data; an iOS animation callback is associated with a window and frame interval. Enabled controls the iOS event pump. |
| `pvsn`, `x` | APR version writes its version into pvsn; gb_is_power_of_two tests integer x. |

- [`os\GetSandbox`](../../docs/core_catalog/bindings/os.lm2#L7983) — Get the application sandbox environment, if any.
- [`os\IsChromebook`](../../docs/core_catalog/bindings/os.lm2#L8058) — Query if the application is running on a Chromebook.
- [`os\IsDeXMode`](../../docs/core_catalog/bindings/os.lm2#L8063) — Query if the application is running on a Samsung DeX docking station.
- [`os\IsTV`](../../docs/core_catalog/bindings/os.lm2#L8073) — Query if the current device is a TV.
- [`os\IsTablet`](../../docs/core_catalog/bindings/os.lm2#L8078) — Query if the current device is a tablet.
- [`os\SetLinuxThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L7702) — Sets the UNIX nice value for a thread.
- [`os\SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/bindings/os.lm2#L7715) — Sets the priority (not nice level) and scheduling policy for a thread.
- [`os\SetWindowsMessageHook`](../../docs/core_catalog/bindings/os.lm2#L7661) — Set a callback for every Windows message, run before TranslateMessage().
- [`os\SetX11EventHook`](../../docs/core_catalog/bindings/os.lm2#L7666) — Set a callback for every X11 event.
- [`os\SetiOSAnimationCallback`](../../docs/core_catalog/bindings/os.lm2#L7798)
- [`os\SetiOSEventPump`](../../docs/core_catalog/bindings/os.lm2#L7498) — Use this function to enable or disable the SDL event pump on Apple iOS.
- [`os\version`](../../docs/core_catalog/bindings/os.lm2#L629)
- [`os\apu_version`](../../docs/core_catalog/bindings/os.lm2#L1862)
- [`os\is_power_of_two`](../../docs/core_catalog/bindings/os.lm2#L2626)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`flags` is an SDL_INIT_* bitmask; the selected subsystems are initialized or shut down.

- [`os\InitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L8109) — Compatibility function to initialize the SDL library.
- [`os\QuitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L8114) — Shut down specific SDL subsystems.

### Application lifecycle

Entry points and notifications connect application startup, event handling and shutdown.

There are no arguments; each function notifies SDL of the application-lifecycle event named by that function.

- [`os\OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/bindings/os.lm2#L8348) — Let iOS apps with external event handling report onApplicationDidChangeStatusBarOrientation.
- [`os\OnApplicationDidEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L8350) — Let iOS apps with external event handling report onApplicationDidEnterBackground.
- [`os\OnApplicationDidEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L8352) — Let iOS apps with external event handling report onApplicationDidBecomeActive.
- [`os\OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/bindings/os.lm2#L8354) — Let iOS apps with external event handling report onApplicationDidReceiveMemoryWarning.
- [`os\OnApplicationWillEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L8356) — Let iOS apps with external event handling report onApplicationWillResignActive.
- [`os\OnApplicationWillEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L8358) — Let iOS apps with external event handling report onApplicationWillEnterForeground.
- [`os\OnApplicationWillTerminate`](../../docs/core_catalog/bindings/os.lm2#L8360) — Let iOS apps with external event handling report onApplicationWillTerminate.

### Characters, strings and conversions

Supporting functions compare and convert textual values.

There are no arguments; the result is the APR or APR-util version string.

- [`os\version_string`](../../docs/core_catalog/bindings/os.lm2#L342)
- [`os\apu_version_string`](../../docs/core_catalog/bindings/os.lm2#L1774)

<a id="purpose-timing"></a>
## Time, delays and scheduling

These functions handle time and waiting; units and clock kinds are defined by each method contract.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `value`, `priority` | An SDL hint takes a name, value and replacement priority. |
| `ostime`, `aprtime`, `cont` | APR native-time get/put converts between native and APR time; cont owns a created representation. |
| `ms` | Gb_sleep_ms takes a delay in milliseconds; yield and utc_time_now take no arguments. |

- [`os\SetHintWithPriority`](../../docs/core_catalog/bindings/os.lm2#L7892) — Set a hint with a specific priority.
- [`os\os_exp_time_get`](../../docs/core_catalog/bindings/os.lm2#L587) — Get the exploded time in the platforms native format.
- [`os\os_exp_time_put`](../../docs/core_catalog/bindings/os.lm2#L406) — Put the exploded time in the APR format.
- [`os\os_imp_time_get`](../../docs/core_catalog/bindings/os.lm2#L592) — Get the imploded time in the platforms native format.
- [`os\os_imp_time_put`](../../docs/core_catalog/bindings/os.lm2#L411) — Put the imploded time in the APR format.
- [`os\sleep_ms`](../../docs/core_catalog/bindings/os.lm2#L2697)
- [`os\utc_time_now`](../../docs/core_catalog/bindings/os.lm2#L2600)
- [`os\yield`](../../docs/core_catalog/bindings/os.lm2#L2610)
- [`os\yield_thread`](../../docs/core_catalog/bindings/os.lm2#L2615)

<a id="purpose-hooks"></a>
## Signals, events and callbacks

Register a handler for an event or parameter change and remove the registration before its data becomes unavailable.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `value`, `default_value`, `callback`, `userdata` | An SDL hint is selected by name; a callback receives changes with user data, and default_value is used for boolean lookup. |
| `fmt`, `varargs`, `ap`, `statcode`, `buf`, `bufsize` | SetError formats error text; apr_strerror converts statcode to a string with explicit byte capacity. |
| `szName`, `szHookName`, `pfn`, `nOrder`, `aszPre`, `aszSucc`, `aHooks` | APR hooks are registered by name with a function, order and before/after dependencies; aHooks selects the collection to sort. |

- [`os\AddHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7824) — Add a function to watch a particular hint.
- [`os\GetHint`](../../docs/core_catalog/bindings/os.lm2#L8241) — Get the value of a hint.
- [`os\GetHintBoolean`](../../docs/core_catalog/bindings/os.lm2#L7752) — Get the boolean value of a hint variable.
- [`os\RemoveHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7829) — Remove a function watching a particular hint.
- [`os\ResetHint`](../../docs/core_catalog/bindings/os.lm2#L8246) — Reset a hint to the default value.
- [`os\ResetHints`](../../docs/core_catalog/bindings/os.lm2#L8364) — Reset all hints to the default values.
- [`os\SetError`](../../docs/core_catalog/bindings/os.lm2#L7769) — Set the SDL error message for the current thread.
- [`os\SetErrorV`](../../docs/core_catalog/bindings/os.lm2#L7918) — Set the SDL error message for the current thread.
- [`os\SetHint`](../../docs/core_catalog/bindings/os.lm2#L8277) — Set a hint with normal priority.
- [`os\hook_debug_show`](../../docs/core_catalog/bindings/os.lm2#L1900) — Print all of the information about the current hook.
- [`os\hook_deregister_all`](../../docs/core_catalog/bindings/os.lm2#L1779) — Remove all currently registered functions.
- [`os\hook_sort_all`](../../docs/core_catalog/bindings/os.lm2#L1784) — Sort all of the registered functions for a given hook.
- [`os\hook_sort_register`](../../docs/core_catalog/bindings/os.lm2#L1873) — Register a hook function to be sorted.
- [`os\optional_hook_add`](../../docs/core_catalog/bindings/os.lm2#L1705)
- [`os\optional_hook_get`](../../docs/core_catalog/bindings/os.lm2#L1888)
- [`os\strerror`](../../docs/core_catalog/bindings/os.lm2#L24)

<a id="purpose-initialization"></a>
## Initialization and shutdown

Initialization creates shared application resources; shutdown releases them after dependent operations stop.

### Environment and application properties

Named parameters store environment values, settings and application properties.

`appname`, `appversion`, `appidentifier` supply basic application metadata. For an individual property, `name` selects the key and `value` supplies its value; the getter returns the stored string.

- [`os\GetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L8236) — Get metadata about your app.
- [`os\SetAppMetadata`](../../docs/core_catalog/bindings/os.lm2#L8142) — Specify basic metadata about your app.
- [`os\SetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L8272) — Specify metadata about your app through a set of properties.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `flags`, `argc`, `argv`, `env` | SDL flags selects subsystems; APR app init takes argv/environment and updates parameters for platform startup. |
| `a`, `core`, `thread` | GB affinity a holds CPU topology; core/thread selects an available hardware thread for affinity. |

- [`os\Init`](../../docs/core_catalog/bindings/os.lm2#L8104) — Initialize the SDL library.
- [`os\Quit`](../../docs/core_catalog/bindings/os.lm2#L8362) — Clean up all initialized subsystems.
- [`os\WasInit`](../../docs/core_catalog/bindings/os.lm2#L8119) — Get a mask of the specified subsystems which are currently initialized.
- [`os\app_initialize`](../../docs/core_catalog/bindings/os.lm2#L423) — Set up an application with normalized argc, argv (and optionally env) in order to deal with platform-specific oddities, such as Win32 services, code pages and signals.
- [`os\initialize`](../../docs/core_catalog/bindings/os.lm2#L322) — Setup any APR internal data structures.
- [`os\terminate`](../../docs/core_catalog/bindings/os.lm2#L332) — Tear down any APR internal data structures which aren't torn down automatically. apr_terminate must be called once for every call to apr_initialize() or apr_app_initialize(). @remark An APR program must call this function at termination once it has stopped using APR services.
- [`os\terminate2`](../../docs/core_catalog/bindings/os.lm2#L337) — Tear down any APR internal data structures which aren't torn down automatically, same as apr_terminate() @remark An APR program must call either the apr_terminate() or apr_terminate2 function once it it has finished using APR services.
- [`os\affinity_init`](../../docs/core_catalog/bindings/os.lm2#L2750)
- [`os\affinity_set`](../../docs/core_catalog/bindings/os.lm2#L2369)
- [`os\affinity_thread_count_for_core`](../../docs/core_catalog/bindings/os.lm2#L2272)

### LDAP directories

LDAP context and options prepare a connection and parse directory-service addresses.

| Arguments | Meaning and use |
| --- | --- |
| `pool`, `ldap` | APR pool and LDAP connection. `init` writes the new connection through `ldap`; get/set-option use an existing handle. |
| `hostname`, `portno`, `secure` | Server, port number and `APR_LDAP_*` security mode. |
| `option`, `invalue`, `outvalue` | Option identifier; set reads `invalue`, while get writes `outvalue`. The option determines the value type. |
| `cert_auth_file`, `cert_file_type` | Trusted-CA file and certificate type/format for TLS setup. |
| `result_err` | Output result/error description allocated from the pool. |

- [`os\ldap_get_option`](../../docs/core_catalog/bindings/os.lm2#L1734) — APR LDAP get option function
- [`os\ldap_info`](../../docs/core_catalog/bindings/os.lm2#L1834) — APR LDAP info function
- [`os\ldap_init`](../../docs/core_catalog/bindings/os.lm2#L1764) — APR LDAP initialise function
- [`os\ldap_rebind_init`](../../docs/core_catalog/bindings/os.lm2#L1810) — APR LDAP initialize rebind lock
- [`os\ldap_set_option`](../../docs/core_catalog/bindings/os.lm2#L1720) — APR LDAP set option function
- [`os\ldap_ssl_deinit`](../../docs/core_catalog/bindings/os.lm2#L1789) — APR LDAP SSL De-Initialise function
- [`os\ldap_ssl_init`](../../docs/core_catalog/bindings/os.lm2#L1748)

### Ordered storage and lookup

A skip list retains elements under a comparison order and supports lookup, insertion and deletion.

| Arguments | Purpose and use |
| --- | --- |
| `sl`, `p`, `to` | Sl is the skiplist; init creates it in pool p, and preheight takes integer to. |
| `XXX1`, `XXX2`, `myfree` | XXX1/XXX2 are APR comparator functions for element order and lookup; myfree is called for a released element. |

- [`os\skiplist_destroy`](../../docs/core_catalog/bindings/os.lm2#L61) — Remove each element from the skip list.
- [`os\skiplist_init`](../../docs/core_catalog/bindings/os.lm2#L777) — Allocate a new skip list
- [`os\skiplist_set_compare`](../../docs/core_catalog/bindings/os.lm2#L89) — Set the comparison functions to be used for searching the skip list.
- [`os\skiplist_set_preheight`](../../docs/core_catalog/bindings/os.lm2#L36) — Set a predefined maximum height for the skip list.

### Characters, strings and conversions

Supporting functions compare and convert textual values.

`a` is the gbAffinity whose resources are released by gb_affinity_destroy.

- [`os\affinity_destroy`](../../docs/core_catalog/bindings/os.lm2#L2745)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

`mask` is a 64-bit integer; the result is its number of set bits.

- [`os\count_set_bits`](../../docs/core_catalog/bindings/os.lm2#L2677)

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

`s` is a gbScratchMemory; `start` and `size` supply an external memory region and its byte length for the scratch allocator.

- [`os\scratch_memory_init`](../../docs/core_catalog/bindings/os.lm2#L2520)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

`modes` is an output gbVideoMode array, and `max_mode_count` is its element capacity. Get_fullscreen_modes returns the number of written modes; get_desktop takes no arguments and returns the desktop mode.

- [`os\video_mode_get_desktop`](../../docs/core_catalog/bindings/os.lm2#L2605)
- [`os\video_mode_get_fullscreen_modes`](../../docs/core_catalog/bindings/os.lm2#L2294)

<a id="purpose-support"></a>
## System support operations

Supporting families handle logging, environment values and value conversions.

### Logging and error messages

A category and priority characterize a log entry; an error message describes the latest operation failure.

| Arguments | Purpose and use |
| --- | --- |
| `category`, `priority`, `fmt`, `varargs`, `ap` | Log takes a category, level and format string with arguments; SetLogPriority sets a category’s message filter. |
| `prefix`, `callback`, `userdata` | Prefix supplies a level string; callback/userdata sets or retrieves the log-output function. |

- [`os\Log`](../../docs/core_catalog/bindings/os.lm2#L7764) — Log a message with SDL_LOG_CATEGORY_APPLICATION and SDL_LOG_PRIORITY_INFO.
- [`os\LogCritical`](../../docs/core_catalog/bindings/os.lm2#L7614) — Log a message with SDL_LOG_PRIORITY_CRITICAL.
- [`os\LogDebug`](../../docs/core_catalog/bindings/os.lm2#L7619) — Log a message with SDL_LOG_PRIORITY_DEBUG.
- [`os\LogInfo`](../../docs/core_catalog/bindings/os.lm2#L7629) — Log a message with SDL_LOG_PRIORITY_INFO.
- [`os\LogMessage`](../../docs/core_catalog/bindings/os.lm2#L7587) — Log a message with the specified category and priority.
- [`os\LogMessageV`](../../docs/core_catalog/bindings/os.lm2#L7601) — Log a message with the specified category and priority.
- [`os\LogTrace`](../../docs/core_catalog/bindings/os.lm2#L7634) — Log a message with SDL_LOG_PRIORITY_TRACE.
- [`os\LogVerbose`](../../docs/core_catalog/bindings/os.lm2#L7639) — Log a message with SDL_LOG_PRIORITY_VERBOSE.
- [`os\LogWarn`](../../docs/core_catalog/bindings/os.lm2#L7644) — Log a message with SDL_LOG_PRIORITY_WARN.
- [`os\GetNumLogicalCPUCores`](../../docs/core_catalog/bindings/os.lm2#L8331) — Get the number of logical CPU cores available.
- [`os\GetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7519) — Get the priority of a particular log category.
- [`os\SetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7573) — Set the priority of a particular log category.
- [`os\SetLogPriorityPrefix`](../../docs/core_catalog/bindings/os.lm2#L7727) — Set the text prepended to log messages of a given priority.
- [`os\ClearError`](../../docs/core_catalog/bindings/os.lm2#L7928) — Clear any previous error message for this thread.
- [`os\GetError`](../../docs/core_catalog/bindings/os.lm2#L7973) — Retrieve a message about the last error that occurred on the current thread.
- [`os\LogError`](../../docs/core_catalog/bindings/os.lm2#L7624) — Log a message with SDL_LOG_PRIORITY_ERROR.
- [`os\OutOfMemory`](../../docs/core_catalog/bindings/os.lm2#L8083) — Set an error indicating that memory allocation failed.
- [`os\GetDefaultLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7963) — Get the default log output function.
- [`os\GetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L8174) — Get the current log output function.
- [`os\ResetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L8366) — Reset all priorities to default.
- [`os\SetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7656) — Replace the default log output function with one of your own.
- [`os\SetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L8129) — Set the priority of all log categories.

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

- [`os\dynamic_fn_register`](../../docs/core_catalog/bindings/os.lm2#L1690)
- [`os\dynamic_fn_retrieve`](../../docs/core_catalog/bindings/os.lm2#L1883)
- [`os\generate_random_bytes`](../../docs/core_catalog/bindings/os.lm2#L101)
- [`os\align_forward`](../../docs/core_catalog/bindings/os.lm2#L2305)
- [`os\assert_handler`](../../docs/core_catalog/bindings/os.lm2#L2536)
- [`os\binary_search`](../../docs/core_catalog/bindings/os.lm2#L2414)
- [`os\default_resize_align`](../../docs/core_catalog/bindings/os.lm2#L2225)
- [`os\dll_load`](../../docs/core_catalog/bindings/os.lm2#L2781)
- [`os\dll_unload`](../../docs/core_catalog/bindings/os.lm2#L2647)
- [`os\endian_swap16`](../../docs/core_catalog/bindings/os.lm2#L2657)
- [`os\endian_swap32`](../../docs/core_catalog/bindings/os.lm2#L2662)
- [`os\endian_swap64`](../../docs/core_catalog/bindings/os.lm2#L2667)
- [`os\key_state_update`](../../docs/core_catalog/bindings/os.lm2#L2459)
- [`os\lfence`](../../docs/core_catalog/bindings/os.lm2#L2580)
- [`os\mfence`](../../docs/core_catalog/bindings/os.lm2#L2585)
- [`os\pointer_add`](../../docs/core_catalog/bindings/os.lm2#L2316)
- [`os\pointer_add_const`](../../docs/core_catalog/bindings/os.lm2#L2321)
- [`os\pointer_diff`](../../docs/core_catalog/bindings/os.lm2#L2771)
- [`os\pointer_sub`](../../docs/core_catalog/bindings/os.lm2#L2326)
- [`os\pointer_sub_const`](../../docs/core_catalog/bindings/os.lm2#L2331)
- [`os\rdtsc`](../../docs/core_catalog/bindings/os.lm2#L2590)
- [`os\reverse`](../../docs/core_catalog/bindings/os.lm2#L2381)
- [`os\sfence`](../../docs/core_catalog/bindings/os.lm2#L2595)
- [`os\shuffle`](../../docs/core_catalog/bindings/os.lm2#L2386)
- [`os\vm_purge`](../../docs/core_catalog/bindings/os.lm2#L2722)
- [`os\vm_trim`](../../docs/core_catalog/bindings/os.lm2#L2198)
- [`os\zero_size`](../../docs/core_catalog/bindings/os.lm2#L2342)
- [`os\memchr`](../../docs/core_catalog/bindings/os.lm2#L49)

### Users and groups

User or group identifiers and names are converted using operating-system information.

| Arguments | Meaning and use |
| --- | --- |
| `userid`, `groupid`, `username`, `groupname` | User/group identifiers and names. `*_get` finds an ID by name, `*_name_get` returns a name by ID, and `uid_current` outputs the current user/group IDs. |
| `dirname`, `p` | `dirname` receives the named user’s home directory; output strings are allocated from APR pool `p`. |
| `left`, `right` | Two identifiers of the same kind to compare. |

- [`os\gid_compare`](../../docs/core_catalog/bindings/os.lm2#L354)
- [`os\gid_get`](../../docs/core_catalog/bindings/os.lm2#L505) — Get the groupid for a specified group name
- [`os\gid_name_get`](../../docs/core_catalog/bindings/os.lm2#L126) — Get the group name for a specified groupid
- [`os\uid_compare`](../../docs/core_catalog/bindings/os.lm2#L359)
- [`os\uid_current`](../../docs/core_catalog/bindings/os.lm2#L868) — Get the userid (and groupid) of the calling process
- [`os\uid_get`](../../docs/core_catalog/bindings/os.lm2#L881) — Get the userid (and groupid) for the specified username
- [`os\uid_homepath_get`](../../docs/core_catalog/bindings/os.lm2#L447) — Get the home directory for the named user
- [`os\uid_name_get`](../../docs/core_catalog/bindings/os.lm2#L138) — Get the user name for a specified userid

### LDAP directories

LDAP context and options prepare a connection and parse directory-service addresses.

| Arguments | Meaning and use |
| --- | --- |
| `url`, `url_in`, `ludpp` | Input LDAP URL; parse functions write its parsed descriptor through `ludpp`. |
| `ld`, `bindDN`, `bindPW` | LDAP connection and bind name/password for rebinding when following a referral. |
| `pool`, `result_err` | APR pool for created data and output result/error details. |

- [`os\ldap_is_ldap_url`](../../docs/core_catalog/bindings/os.lm2#L1910) — Is this URL an ldap url? ldap://
- [`os\ldap_is_ldapi_url`](../../docs/core_catalog/bindings/os.lm2#L1915) — Is this URL an ldap socket url? ldapi://
- [`os\ldap_is_ldaps_url`](../../docs/core_catalog/bindings/os.lm2#L1920) — Is this URL an SSL ldap url? ldaps://
- [`os\ldap_rebind_add`](../../docs/core_catalog/bindings/os.lm2#L1823) — APR LDAP rebind_add function
- [`os\ldap_rebind_remove`](../../docs/core_catalog/bindings/os.lm2#L1800) — APR LDAP rebind_remove function
- [`os\ldap_url_parse`](../../docs/core_catalog/bindings/os.lm2#L1847) — Parse an LDAP URL.
- [`os\ldap_url_parse_ext`](../../docs/core_catalog/bindings/os.lm2#L1852) — Parse an LDAP URL.

### Platform handles

Conversions associate a portable resource representation with its platform handle.

| Arguments | Purpose and use |
| --- | --- |
| `thedir`, `dir`, `thefile`, `file`, `thesock`, `sock`, `apr_sock`, `os_sock_info` | APR get/put converts file/directory/socket handles between APR and the native OS. Make takes a native-socket description. |
| `ospmutex`, `pmutex`, `osshm`, `shm`, `thethd`, `thd`, `thekey`, `key` | Corresponding pairs represent a process mutex, shared memory, thread and thread-local key. |
| `pool`, `cont`, `flags`, `register_cleanup` | A pool owns the wrapper; flags select file behavior, and register_cleanup selects cleanup when the pool ends. |
| `tid1`, `tid2`, `uuid_data` | Thread_equal compares two native thread IDs; uuid_data receives a 16-byte UUID. |

- [`os\os_default_encoding`](../../docs/core_catalog/bindings/os.lm2#L614) — Get the name of the system default character set.
- [`os\os_dir_get`](../../docs/core_catalog/bindings/os.lm2#L812) — convert the dir from apr type to os specific type.
- [`os\os_dir_put`](../../docs/core_catalog/bindings/os.lm2#L435) — convert the dir from os specific type to apr type.
- [`os\os_file_get`](../../docs/core_catalog/bindings/os.lm2#L823) — convert the file from apr type to os specific type.
- [`os\os_file_put`](../../docs/core_catalog/bindings/os.lm2#L287)
- [`os\os_global_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L548)
- [`os\os_locale_encoding`](../../docs/core_catalog/bindings/os.lm2#L619) — Get the name of the current locale character set.
- [`os\os_pipe_put`](../../docs/core_catalog/bindings/os.lm2#L493) — convert the file from os specific type to apr type.
- [`os\os_pipe_put_ex`](../../docs/core_catalog/bindings/os.lm2#L152) — convert the file from os specific type to apr type.
- [`os\os_shm_get`](../../docs/core_catalog/bindings/os.lm2#L576) — convert the shm from apr type to os specific type.
- [`os\os_shm_put`](../../docs/core_catalog/bindings/os.lm2#L665) — convert the shared memory from os specific type to apr type.
- [`os\os_sock_get`](../../docs/core_catalog/bindings/os.lm2#L845) — Convert the socket from an apr type to an OS specific socket
- [`os\os_sock_make`](../../docs/core_catalog/bindings/os.lm2#L394) — Create a socket from an existing descriptor and local and remote socket addresses.
- [`os\os_sock_put`](../../docs/core_catalog/bindings/os.lm2#L789) — Convert a socket from the os specific type to the APR type.
- [`os\os_thread_current`](../../docs/core_catalog/bindings/os.lm2#L327) — Get the thread ID
- [`os\os_thread_equal`](../../docs/core_catalog/bindings/os.lm2#L370) — Compare two thread id's
- [`os\os_thread_get`](../../docs/core_catalog/bindings/os.lm2#L856) — convert the thread to os specific type from apr type.
- [`os\os_thread_put`](../../docs/core_catalog/bindings/os.lm2#L801) — convert the thread from os specific type to apr type.
- [`os\os_threadkey_get`](../../docs/core_catalog/bindings/os.lm2#L834)
- [`os\os_threadkey_put`](../../docs/core_catalog/bindings/os.lm2#L537)
- [`os\os_uuid_get`](../../docs/core_catalog/bindings/os.lm2#L891)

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

- [`os\skiplist_add`](../../docs/core_catalog/bindings/os.lm2#L717) — Add an element into the skip list using the existing comparison function allowing for duplicates.
- [`os\skiplist_add_compare`](../../docs/core_catalog/bindings/os.lm2#L165) — Add an element into the skip list using the specified comparison function allowing for duplicates.
- [`os\skiplist_add_index`](../../docs/core_catalog/bindings/os.lm2#L84) — Set the indexing functions to the specified comparison functions and rebuild the index.
- [`os\skiplist_alloc`](../../docs/core_catalog/bindings/os.lm2#L312) — Allocate memory using the same mechanism as the skip list.
- [`os\skiplist_element`](../../docs/core_catalog/bindings/os.lm2#L525)
- [`os\skiplist_find`](../../docs/core_catalog/bindings/os.lm2#L734)
- [`os\skiplist_find_compare`](../../docs/core_catalog/bindings/os.lm2#L258)
- [`os\skiplist_free`](../../docs/core_catalog/bindings/os.lm2#L766) — Free memory using the same mechanism as the skip list.
- [`os\skiplist_getlist`](../../docs/core_catalog/bindings/os.lm2#L675)
- [`os\skiplist_height`](../../docs/core_catalog/bindings/os.lm2#L680)
- [`os\skiplist_insert`](../../docs/core_catalog/bindings/os.lm2#L722) — Insert an element into the skip list using the existing comparison function if it does not already exist.
- [`os\skiplist_insert_compare`](../../docs/core_catalog/bindings/os.lm2#L170) — Insert an element into the skip list using the specified comparison function if it does not already exist.
- [`os\skiplist_last`](../../docs/core_catalog/bindings/os.lm2#L739)
- [`os\skiplist_last_compare`](../../docs/core_catalog/bindings/os.lm2#L245)
- [`os\skiplist_merge`](../../docs/core_catalog/bindings/os.lm2#L706) — Merge two skip lists.
- [`os\skiplist_next`](../../docs/core_catalog/bindings/os.lm2#L750)
- [`os\skiplist_peek`](../../docs/core_catalog/bindings/os.lm2#L685)
- [`os\skiplist_pop`](../../docs/core_catalog/bindings/os.lm2#L66)
- [`os\skiplist_preheight`](../../docs/core_catalog/bindings/os.lm2#L690)
- [`os\skiplist_previous`](../../docs/core_catalog/bindings/os.lm2#L755)
- [`os\skiplist_remove`](../../docs/core_catalog/bindings/os.lm2#L182)
- [`os\skiplist_remove_all`](../../docs/core_catalog/bindings/os.lm2#L71) — Remove all elements from the skip list.
- [`os\skiplist_remove_compare`](../../docs/core_catalog/bindings/os.lm2#L226)
- [`os\skiplist_remove_node`](../../docs/core_catalog/bindings/os.lm2#L199) — Remove a node from the skip list.
- [`os\skiplist_replace`](../../docs/core_catalog/bindings/os.lm2#L187) — Add an element into the skip list using the existing comparison function removing the existing duplicates.
- [`os\skiplist_replace_compare`](../../docs/core_catalog/bindings/os.lm2#L231) — Add an element into the skip list using the specified comparison function removing the existing duplicates.
- [`os\skiplist_size`](../../docs/core_catalog/bindings/os.lm2#L695)

### Characters, strings and conversions

Supporting functions compare and convert textual values.

| Arguments | Purpose and use |
| --- | --- |
| `str`, `string`, `c`, `value`, `base` | Character helpers take a character code; first/last occurrence searches for c in str. Integer-to-string takes a number and radix base. |
| `buffer`, `len` | UCS-2 → UTF-8 writes buffer with byte capacity len. |
| `a`, `b`, `n` | Case-insensitive comparison takes two strings; n limits comparison to their first n bytes. |

- [`os\char_first_occurence`](../../docs/core_catalog/bindings/os.lm2#L2255)
- [`os\char_is_alpha`](../../docs/core_catalog/bindings/os.lm2#L2145)
- [`os\char_is_alphanumeric`](../../docs/core_catalog/bindings/os.lm2#L2150)
- [`os\char_is_digit`](../../docs/core_catalog/bindings/os.lm2#L2155)
- [`os\char_is_hex_digit`](../../docs/core_catalog/bindings/os.lm2#L2160)
- [`os\char_is_space`](../../docs/core_catalog/bindings/os.lm2#L2165)
- [`os\char_last_occurence`](../../docs/core_catalog/bindings/os.lm2#L2260)
- [`os\char_to_lower`](../../docs/core_catalog/bindings/os.lm2#L2170)
- [`os\char_to_upper`](../../docs/core_catalog/bindings/os.lm2#L2175)
- [`os\digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2180)
- [`os\hex_digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2185)
- [`os\i64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2238)
- [`os\u64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2243)
- [`os\ucs2_to_utf8`](../../docs/core_catalog/bindings/os.lm2#L2399)
- [`os\ucs2_to_utf8_buf`](../../docs/core_catalog/bindings/os.lm2#L2889)
- [`os\strcasecmp`](../../docs/core_catalog/bindings/os.lm2#L382)
- [`os\strncasecmp`](../../docs/core_catalog/bindings/os.lm2#L300)

<a id="example-capi_c74dca6e262e96e0"></a>
#### Example: `os\char_to_lower`

Convert the ASCII letter A to its lowercase code point.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: os\gb\prepared\char_to_lower(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `c` | `65` — The native char value 65, ASCII A. |

Conditions of this example:

- This fixture uses the ASCII execution character set of the supported build profile.

The example check expects: `97`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx#L63)


### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `arena`, `tmp_mem` | Scratch memory or an arena selects temporary storage; begin returns checkpoint tmp_mem, and end releases allocations made after it. |
| `allocator_data`, `type`, `size`, `alignment`, `old_memory`, `old_size`, `flags` | The allocator callback takes the operation type, byte size/alignment and the old allocation for resize. |
| `addr`, `vm`, `ptr` | VM alloc/free takes a requested address/mapping description; scratch is_in_use checks whether ptr belongs to an active scratch allocation. |

- [`os\scratch_allocator`](../../docs/core_catalog/bindings/os.lm2#L2868)
- [`os\scratch_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L2476)
- [`os\scratch_memory_is_in_use`](../../docs/core_catalog/bindings/os.lm2#L2879)
- [`os\temp_arena_memory_begin`](../../docs/core_catalog/bindings/os.lm2#L2760)
- [`os\temp_arena_memory_end`](../../docs/core_catalog/bindings/os.lm2#L2707)
- [`os\vm_alloc`](../../docs/core_catalog/bindings/os.lm2#L2283)
- [`os\vm_free`](../../docs/core_catalog/bindings/os.lm2#L2717)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

| Arguments | Purpose and use |
| --- | --- |
| `width`, `height`, `bits_per_pixel` | Pixel dimensions and bits per pixel form a gbVideoMode value. |
| `mode` | A gbVideoMode value is passed to the mode-availability check. |

- [`os\video_mode`](../../docs/core_catalog/bindings/os.lm2#L2734)
- [`os\video_mode_is_valid`](../../docs/core_catalog/bindings/os.lm2#L2687)

[All operator groups](../operators.en.md)
