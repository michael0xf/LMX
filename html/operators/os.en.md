# Operating system

Operating system — the Apache APR, Apache APR-util, gb and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os`.

System operations expose processes, environment settings, platform information and application resources. Choose a section by resource: loading a module, running a process, logging and time each have their own setup and completion steps.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L2366) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L19) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L1862) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L8278) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`os\AppEvent`](../../docs/core_catalog/bindings/os.lm2#L17387) — App-implemented event entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\AppInit`](../../docs/core_catalog/bindings/os.lm2#L17388) — App-implemented initial entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\AppIterate`](../../docs/core_catalog/bindings/os.lm2#L17389) — App-implemented iteration entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\AppQuit`](../../docs/core_catalog/bindings/os.lm2#L17390) — App-implemented deinit entry point for SDL_MAIN_USE_CALLBACKS apps.
- [`os\EnterAppMainCallbacks`](../../docs/core_catalog/bindings/os.lm2#L17394) — An entry point for SDL's use in SDL_MAIN_USE_CALLBACKS.
- [`os\IsMainThread`](../../docs/core_catalog/bindings/os.lm2#L17444)
- [`os\RegisterApp`](../../docs/core_catalog/bindings/os.lm2#L17469) — Register a win32 window class for SDL's use.
- [`os\RunApp`](../../docs/core_catalog/bindings/os.lm2#L17475) — Initializes and launches an SDL application, by doing platform-specific initialization before calling your mainFunction and cleanups after it returns, if that is needed for a specific platform, otherwise it just calls mainFunction.
- [`os\RunOnMainThread`](../../docs/core_catalog/bindings/os.lm2#L17476) — Call a function on the main thread during event processing.
- [`os\SetMainReady`](../../docs/core_catalog/bindings/os.lm2#L17492) — Circumvent failure of SDL_Init() when not using SDL_main() as an entry point.
- [`os\UnregisterApp`](../../docs/core_catalog/bindings/os.lm2#L17499) — Deregister the win32 window class from an SDL_RegisterApp call.
- [`os\main`](../../docs/core_catalog/bindings/os.lm2#L17570) — An app-supplied function for program entry.

### Environment and application properties

Named parameters store environment values, settings and application properties.

| Arguments | Purpose and use |
| --- | --- |
| `env`, `populated` | An SDL environment holds variables; populated selects copying the current process environment on creation. |
| `name`, `envvar`, `value`, `overwrite` | A name selects a variable; a setter stores value, and overwrite permits replacement. APR env_get writes the found value through output value. |
| `pool` | The APR pool owns a returned string-value copy. |

- [`os\CreateEnvironment`](../../docs/core_catalog/bindings/os.lm2#L17392) — Create a set of environment variables
- [`os\DestroyEnvironment`](../../docs/core_catalog/bindings/os.lm2#L17393) — Destroy a set of environment variables.
- [`os\GetEnvironment`](../../docs/core_catalog/bindings/os.lm2#L17408) — Get the process environment.
- [`os\GetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L17409) — Get the value of a variable in the environment.
- [`os\GetEnvironmentVariables`](../../docs/core_catalog/bindings/os.lm2#L17410) — Get all variables in the environment.
- [`os\SetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L17481) — Set the value of a variable in the environment.
- [`os\UnsetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L17500) — Clear a variable from the environment.
- [`os\getenv`](../../docs/core_catalog/bindings/os.lm2#L17541) — Get the value of a variable in the environment.
- [`os\getenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L17542) — Get the value of a variable in the environment.
- [`os\setenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L17636) — Set the value of a variable in the environment.
- [`os\unsetenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L17687) — Clear a variable from the environment.
- [`os\env_delete`](../../docs/core_catalog/bindings/os.lm2#L17536) — Delete a variable from the environment
- [`os\env_get`](../../docs/core_catalog/bindings/os.lm2#L17537) — Get the value of an environment variable
- [`os\env_set`](../../docs/core_catalog/bindings/os.lm2#L17538) — Set the value of an environment variable
- [`os\set_env`](../../docs/core_catalog/bindings/os.lm2#L17635)
- [`os\unset_env`](../../docs/core_catalog/bindings/os.lm2#L17686)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

There are no arguments: SDL_GDKSuspendComplete notifies the system that suspend preparation is complete; SDL_GetAndroidJNIEnv returns the current thread’s JNI environment.

- [`os\GDKSuspendComplete`](../../docs/core_catalog/bindings/os.lm2#L17395) — Callback from the application to let the suspend continue.
- [`os\GetAndroidJNIEnv`](../../docs/core_catalog/bindings/os.lm2#L17401) — Get the Android Java Native Interface Environment of the current thread.

### Process creation and completion

Start a process with arguments and an environment; separate methods access its streams and wait for completion.

| Arguments | Purpose and use |
| --- | --- |
| `ospmutex`, `pmutex`, `mech`, `cont`, `register_cleanup` | APR converts native and APR process-mutex forms; mech selects the mechanism, cont the pool, and register_cleanup cleanup registration. |
| `dll`, `proc_name` | A GB DLL handle and exported-function name; the result is the found function’s address. |

- [`os\os_proc_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L17590) — Convert the proc mutex from apr type to os specific type
- [`os\os_proc_mutex_get_ex`](../../docs/core_catalog/bindings/os.lm2#L17591) — Convert the proc mutex from apr type to os specific type, also providing the mechanism used by the apr mutex.
- [`os\os_proc_mutex_put`](../../docs/core_catalog/bindings/os.lm2#L17592) — Convert the proc mutex from os specific type to apr type
- [`os\os_proc_mutex_put_ex`](../../docs/core_catalog/bindings/os.lm2#L17593) — Convert the proc mutex from os specific type to apr type, using the specified mechanism.
- [`os\dll_proc_address`](../../docs/core_catalog/bindings/os.lm2#L17525)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

`code` is the process exit code passed to gb_exit.

- [`os\exit`](../../docs/core_catalog/bindings/os.lm2#L17539)

<a id="purpose-libraries"></a>
## Dynamic modules

Load a module, locate a named symbol and keep the module loaded while using the returned address.

| Arguments | Purpose and use |
| --- | --- |
| `handle`, `name`, `sofile`, `path`, `ctx`, `pool` | Load opens a dynamic module by path; symbol lookup takes a handle and export name. Pool/ctx owns an APR module. |
| `dso`, `res_handle`, `ressym`, `symname`, `aprdso`, `thedso` | Outputs receive a module/symbol; get/put converts between APR DSO and native handles. |
| `buf`, `bufsize` | Dso_error writes error text into a buffer of the specified byte capacity. |

- [`os\LoadFunction`](../../docs/core_catalog/bindings/os.lm2#L17447) — Look up the address of the named function in a shared object.
- [`os\LoadObject`](../../docs/core_catalog/bindings/os.lm2#L17448) — Dynamically load a shared object.
- [`os\UnloadObject`](../../docs/core_catalog/bindings/os.lm2#L17498) — Unload a shared object from memory.
- [`os\dso_error`](../../docs/core_catalog/bindings/os.lm2#L17527) — Report more information when a DSO function fails.
- [`os\dso_load`](../../docs/core_catalog/bindings/os.lm2#L17528) — Load a DSO library.
- [`os\dso_sym`](../../docs/core_catalog/bindings/os.lm2#L17529) — Load a symbol from a DSO handle.
- [`os\dso_unload`](../../docs/core_catalog/bindings/os.lm2#L17530) — Close a DSO library.
- [`os\os_dso_handle_get`](../../docs/core_catalog/bindings/os.lm2#L17578) — convert the apr dso handle into an os specific one
- [`os\os_dso_handle_put`](../../docs/core_catalog/bindings/os.lm2#L17579) — convert the dso handle from os specific to apr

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

- [`os\GetAndroidActivity`](../../docs/core_catalog/bindings/os.lm2#L17396) — Retrieve the Java instance of the Android activity class.
- [`os\GetAndroidCachePath`](../../docs/core_catalog/bindings/os.lm2#L17397) — Get the path used for caching data for this Android application.
- [`os\GetAndroidExternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L17398) — Get the path used for external storage for this Android application.
- [`os\GetAndroidExternalStorageState`](../../docs/core_catalog/bindings/os.lm2#L17399) — Get the current state of external storage for this Android application.
- [`os\GetAndroidInternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L17400) — Get the path used for internal storage for this Android application.
- [`os\GetAndroidSDKVersion`](../../docs/core_catalog/bindings/os.lm2#L17402) — Query Android API level of the current device.
- [`os\GetCPUCacheLineSize`](../../docs/core_catalog/bindings/os.lm2#L17404) — Determine the L1 cache line size of the CPU.
- [`os\GetDXGIOutputInfo`](../../docs/core_catalog/bindings/os.lm2#L17405) — Get the DXGI Adapter and Output indices for the specified display.
- [`os\GetDirect3D9AdapterIndex`](../../docs/core_catalog/bindings/os.lm2#L17407) — Get the D3D9 adapter index that matches the specified display.
- [`os\GetGDKDefaultUser`](../../docs/core_catalog/bindings/os.lm2#L17412) — Gets a reference to the default user handle for GDK.
- [`os\GetGDKTaskQueue`](../../docs/core_catalog/bindings/os.lm2#L17413) — Gets a reference to the global async task queue handle for GDK, initializing if needed.
- [`os\GetPowerInfo`](../../docs/core_catalog/bindings/os.lm2#L17419) — Get the current power supply details.
- [`os\GetRevision`](../../docs/core_catalog/bindings/os.lm2#L17420) — Get the code revision of the SDL library that is linked against your program.
- [`os\GetSIMDAlignment`](../../docs/core_catalog/bindings/os.lm2#L17421) — Report the alignment this system needs for SIMD allocations.
- [`os\GetSystemPageSize`](../../docs/core_catalog/bindings/os.lm2#L17423) — Report the size of a page of memory.
- [`os\GetSystemRAM`](../../docs/core_catalog/bindings/os.lm2#L17424) — Get the amount of RAM configured in the system.
- [`os\GetVersion`](../../docs/core_catalog/bindings/os.lm2#L17425) — Get the version of SDL that is linked against your program.
- [`os\HasARMSIMD`](../../docs/core_catalog/bindings/os.lm2#L17426) — Determine whether the CPU has ARM SIMD (ARMv6) features.
- [`os\HasAVX`](../../docs/core_catalog/bindings/os.lm2#L17427) — Determine whether the CPU has AVX features.
- [`os\HasAVX2`](../../docs/core_catalog/bindings/os.lm2#L17428) — Determine whether the CPU has AVX2 features.
- [`os\HasAVX512F`](../../docs/core_catalog/bindings/os.lm2#L17429) — Determine whether the CPU has AVX-512F (foundation) features.
- [`os\HasAltiVec`](../../docs/core_catalog/bindings/os.lm2#L17430) — Determine whether the CPU has AltiVec features.
- [`os\HasLASX`](../../docs/core_catalog/bindings/os.lm2#L17431) — Determine whether the CPU has LASX (LOONGARCH SIMD) features.
- [`os\HasLSX`](../../docs/core_catalog/bindings/os.lm2#L17432) — Determine whether the CPU has LSX (LOONGARCH SIMD) features.
- [`os\HasMMX`](../../docs/core_catalog/bindings/os.lm2#L17433) — Determine whether the CPU has MMX features.
- [`os\HasNEON`](../../docs/core_catalog/bindings/os.lm2#L17434) — Determine whether the CPU has NEON (ARM SIMD) features.
- [`os\HasSSE`](../../docs/core_catalog/bindings/os.lm2#L17435) — Determine whether the CPU has SSE features.
- [`os\HasSSE2`](../../docs/core_catalog/bindings/os.lm2#L17436) — Determine whether the CPU has SSE2 features.
- [`os\HasSSE3`](../../docs/core_catalog/bindings/os.lm2#L17437) — Determine whether the CPU has SSE3 features.
- [`os\HasSSE41`](../../docs/core_catalog/bindings/os.lm2#L17438) — Determine whether the CPU has SSE4.1 features.
- [`os\HasSSE42`](../../docs/core_catalog/bindings/os.lm2#L17439) — Determine whether the CPU has SSE4.2 features.
- [`os\RequestAndroidPermission`](../../docs/core_catalog/bindings/os.lm2#L17471) — Request permissions at runtime, asynchronously.
- [`os\SendAndroidBackButton`](../../docs/core_catalog/bindings/os.lm2#L17477) — Trigger the Android system back button behavior.
- [`os\SendAndroidMessage`](../../docs/core_catalog/bindings/os.lm2#L17478) — Send a user command to SDLActivity.
- [`os\ShowAndroidToast`](../../docs/core_catalog/bindings/os.lm2#L17497) — Shows an Android toast notification.
- [`os\platform_destroy`](../../docs/core_catalog/bindings/os.lm2#L17606)
- [`os\platform_display`](../../docs/core_catalog/bindings/os.lm2#L17607)
- [`os\platform_get_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L17608)
- [`os\platform_has_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L17609)
- [`os\platform_hide_window`](../../docs/core_catalog/bindings/os.lm2#L17610)
- [`os\platform_init_with_opengl`](../../docs/core_catalog/bindings/os.lm2#L17611)
- [`os\platform_init_with_software`](../../docs/core_catalog/bindings/os.lm2#L17612)
- [`os\platform_make_opengl_context_current`](../../docs/core_catalog/bindings/os.lm2#L17613)
- [`os\platform_set_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L17614)
- [`os\platform_set_controller_vibration`](../../docs/core_catalog/bindings/os.lm2#L17615)
- [`os\platform_set_mouse_position`](../../docs/core_catalog/bindings/os.lm2#L17616)
- [`os\platform_set_window_position`](../../docs/core_catalog/bindings/os.lm2#L17617)
- [`os\platform_set_window_title`](../../docs/core_catalog/bindings/os.lm2#L17618)
- [`os\platform_show_cursor`](../../docs/core_catalog/bindings/os.lm2#L17619)
- [`os\platform_show_window`](../../docs/core_catalog/bindings/os.lm2#L17620)
- [`os\platform_toggle_borderless`](../../docs/core_catalog/bindings/os.lm2#L17621)
- [`os\platform_toggle_fullscreen`](../../docs/core_catalog/bindings/os.lm2#L17622)
- [`os\platform_update`](../../docs/core_catalog/bindings/os.lm2#L17623)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

| Arguments | Purpose and use |
| --- | --- |
| `threadID`, `priority`, `sdlPriority`, `schedPolicy` | A Linux thread ID selects a thread; priority/policy configures the native scheduler, while sdlPriority supplies the SDL priority for the corresponding function. |
| `callback`, `userdata`, `window`, `interval`, `callbackParam`, `enabled` | Platform hooks take a callback and user data; an iOS animation callback is associated with a window and frame interval. Enabled controls the iOS event pump. |
| `pvsn`, `x` | APR version writes its version into pvsn; gb_is_power_of_two tests integer x. |

- [`os\GetSandbox`](../../docs/core_catalog/bindings/os.lm2#L17422) — Get the application sandbox environment, if any.
- [`os\IsChromebook`](../../docs/core_catalog/bindings/os.lm2#L17442) — Query if the application is running on a Chromebook.
- [`os\IsDeXMode`](../../docs/core_catalog/bindings/os.lm2#L17443) — Query if the application is running on a Samsung DeX docking station.
- [`os\IsTV`](../../docs/core_catalog/bindings/os.lm2#L17445) — Query if the current device is a TV.
- [`os\IsTablet`](../../docs/core_catalog/bindings/os.lm2#L17446) — Query if the current device is a tablet.
- [`os\SetLinuxThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L17486) — Sets the UNIX nice value for a thread.
- [`os\SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/bindings/os.lm2#L17487) — Sets the priority (not nice level) and scheduling policy for a thread.
- [`os\SetWindowsMessageHook`](../../docs/core_catalog/bindings/os.lm2#L17493) — Set a callback for every Windows message, run before TranslateMessage().
- [`os\SetX11EventHook`](../../docs/core_catalog/bindings/os.lm2#L17494) — Set a callback for every X11 event.
- [`os\SetiOSAnimationCallback`](../../docs/core_catalog/bindings/os.lm2#L17495)
- [`os\SetiOSEventPump`](../../docs/core_catalog/bindings/os.lm2#L17496) — Use this function to enable or disable the SDL event pump on Apple iOS.
- [`os\version`](../../docs/core_catalog/bindings/os.lm2#L17689)
- [`os\apu_version`](../../docs/core_catalog/bindings/os.lm2#L17508)
- [`os\is_power_of_two`](../../docs/core_catalog/bindings/os.lm2#L17553)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`flags` is an SDL_INIT_* bitmask; the selected subsystems are initialized or shut down.

- [`os\InitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L17441) — Compatibility function to initialize the SDL library.
- [`os\QuitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L17468) — Shut down specific SDL subsystems.

### Application lifecycle

Entry points and notifications connect application startup, event handling and shutdown.

There are no arguments; each function notifies SDL of the application-lifecycle event named by that function.

- [`os\OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/bindings/os.lm2#L17459) — Let iOS apps with external event handling report onApplicationDidChangeStatusBarOrientation.
- [`os\OnApplicationDidEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L17460) — Let iOS apps with external event handling report onApplicationDidEnterBackground.
- [`os\OnApplicationDidEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L17461) — Let iOS apps with external event handling report onApplicationDidBecomeActive.
- [`os\OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/bindings/os.lm2#L17462) — Let iOS apps with external event handling report onApplicationDidReceiveMemoryWarning.
- [`os\OnApplicationWillEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L17463) — Let iOS apps with external event handling report onApplicationWillResignActive.
- [`os\OnApplicationWillEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L17464) — Let iOS apps with external event handling report onApplicationWillEnterForeground.
- [`os\OnApplicationWillTerminate`](../../docs/core_catalog/bindings/os.lm2#L17465) — Let iOS apps with external event handling report onApplicationWillTerminate.

### Characters, strings and conversions

Supporting functions compare and convert textual values.

There are no arguments; the result is the APR or APR-util version string.

- [`os\version_string`](../../docs/core_catalog/bindings/os.lm2#L17690)
- [`os\apu_version_string`](../../docs/core_catalog/bindings/os.lm2#L17509)

<a id="purpose-timing"></a>
## Time, delays and scheduling

These functions handle time and waiting; units and clock kinds are defined by each method contract.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `value`, `priority` | An SDL hint takes a name, value and replacement priority. |
| `ostime`, `aprtime`, `cont` | APR native-time get/put converts between native and APR time; cont owns a created representation. |
| `ms` | Gb_sleep_ms takes a delay in milliseconds; yield and utc_time_now take no arguments. |

- [`os\SetHintWithPriority`](../../docs/core_catalog/bindings/os.lm2#L17485) — Set a hint with a specific priority.
- [`os\os_exp_time_get`](../../docs/core_catalog/bindings/os.lm2#L17580) — Get the exploded time in the platforms native format.
- [`os\os_exp_time_put`](../../docs/core_catalog/bindings/os.lm2#L17581) — Put the exploded time in the APR format.
- [`os\os_imp_time_get`](../../docs/core_catalog/bindings/os.lm2#L17585) — Get the imploded time in the platforms native format.
- [`os\os_imp_time_put`](../../docs/core_catalog/bindings/os.lm2#L17586) — Put the imploded time in the APR format.
- [`os\sleep_ms`](../../docs/core_catalog/bindings/os.lm2#L17670)
- [`os\utc_time_now`](../../docs/core_catalog/bindings/os.lm2#L17688)
- [`os\yield`](../../docs/core_catalog/bindings/os.lm2#L17699)
- [`os\yield_thread`](../../docs/core_catalog/bindings/os.lm2#L17700)

<a id="purpose-hooks"></a>
## Signals, events and callbacks

Register a handler for an event or parameter change and remove the registration before its data becomes unavailable.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `value`, `default_value`, `callback`, `userdata` | An SDL hint is selected by name; a callback receives changes with user data, and default_value is used for boolean lookup. |
| `fmt`, `varargs`, `ap`, `statcode`, `buf`, `bufsize` | SetError formats error text; apr_strerror converts statcode to a string with explicit byte capacity. |
| `szName`, `szHookName`, `pfn`, `nOrder`, `aszPre`, `aszSucc`, `aHooks` | APR hooks are registered by name with a function, order and before/after dependencies; aHooks selects the collection to sort. |

- [`os\AddHintCallback`](../../docs/core_catalog/bindings/os.lm2#L17386) — Add a function to watch a particular hint.
- [`os\GetHint`](../../docs/core_catalog/bindings/os.lm2#L17414) — Get the value of a hint.
- [`os\GetHintBoolean`](../../docs/core_catalog/bindings/os.lm2#L17415) — Get the boolean value of a hint variable.
- [`os\RemoveHintCallback`](../../docs/core_catalog/bindings/os.lm2#L17470) — Remove a function watching a particular hint.
- [`os\ResetHint`](../../docs/core_catalog/bindings/os.lm2#L17472) — Reset a hint to the default value.
- [`os\ResetHints`](../../docs/core_catalog/bindings/os.lm2#L17473) — Reset all hints to the default values.
- [`os\SetError`](../../docs/core_catalog/bindings/os.lm2#L17482) — Set the SDL error message for the current thread.
- [`os\SetErrorV`](../../docs/core_catalog/bindings/os.lm2#L17483) — Set the SDL error message for the current thread.
- [`os\SetHint`](../../docs/core_catalog/bindings/os.lm2#L17484) — Set a hint with normal priority.
- [`os\hook_debug_show`](../../docs/core_catalog/bindings/os.lm2#L17547) — Print all of the information about the current hook.
- [`os\hook_deregister_all`](../../docs/core_catalog/bindings/os.lm2#L17548) — Remove all currently registered functions.
- [`os\hook_sort_all`](../../docs/core_catalog/bindings/os.lm2#L17549) — Sort all of the registered functions for a given hook.
- [`os\hook_sort_register`](../../docs/core_catalog/bindings/os.lm2#L17550) — Register a hook function to be sorted.
- [`os\optional_hook_add`](../../docs/core_catalog/bindings/os.lm2#L17573)
- [`os\optional_hook_get`](../../docs/core_catalog/bindings/os.lm2#L17574)
- [`os\strerror`](../../docs/core_catalog/bindings/os.lm2#L17672)

<a id="purpose-initialization"></a>
## Initialization and shutdown

Initialization creates shared application resources; shutdown releases them after dependent operations stop.

### Environment and application properties

Named parameters store environment values, settings and application properties.

`appname`, `appversion`, `appidentifier` supply basic application metadata. For an individual property, `name` selects the key and `value` supplies its value; the getter returns the stored string.

- [`os\GetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L17403) — Get metadata about your app.
- [`os\SetAppMetadata`](../../docs/core_catalog/bindings/os.lm2#L17479) — Specify basic metadata about your app.
- [`os\SetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L17480) — Specify metadata about your app through a set of properties.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `flags`, `argc`, `argv`, `env` | SDL flags selects subsystems; APR app init takes argv/environment and updates parameters for platform startup. |
| `a`, `core`, `thread` | GB affinity a holds CPU topology; core/thread selects an available hardware thread for affinity. |

- [`os\Init`](../../docs/core_catalog/bindings/os.lm2#L17440) — Initialize the SDL library.
- [`os\Quit`](../../docs/core_catalog/bindings/os.lm2#L17467) — Clean up all initialized subsystems.
- [`os\WasInit`](../../docs/core_catalog/bindings/os.lm2#L17501) — Get a mask of the specified subsystems which are currently initialized.
- [`os\app_initialize`](../../docs/core_catalog/bindings/os.lm2#L17507) — Set up an application with normalized argc, argv (and optionally env) in order to deal with platform-specific oddities, such as Win32 services, code pages and signals.
- [`os\initialize`](../../docs/core_catalog/bindings/os.lm2#L17552) — Setup any APR internal data structures.
- [`os\terminate`](../../docs/core_catalog/bindings/os.lm2#L17676) — Tear down any APR internal data structures which aren't torn down automatically. apr_terminate must be called once for every call to apr_initialize() or apr_app_initialize(). @remark An APR program must call this function at termination once it has stopped using APR services.
- [`os\terminate2`](../../docs/core_catalog/bindings/os.lm2#L17677) — Tear down any APR internal data structures which aren't torn down automatically, same as apr_terminate() @remark An APR program must call either the apr_terminate() or apr_terminate2 function once it it has finished using APR services.
- [`os\affinity_init`](../../docs/core_catalog/bindings/os.lm2#L17503)
- [`os\affinity_set`](../../docs/core_catalog/bindings/os.lm2#L17504)
- [`os\affinity_thread_count_for_core`](../../docs/core_catalog/bindings/os.lm2#L17505)

### LDAP directories

LDAP context and options prepare a connection and parse directory-service addresses.

| Arguments | Meaning and use |
| --- | --- |
| `pool`, `ldap` | APR pool and LDAP connection. `init` writes the new connection through `ldap`; get/set-option use an existing handle. |
| `hostname`, `portno`, `secure` | Server, port number and `APR_LDAP_*` security mode. |
| `option`, `invalue`, `outvalue` | Option identifier; set reads `invalue`, while get writes `outvalue`. The option determines the value type. |
| `cert_auth_file`, `cert_file_type` | Trusted-CA file and certificate type/format for TLS setup. |
| `result_err` | Output result/error description allocated from the pool. |

- [`os\ldap_get_option`](../../docs/core_catalog/bindings/os.lm2#L17555) — APR LDAP get option function
- [`os\ldap_info`](../../docs/core_catalog/bindings/os.lm2#L17556) — APR LDAP info function
- [`os\ldap_init`](../../docs/core_catalog/bindings/os.lm2#L17557) — APR LDAP initialise function
- [`os\ldap_rebind_init`](../../docs/core_catalog/bindings/os.lm2#L17562) — APR LDAP initialize rebind lock
- [`os\ldap_set_option`](../../docs/core_catalog/bindings/os.lm2#L17564) — APR LDAP set option function
- [`os\ldap_ssl_deinit`](../../docs/core_catalog/bindings/os.lm2#L17565) — APR LDAP SSL De-Initialise function
- [`os\ldap_ssl_init`](../../docs/core_catalog/bindings/os.lm2#L17566)

### Ordered storage and lookup

A skip list retains elements under a comparison order and supports lookup, insertion and deletion.

| Arguments | Purpose and use |
| --- | --- |
| `sl`, `p`, `to` | Sl is the skiplist; init creates it in pool p, and preheight takes integer to. |
| `XXX1`, `XXX2`, `myfree` | XXX1/XXX2 are APR comparator functions for element order and lookup; myfree is called for a released element. |

- [`os\skiplist_destroy`](../../docs/core_catalog/bindings/os.lm2#L17643) — Remove each element from the skip list.
- [`os\skiplist_init`](../../docs/core_catalog/bindings/os.lm2#L17650) — Allocate a new skip list
- [`os\skiplist_set_compare`](../../docs/core_catalog/bindings/os.lm2#L17667) — Set the comparison functions to be used for searching the skip list.
- [`os\skiplist_set_preheight`](../../docs/core_catalog/bindings/os.lm2#L17668) — Set a predefined maximum height for the skip list.

### Characters, strings and conversions

Supporting functions compare and convert textual values.

`a` is the gbAffinity whose resources are released by gb_affinity_destroy.

- [`os\affinity_destroy`](../../docs/core_catalog/bindings/os.lm2#L17502)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

`mask` is a 64-bit integer; the result is its number of set bits.

- [`os\count_set_bits`](../../docs/core_catalog/bindings/os.lm2#L17521)

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

`s` is a gbScratchMemory; `start` and `size` supply an external memory region and its byte length for the scratch allocator.

- [`os\scratch_memory_init`](../../docs/core_catalog/bindings/os.lm2#L17633)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

`modes` is an output gbVideoMode array, and `max_mode_count` is its element capacity. Get_fullscreen_modes returns the number of written modes; get_desktop takes no arguments and returns the desktop mode.

- [`os\video_mode_get_desktop`](../../docs/core_catalog/bindings/os.lm2#L17692)
- [`os\video_mode_get_fullscreen_modes`](../../docs/core_catalog/bindings/os.lm2#L17693)

<a id="purpose-support"></a>
## System support operations

Supporting families handle logging, environment values and value conversions.

### Logging and error messages

A category and priority characterize a log entry; an error message describes the latest operation failure.

| Arguments | Purpose and use |
| --- | --- |
| `category`, `priority`, `fmt`, `varargs`, `ap` | Log takes a category, level and format string with arguments; SetLogPriority sets a category’s message filter. |
| `prefix`, `callback`, `userdata` | Prefix supplies a level string; callback/userdata sets or retrieves the log-output function. |

- [`os\Log`](../../docs/core_catalog/bindings/os.lm2#L17449) — Log a message with SDL_LOG_CATEGORY_APPLICATION and SDL_LOG_PRIORITY_INFO.
- [`os\LogCritical`](../../docs/core_catalog/bindings/os.lm2#L17450) — Log a message with SDL_LOG_PRIORITY_CRITICAL.
- [`os\LogDebug`](../../docs/core_catalog/bindings/os.lm2#L17451) — Log a message with SDL_LOG_PRIORITY_DEBUG.
- [`os\LogInfo`](../../docs/core_catalog/bindings/os.lm2#L17453) — Log a message with SDL_LOG_PRIORITY_INFO.
- [`os\LogMessage`](../../docs/core_catalog/bindings/os.lm2#L17454) — Log a message with the specified category and priority.
- [`os\LogMessageV`](../../docs/core_catalog/bindings/os.lm2#L17455) — Log a message with the specified category and priority.
- [`os\LogTrace`](../../docs/core_catalog/bindings/os.lm2#L17456) — Log a message with SDL_LOG_PRIORITY_TRACE.
- [`os\LogVerbose`](../../docs/core_catalog/bindings/os.lm2#L17457) — Log a message with SDL_LOG_PRIORITY_VERBOSE.
- [`os\LogWarn`](../../docs/core_catalog/bindings/os.lm2#L17458) — Log a message with SDL_LOG_PRIORITY_WARN.
- [`os\GetNumLogicalCPUCores`](../../docs/core_catalog/bindings/os.lm2#L17418) — Get the number of logical CPU cores available.
- [`os\GetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L17417) — Get the priority of a particular log category.
- [`os\SetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L17490) — Set the priority of a particular log category.
- [`os\SetLogPriorityPrefix`](../../docs/core_catalog/bindings/os.lm2#L17491) — Set the text prepended to log messages of a given priority.
- [`os\ClearError`](../../docs/core_catalog/bindings/os.lm2#L17391) — Clear any previous error message for this thread.
- [`os\GetError`](../../docs/core_catalog/bindings/os.lm2#L17411) — Retrieve a message about the last error that occurred on the current thread.
- [`os\LogError`](../../docs/core_catalog/bindings/os.lm2#L17452) — Log a message with SDL_LOG_PRIORITY_ERROR.
- [`os\OutOfMemory`](../../docs/core_catalog/bindings/os.lm2#L17466) — Set an error indicating that memory allocation failed.
- [`os\GetDefaultLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L17406) — Get the default log output function.
- [`os\GetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L17416) — Get the current log output function.
- [`os\ResetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L17474) — Reset all priorities to default.
- [`os\SetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L17488) — Replace the default log output function with one of your own.
- [`os\SetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L17489) — Set the priority of all log categories.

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

- [`os\dynamic_fn_register`](../../docs/core_catalog/bindings/os.lm2#L17531)
- [`os\dynamic_fn_retrieve`](../../docs/core_catalog/bindings/os.lm2#L17532)
- [`os\generate_random_bytes`](../../docs/core_catalog/bindings/os.lm2#L17540)
- [`os\align_forward`](../../docs/core_catalog/bindings/os.lm2#L17506)
- [`os\assert_handler`](../../docs/core_catalog/bindings/os.lm2#L17510)
- [`os\binary_search`](../../docs/core_catalog/bindings/os.lm2#L17511)
- [`os\default_resize_align`](../../docs/core_catalog/bindings/os.lm2#L17522)
- [`os\dll_load`](../../docs/core_catalog/bindings/os.lm2#L17524)
- [`os\dll_unload`](../../docs/core_catalog/bindings/os.lm2#L17526)
- [`os\endian_swap16`](../../docs/core_catalog/bindings/os.lm2#L17533)
- [`os\endian_swap32`](../../docs/core_catalog/bindings/os.lm2#L17534)
- [`os\endian_swap64`](../../docs/core_catalog/bindings/os.lm2#L17535)
- [`os\key_state_update`](../../docs/core_catalog/bindings/os.lm2#L17554)
- [`os\lfence`](../../docs/core_catalog/bindings/os.lm2#L17569)
- [`os\mfence`](../../docs/core_catalog/bindings/os.lm2#L17572)
- [`os\pointer_add`](../../docs/core_catalog/bindings/os.lm2#L17624)
- [`os\pointer_add_const`](../../docs/core_catalog/bindings/os.lm2#L17625)
- [`os\pointer_diff`](../../docs/core_catalog/bindings/os.lm2#L17626)
- [`os\pointer_sub`](../../docs/core_catalog/bindings/os.lm2#L17627)
- [`os\pointer_sub_const`](../../docs/core_catalog/bindings/os.lm2#L17628)
- [`os\rdtsc`](../../docs/core_catalog/bindings/os.lm2#L17629)
- [`os\reverse`](../../docs/core_catalog/bindings/os.lm2#L17630)
- [`os\sfence`](../../docs/core_catalog/bindings/os.lm2#L17637)
- [`os\shuffle`](../../docs/core_catalog/bindings/os.lm2#L17638)
- [`os\vm_purge`](../../docs/core_catalog/bindings/os.lm2#L17697)
- [`os\vm_trim`](../../docs/core_catalog/bindings/os.lm2#L17698)
- [`os\zero_size`](../../docs/core_catalog/bindings/os.lm2#L17701)
- [`os\memchr`](../../docs/core_catalog/bindings/os.lm2#L17571)

### Users and groups

User or group identifiers and names are converted using operating-system information.

| Arguments | Meaning and use |
| --- | --- |
| `userid`, `groupid`, `username`, `groupname` | User/group identifiers and names. `*_get` finds an ID by name, `*_name_get` returns a name by ID, and `uid_current` outputs the current user/group IDs. |
| `dirname`, `p` | `dirname` receives the named user’s home directory; output strings are allocated from APR pool `p`. |
| `left`, `right` | Two identifiers of the same kind to compare. |

- [`os\gid_compare`](../../docs/core_catalog/bindings/os.lm2#L17543)
- [`os\gid_get`](../../docs/core_catalog/bindings/os.lm2#L17544) — Get the groupid for a specified group name
- [`os\gid_name_get`](../../docs/core_catalog/bindings/os.lm2#L17545) — Get the group name for a specified groupid
- [`os\uid_compare`](../../docs/core_catalog/bindings/os.lm2#L17681)
- [`os\uid_current`](../../docs/core_catalog/bindings/os.lm2#L17682) — Get the userid (and groupid) of the calling process
- [`os\uid_get`](../../docs/core_catalog/bindings/os.lm2#L17683) — Get the userid (and groupid) for the specified username
- [`os\uid_homepath_get`](../../docs/core_catalog/bindings/os.lm2#L17684) — Get the home directory for the named user
- [`os\uid_name_get`](../../docs/core_catalog/bindings/os.lm2#L17685) — Get the user name for a specified userid

### LDAP directories

LDAP context and options prepare a connection and parse directory-service addresses.

| Arguments | Meaning and use |
| --- | --- |
| `url`, `url_in`, `ludpp` | Input LDAP URL; parse functions write its parsed descriptor through `ludpp`. |
| `ld`, `bindDN`, `bindPW` | LDAP connection and bind name/password for rebinding when following a referral. |
| `pool`, `result_err` | APR pool for created data and output result/error details. |

- [`os\ldap_is_ldap_url`](../../docs/core_catalog/bindings/os.lm2#L17558) — Is this URL an ldap url? ldap://
- [`os\ldap_is_ldapi_url`](../../docs/core_catalog/bindings/os.lm2#L17559) — Is this URL an ldap socket url? ldapi://
- [`os\ldap_is_ldaps_url`](../../docs/core_catalog/bindings/os.lm2#L17560) — Is this URL an SSL ldap url? ldaps://
- [`os\ldap_rebind_add`](../../docs/core_catalog/bindings/os.lm2#L17561) — APR LDAP rebind_add function
- [`os\ldap_rebind_remove`](../../docs/core_catalog/bindings/os.lm2#L17563) — APR LDAP rebind_remove function
- [`os\ldap_url_parse`](../../docs/core_catalog/bindings/os.lm2#L17567) — Parse an LDAP URL.
- [`os\ldap_url_parse_ext`](../../docs/core_catalog/bindings/os.lm2#L17568) — Parse an LDAP URL.

### Platform handles

Conversions associate a portable resource representation with its platform handle.

| Arguments | Purpose and use |
| --- | --- |
| `thedir`, `dir`, `thefile`, `file`, `thesock`, `sock`, `apr_sock`, `os_sock_info` | APR get/put converts file/directory/socket handles between APR and the native OS. Make takes a native-socket description. |
| `ospmutex`, `pmutex`, `osshm`, `shm`, `thethd`, `thd`, `thekey`, `key` | Corresponding pairs represent a process mutex, shared memory, thread and thread-local key. |
| `pool`, `cont`, `flags`, `register_cleanup` | A pool owns the wrapper; flags select file behavior, and register_cleanup selects cleanup when the pool ends. |
| `tid1`, `tid2`, `uuid_data` | Thread_equal compares two native thread IDs; uuid_data receives a 16-byte UUID. |

- [`os\os_default_encoding`](../../docs/core_catalog/bindings/os.lm2#L17575) — Get the name of the system default character set.
- [`os\os_dir_get`](../../docs/core_catalog/bindings/os.lm2#L17576) — convert the dir from apr type to os specific type.
- [`os\os_dir_put`](../../docs/core_catalog/bindings/os.lm2#L17577) — convert the dir from os specific type to apr type.
- [`os\os_file_get`](../../docs/core_catalog/bindings/os.lm2#L17582) — convert the file from apr type to os specific type.
- [`os\os_file_put`](../../docs/core_catalog/bindings/os.lm2#L17583)
- [`os\os_global_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L17584)
- [`os\os_locale_encoding`](../../docs/core_catalog/bindings/os.lm2#L17587) — Get the name of the current locale character set.
- [`os\os_pipe_put`](../../docs/core_catalog/bindings/os.lm2#L17588) — convert the file from os specific type to apr type.
- [`os\os_pipe_put_ex`](../../docs/core_catalog/bindings/os.lm2#L17589) — convert the file from os specific type to apr type.
- [`os\os_shm_get`](../../docs/core_catalog/bindings/os.lm2#L17594) — convert the shm from apr type to os specific type.
- [`os\os_shm_put`](../../docs/core_catalog/bindings/os.lm2#L17595) — convert the shared memory from os specific type to apr type.
- [`os\os_sock_get`](../../docs/core_catalog/bindings/os.lm2#L17596) — Convert the socket from an apr type to an OS specific socket
- [`os\os_sock_make`](../../docs/core_catalog/bindings/os.lm2#L17597) — Create a socket from an existing descriptor and local and remote socket addresses.
- [`os\os_sock_put`](../../docs/core_catalog/bindings/os.lm2#L17598) — Convert a socket from the os specific type to the APR type.
- [`os\os_thread_current`](../../docs/core_catalog/bindings/os.lm2#L17599) — Get the thread ID
- [`os\os_thread_equal`](../../docs/core_catalog/bindings/os.lm2#L17600) — Compare two thread id's
- [`os\os_thread_get`](../../docs/core_catalog/bindings/os.lm2#L17601) — convert the thread to os specific type from apr type.
- [`os\os_thread_put`](../../docs/core_catalog/bindings/os.lm2#L17602) — convert the thread from os specific type to apr type.
- [`os\os_threadkey_get`](../../docs/core_catalog/bindings/os.lm2#L17603)
- [`os\os_threadkey_put`](../../docs/core_catalog/bindings/os.lm2#L17604)
- [`os\os_uuid_get`](../../docs/core_catalog/bindings/os.lm2#L17605)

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

- [`os\skiplist_add`](../../docs/core_catalog/bindings/os.lm2#L17639) — Add an element into the skip list using the existing comparison function allowing for duplicates.
- [`os\skiplist_add_compare`](../../docs/core_catalog/bindings/os.lm2#L17640) — Add an element into the skip list using the specified comparison function allowing for duplicates.
- [`os\skiplist_add_index`](../../docs/core_catalog/bindings/os.lm2#L17641) — Set the indexing functions to the specified comparison functions and rebuild the index.
- [`os\skiplist_alloc`](../../docs/core_catalog/bindings/os.lm2#L17642) — Allocate memory using the same mechanism as the skip list.
- [`os\skiplist_element`](../../docs/core_catalog/bindings/os.lm2#L17644)
- [`os\skiplist_find`](../../docs/core_catalog/bindings/os.lm2#L17645)
- [`os\skiplist_find_compare`](../../docs/core_catalog/bindings/os.lm2#L17646)
- [`os\skiplist_free`](../../docs/core_catalog/bindings/os.lm2#L17647) — Free memory using the same mechanism as the skip list.
- [`os\skiplist_getlist`](../../docs/core_catalog/bindings/os.lm2#L17648)
- [`os\skiplist_height`](../../docs/core_catalog/bindings/os.lm2#L17649)
- [`os\skiplist_insert`](../../docs/core_catalog/bindings/os.lm2#L17651) — Insert an element into the skip list using the existing comparison function if it does not already exist.
- [`os\skiplist_insert_compare`](../../docs/core_catalog/bindings/os.lm2#L17652) — Insert an element into the skip list using the specified comparison function if it does not already exist.
- [`os\skiplist_last`](../../docs/core_catalog/bindings/os.lm2#L17653)
- [`os\skiplist_last_compare`](../../docs/core_catalog/bindings/os.lm2#L17654)
- [`os\skiplist_merge`](../../docs/core_catalog/bindings/os.lm2#L17655) — Merge two skip lists.
- [`os\skiplist_next`](../../docs/core_catalog/bindings/os.lm2#L17656)
- [`os\skiplist_peek`](../../docs/core_catalog/bindings/os.lm2#L17657)
- [`os\skiplist_pop`](../../docs/core_catalog/bindings/os.lm2#L17658)
- [`os\skiplist_preheight`](../../docs/core_catalog/bindings/os.lm2#L17659)
- [`os\skiplist_previous`](../../docs/core_catalog/bindings/os.lm2#L17660)
- [`os\skiplist_remove`](../../docs/core_catalog/bindings/os.lm2#L17661)
- [`os\skiplist_remove_all`](../../docs/core_catalog/bindings/os.lm2#L17662) — Remove all elements from the skip list.
- [`os\skiplist_remove_compare`](../../docs/core_catalog/bindings/os.lm2#L17663)
- [`os\skiplist_remove_node`](../../docs/core_catalog/bindings/os.lm2#L17664) — Remove a node from the skip list.
- [`os\skiplist_replace`](../../docs/core_catalog/bindings/os.lm2#L17665) — Add an element into the skip list using the existing comparison function removing the existing duplicates.
- [`os\skiplist_replace_compare`](../../docs/core_catalog/bindings/os.lm2#L17666) — Add an element into the skip list using the specified comparison function removing the existing duplicates.
- [`os\skiplist_size`](../../docs/core_catalog/bindings/os.lm2#L17669)

### Characters, strings and conversions

Supporting functions compare and convert textual values.

| Arguments | Purpose and use |
| --- | --- |
| `str`, `string`, `c`, `value`, `base` | Character helpers take a character code; first/last occurrence searches for c in str. Integer-to-string takes a number and radix base. |
| `buffer`, `len` | UCS-2 → UTF-8 writes buffer with byte capacity len. |
| `a`, `b`, `n` | Case-insensitive comparison takes two strings; n limits comparison to their first n bytes. |

- [`os\char_first_occurence`](../../docs/core_catalog/bindings/os.lm2#L17512)
- [`os\char_is_alpha`](../../docs/core_catalog/bindings/os.lm2#L17513)
- [`os\char_is_alphanumeric`](../../docs/core_catalog/bindings/os.lm2#L17514)
- [`os\char_is_digit`](../../docs/core_catalog/bindings/os.lm2#L17515)
- [`os\char_is_hex_digit`](../../docs/core_catalog/bindings/os.lm2#L17516)
- [`os\char_is_space`](../../docs/core_catalog/bindings/os.lm2#L17517)
- [`os\char_last_occurence`](../../docs/core_catalog/bindings/os.lm2#L17518)
- [`os\char_to_lower`](../../docs/core_catalog/bindings/os.lm2#L17519)
- [`os\char_to_upper`](../../docs/core_catalog/bindings/os.lm2#L17520)
- [`os\digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L17523)
- [`os\hex_digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L17546)
- [`os\i64_to_str`](../../docs/core_catalog/bindings/os.lm2#L17551)
- [`os\u64_to_str`](../../docs/core_catalog/bindings/os.lm2#L17678)
- [`os\ucs2_to_utf8`](../../docs/core_catalog/bindings/os.lm2#L17679)
- [`os\ucs2_to_utf8_buf`](../../docs/core_catalog/bindings/os.lm2#L17680)
- [`os\strcasecmp`](../../docs/core_catalog/bindings/os.lm2#L17671)
- [`os\strncasecmp`](../../docs/core_catalog/bindings/os.lm2#L17673)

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

- [`os\scratch_allocator`](../../docs/core_catalog/bindings/os.lm2#L17631)
- [`os\scratch_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L17632)
- [`os\scratch_memory_is_in_use`](../../docs/core_catalog/bindings/os.lm2#L17634)
- [`os\temp_arena_memory_begin`](../../docs/core_catalog/bindings/os.lm2#L17674)
- [`os\temp_arena_memory_end`](../../docs/core_catalog/bindings/os.lm2#L17675)
- [`os\vm_alloc`](../../docs/core_catalog/bindings/os.lm2#L17695)
- [`os\vm_free`](../../docs/core_catalog/bindings/os.lm2#L17696)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

| Arguments | Purpose and use |
| --- | --- |
| `width`, `height`, `bits_per_pixel` | Pixel dimensions and bits per pixel form a gbVideoMode value. |
| `mode` | A gbVideoMode value is passed to the mode-availability check. |

- [`os\video_mode`](../../docs/core_catalog/bindings/os.lm2#L17691)
- [`os\video_mode_is_valid`](../../docs/core_catalog/bindings/os.lm2#L17694)

[All operator groups](../operators.en.md)
