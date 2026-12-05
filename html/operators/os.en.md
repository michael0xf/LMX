# Operating system

Operating system — the Apache APR, Apache APR-util, gb and SDL 3 libraries.

[All operator groups](../operators.en.md)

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

- `os\SDL_AppEvent` — App-implemented event entry point for SDL_MAIN_USE_CALLBACKS apps.
- `os\SDL_AppInit` — App-implemented initial entry point for SDL_MAIN_USE_CALLBACKS apps.
- `os\SDL_AppIterate` — App-implemented iteration entry point for SDL_MAIN_USE_CALLBACKS apps.
- `os\SDL_AppQuit` — App-implemented deinit entry point for SDL_MAIN_USE_CALLBACKS apps.
- `os\SDL_EnterAppMainCallbacks` — An entry point for SDL's use in SDL_MAIN_USE_CALLBACKS.
- `os\SDL_IsMainThread`
- `os\SDL_RegisterApp` — Register a win32 window class for SDL's use.
- `os\SDL_RunApp` — Initializes and launches an SDL application, by doing platform-specific initialization before calling your mainFunction and cleanups after it returns, if that is needed for a specific platform, otherwise it just calls mainFunction.
- `os\SDL_RunOnMainThread` — Call a function on the main thread during event processing.
- `os\SDL_SetMainReady` — Circumvent failure of SDL_Init() when not using SDL_main() as an entry point.
- `os\SDL_UnregisterApp` — Deregister the win32 window class from an SDL_RegisterApp call.
- `os\SDL_main` — An app-supplied function for program entry.

### Environment and application properties

Named parameters store environment values, settings and application properties.

- `os\SDL_CreateEnvironment` — Create a set of environment variables
- `os\SDL_DestroyEnvironment` — Destroy a set of environment variables.
- `os\SDL_GetEnvironment` — Get the process environment.
- `os\SDL_GetEnvironmentVariable` — Get the value of a variable in the environment.
- `os\SDL_GetEnvironmentVariables` — Get all variables in the environment.
- `os\SDL_SetEnvironmentVariable` — Set the value of a variable in the environment.
- `os\SDL_UnsetEnvironmentVariable` — Clear a variable from the environment.
- `os\SDL_getenv` — Get the value of a variable in the environment.
- `os\SDL_getenv_unsafe` — Get the value of a variable in the environment.
- `os\SDL_setenv_unsafe` — Set the value of a variable in the environment.
- `os\SDL_unsetenv_unsafe` — Clear a variable from the environment.
- `os\apr_env_delete` — Delete a variable from the environment
- `os\apr_env_get` — Get the value of an environment variable
- `os\apr_env_set` — Set the value of an environment variable
- `os\gb_set_env`
- `os\gb_unset_env`

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

- `os\SDL_GDKSuspendComplete` — Callback from the application to let the suspend continue.
- `os\SDL_GetAndroidJNIEnv` — Get the Android Java Native Interface Environment of the current thread.

### Process creation and completion

Start a process with arguments and an environment; separate methods access its streams and wait for completion.

- `os\apr_os_proc_mutex_get` — Convert the proc mutex from apr type to os specific type
- `os\apr_os_proc_mutex_get_ex` — Convert the proc mutex from apr type to os specific type, also providing the mechanism used by the apr mutex.
- `os\apr_os_proc_mutex_put` — Convert the proc mutex from os specific type to apr type
- `os\apr_os_proc_mutex_put_ex` — Convert the proc mutex from os specific type to apr type, using the specified mechanism.
- `os\gb_dll_proc_address`

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

- `os\gb_exit`

<a id="purpose-libraries"></a>
## Dynamic modules

Load a module, locate a named symbol and keep the module loaded while using the returned address.

- `os\SDL_LoadFunction` — Look up the address of the named function in a shared object.
- `os\SDL_LoadObject` — Dynamically load a shared object.
- `os\SDL_UnloadObject` — Unload a shared object from memory.
- `os\apr_dso_error` — Report more information when a DSO function fails.
- `os\apr_dso_load` — Load a DSO library.
- `os\apr_dso_sym` — Load a symbol from a DSO handle.
- `os\apr_dso_unload` — Close a DSO library.
- `os\apr_os_dso_handle_get` — convert the apr dso handle into an os specific one
- `os\apr_os_dso_handle_put` — convert the dso handle from os specific to apr

<a id="purpose-platform"></a>
## Platform information

Queries return properties of the current OS, processor and platform resources.

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

- `os\SDL_GetAndroidActivity` — Retrieve the Java instance of the Android activity class.
- `os\SDL_GetAndroidCachePath` — Get the path used for caching data for this Android application.
- `os\SDL_GetAndroidExternalStoragePath` — Get the path used for external storage for this Android application.
- `os\SDL_GetAndroidExternalStorageState` — Get the current state of external storage for this Android application.
- `os\SDL_GetAndroidInternalStoragePath` — Get the path used for internal storage for this Android application.
- `os\SDL_GetAndroidSDKVersion` — Query Android API level of the current device.
- `os\SDL_GetCPUCacheLineSize` — Determine the L1 cache line size of the CPU.
- `os\SDL_GetDXGIOutputInfo` — Get the DXGI Adapter and Output indices for the specified display.
- `os\SDL_GetDirect3D9AdapterIndex` — Get the D3D9 adapter index that matches the specified display.
- `os\SDL_GetGDKDefaultUser` — Gets a reference to the default user handle for GDK.
- `os\SDL_GetGDKTaskQueue` — Gets a reference to the global async task queue handle for GDK, initializing if needed.
- `os\SDL_GetPowerInfo` — Get the current power supply details.
- `os\SDL_GetRevision` — Get the code revision of the SDL library that is linked against your program.
- `os\SDL_GetSIMDAlignment` — Report the alignment this system needs for SIMD allocations.
- `os\SDL_GetSystemPageSize` — Report the size of a page of memory.
- `os\SDL_GetSystemRAM` — Get the amount of RAM configured in the system.
- `os\SDL_GetVersion` — Get the version of SDL that is linked against your program.
- `os\SDL_HasARMSIMD` — Determine whether the CPU has ARM SIMD (ARMv6) features.
- `os\SDL_HasAVX` — Determine whether the CPU has AVX features.
- `os\SDL_HasAVX2` — Determine whether the CPU has AVX2 features.
- `os\SDL_HasAVX512F` — Determine whether the CPU has AVX-512F (foundation) features.
- `os\SDL_HasAltiVec` — Determine whether the CPU has AltiVec features.
- `os\SDL_HasLASX` — Determine whether the CPU has LASX (LOONGARCH SIMD) features.
- `os\SDL_HasLSX` — Determine whether the CPU has LSX (LOONGARCH SIMD) features.
- `os\SDL_HasMMX` — Determine whether the CPU has MMX features.
- `os\SDL_HasNEON` — Determine whether the CPU has NEON (ARM SIMD) features.
- `os\SDL_HasSSE` — Determine whether the CPU has SSE features.
- `os\SDL_HasSSE2` — Determine whether the CPU has SSE2 features.
- `os\SDL_HasSSE3` — Determine whether the CPU has SSE3 features.
- `os\SDL_HasSSE41` — Determine whether the CPU has SSE4.1 features.
- `os\SDL_HasSSE42` — Determine whether the CPU has SSE4.2 features.
- `os\SDL_RequestAndroidPermission` — Request permissions at runtime, asynchronously.
- `os\SDL_SendAndroidBackButton` — Trigger the Android system back button behavior.
- `os\SDL_SendAndroidMessage` — Send a user command to SDLActivity.
- `os\SDL_ShowAndroidToast` — Shows an Android toast notification.
- `os\gb_platform_destroy`
- `os\gb_platform_display`
- `os\gb_platform_get_clipboard_text`
- `os\gb_platform_has_clipboard_text`
- `os\gb_platform_hide_window`
- `os\gb_platform_init_with_opengl`
- `os\gb_platform_init_with_software`
- `os\gb_platform_make_opengl_context_current`
- `os\gb_platform_set_clipboard_text`
- `os\gb_platform_set_controller_vibration`
- `os\gb_platform_set_mouse_position`
- `os\gb_platform_set_window_position`
- `os\gb_platform_set_window_title`
- `os\gb_platform_show_cursor`
- `os\gb_platform_show_window`
- `os\gb_platform_toggle_borderless`
- `os\gb_platform_toggle_fullscreen`
- `os\gb_platform_update`

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

- `os\SDL_GetSandbox` — Get the application sandbox environment, if any.
- `os\SDL_IsChromebook` — Query if the application is running on a Chromebook.
- `os\SDL_IsDeXMode` — Query if the application is running on a Samsung DeX docking station.
- `os\SDL_IsTV` — Query if the current device is a TV.
- `os\SDL_IsTablet` — Query if the current device is a tablet.
- `os\SDL_SetLinuxThreadPriority` — Sets the UNIX nice value for a thread.
- `os\SDL_SetLinuxThreadPriorityAndPolicy` — Sets the priority (not nice level) and scheduling policy for a thread.
- `os\SDL_SetWindowsMessageHook` — Set a callback for every Windows message, run before TranslateMessage().
- `os\SDL_SetX11EventHook` — Set a callback for every X11 event.
- `os\SDL_SetiOSAnimationCallback`
- `os\SDL_SetiOSEventPump` — Use this function to enable or disable the SDL event pump on Apple iOS.
- `os\apr_version`
- `os\apu_version`
- `os\gb_is_power_of_two`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `os\SDL_InitSubSystem` — Compatibility function to initialize the SDL library.
- `os\SDL_QuitSubSystem` — Shut down specific SDL subsystems.

### Application lifecycle

Entry points and notifications connect application startup, event handling and shutdown.

- `os\SDL_OnApplicationDidChangeStatusBarOrientation` — Let iOS apps with external event handling report onApplicationDidChangeStatusBarOrientation.
- `os\SDL_OnApplicationDidEnterBackground` — Let iOS apps with external event handling report onApplicationDidEnterBackground.
- `os\SDL_OnApplicationDidEnterForeground` — Let iOS apps with external event handling report onApplicationDidBecomeActive.
- `os\SDL_OnApplicationDidReceiveMemoryWarning` — Let iOS apps with external event handling report onApplicationDidReceiveMemoryWarning.
- `os\SDL_OnApplicationWillEnterBackground` — Let iOS apps with external event handling report onApplicationWillResignActive.
- `os\SDL_OnApplicationWillEnterForeground` — Let iOS apps with external event handling report onApplicationWillEnterForeground.
- `os\SDL_OnApplicationWillTerminate` — Let iOS apps with external event handling report onApplicationWillTerminate.

### Characters, strings and conversions

Supporting functions compare and convert textual values.

- `os\apr_version_string`
- `os\apu_version_string`

<a id="purpose-timing"></a>
## Time, delays and scheduling

These functions handle time and waiting; units and clock kinds are defined by each method contract.

- `os\SDL_SetHintWithPriority` — Set a hint with a specific priority.
- `os\apr_os_exp_time_get` — Get the exploded time in the platforms native format.
- `os\apr_os_exp_time_put` — Put the exploded time in the APR format.
- `os\apr_os_imp_time_get` — Get the imploded time in the platforms native format.
- `os\apr_os_imp_time_put` — Put the imploded time in the APR format.
- `os\gb_sleep_ms`
- `os\gb_utc_time_now`
- `os\gb_yield`
- `os\gb_yield_thread`

<a id="purpose-hooks"></a>
## Signals, events and callbacks

Register a handler for an event or parameter change and remove the registration before its data becomes unavailable.

- `os\SDL_AddHintCallback` — Add a function to watch a particular hint.
- `os\SDL_GetHint` — Get the value of a hint.
- `os\SDL_GetHintBoolean` — Get the boolean value of a hint variable.
- `os\SDL_RemoveHintCallback` — Remove a function watching a particular hint.
- `os\SDL_ResetHint` — Reset a hint to the default value.
- `os\SDL_ResetHints` — Reset all hints to the default values.
- `os\SDL_SetError` — Set the SDL error message for the current thread.
- `os\SDL_SetErrorV` — Set the SDL error message for the current thread.
- `os\SDL_SetHint` — Set a hint with normal priority.
- `os\apr_hook_debug_show` — Print all of the information about the current hook.
- `os\apr_hook_deregister_all` — Remove all currently registered functions.
- `os\apr_hook_sort_all` — Sort all of the registered functions for a given hook.
- `os\apr_hook_sort_register` — Register a hook function to be sorted.
- `os\apr_optional_hook_add`
- `os\apr_optional_hook_get`
- `os\apr_strerror`

<a id="purpose-initialization"></a>
## Initialization and shutdown

Initialization creates shared application resources; shutdown releases them after dependent operations stop.

### Environment and application properties

Named parameters store environment values, settings and application properties.

- `os\SDL_GetAppMetadataProperty` — Get metadata about your app.
- `os\SDL_SetAppMetadata` — Specify basic metadata about your app.
- `os\SDL_SetAppMetadataProperty` — Specify metadata about your app through a set of properties.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `os\SDL_Init` — Initialize the SDL library.
- `os\SDL_Quit` — Clean up all initialized subsystems.
- `os\SDL_WasInit` — Get a mask of the specified subsystems which are currently initialized.
- `os\apr_app_initialize` — Set up an application with normalized argc, argv (and optionally env) in order to deal with platform-specific oddities, such as Win32 services, code pages and signals.
- `os\apr_initialize` — Setup any APR internal data structures.
- `os\apr_terminate` — Tear down any APR internal data structures which aren't torn down automatically. apr_terminate must be called once for every call to apr_initialize() or apr_app_initialize(). @remark An APR program must call this function at termination once it has stopped using APR services.
- `os\apr_terminate2` — Tear down any APR internal data structures which aren't torn down automatically, same as apr_terminate() @remark An APR program must call either the apr_terminate() or apr_terminate2 function once it it has finished using APR services.
- `os\gb_affinity_init`
- `os\gb_affinity_set`
- `os\gb_affinity_thread_count_for_core`

### LDAP directories

LDAP context and options prepare a connection and parse directory-service addresses.

- `os\apr_ldap_get_option` — APR LDAP get option function
- `os\apr_ldap_info` — APR LDAP info function
- `os\apr_ldap_init` — APR LDAP initialise function
- `os\apr_ldap_rebind_init` — APR LDAP initialize rebind lock
- `os\apr_ldap_set_option` — APR LDAP set option function
- `os\apr_ldap_ssl_deinit` — APR LDAP SSL De-Initialise function
- `os\apr_ldap_ssl_init`

### Ordered storage and lookup

A skip list retains elements under a comparison order and supports lookup, insertion and deletion.

- `os\apr_skiplist_destroy` — Remove each element from the skip list.
- `os\apr_skiplist_init` — Allocate a new skip list
- `os\apr_skiplist_set_compare` — Set the comparison functions to be used for searching the skip list.
- `os\apr_skiplist_set_preheight` — Set a predefined maximum height for the skip list.

### Characters, strings and conversions

Supporting functions compare and convert textual values.

- `os\gb_affinity_destroy`

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

- `os\gb_count_set_bits`

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

- `os\gb_scratch_memory_init`

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

- `os\gb_video_mode_get_desktop`
- `os\gb_video_mode_get_fullscreen_modes`

<a id="purpose-support"></a>
## System support operations

Supporting families handle logging, environment values and value conversions.

### Logging and error messages

A category and priority characterize a log entry; an error message describes the latest operation failure.

- `os\SDL_Log` — Log a message with SDL_LOG_CATEGORY_APPLICATION and SDL_LOG_PRIORITY_INFO.
- `os\SDL_LogCritical` — Log a message with SDL_LOG_PRIORITY_CRITICAL.
- `os\SDL_LogDebug` — Log a message with SDL_LOG_PRIORITY_DEBUG.
- `os\SDL_LogInfo` — Log a message with SDL_LOG_PRIORITY_INFO.
- `os\SDL_LogMessage` — Log a message with the specified category and priority.
- `os\SDL_LogMessageV` — Log a message with the specified category and priority.
- `os\SDL_LogTrace` — Log a message with SDL_LOG_PRIORITY_TRACE.
- `os\SDL_LogVerbose` — Log a message with SDL_LOG_PRIORITY_VERBOSE.
- `os\SDL_LogWarn` — Log a message with SDL_LOG_PRIORITY_WARN.
- `os\SDL_GetNumLogicalCPUCores` — Get the number of logical CPU cores available.
- `os\SDL_GetLogPriority` — Get the priority of a particular log category.
- `os\SDL_SetLogPriority` — Set the priority of a particular log category.
- `os\SDL_SetLogPriorityPrefix` — Set the text prepended to log messages of a given priority.
- `os\SDL_ClearError` — Clear any previous error message for this thread.
- `os\SDL_GetError` — Retrieve a message about the last error that occurred on the current thread.
- `os\SDL_LogError` — Log a message with SDL_LOG_PRIORITY_ERROR.
- `os\SDL_OutOfMemory` — Set an error indicating that memory allocation failed.
- `os\SDL_GetDefaultLogOutputFunction` — Get the default log output function.
- `os\SDL_GetLogOutputFunction` — Get the current log output function.
- `os\SDL_ResetLogPriorities` — Reset all priorities to default.
- `os\SDL_SetLogOutputFunction` — Replace the default log output function with one of your own.
- `os\SDL_SetLogPriorities` — Set the priority of all log categories.

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

- `os\apr_dynamic_fn_register`
- `os\apr_dynamic_fn_retrieve`
- `os\apr_generate_random_bytes`
- `os\gb_align_forward`
- `os\gb_assert_handler`
- `os\gb_binary_search`
- `os\gb_default_resize_align`
- `os\gb_dll_load`
- `os\gb_dll_unload`
- `os\gb_endian_swap16`
- `os\gb_endian_swap32`
- `os\gb_endian_swap64`
- `os\gb_key_state_update`
- `os\gb_lfence`
- `os\gb_mfence`
- `os\gb_pointer_add`
- `os\gb_pointer_add_const`
- `os\gb_pointer_diff`
- `os\gb_pointer_sub`
- `os\gb_pointer_sub_const`
- `os\gb_rdtsc`
- `os\gb_reverse`
- `os\gb_sfence`
- `os\gb_shuffle`
- `os\gb_vm_purge`
- `os\gb_vm_trim`
- `os\gb_zero_size`
- `os\memchr`

### Users and groups

User or group identifiers and names are converted using operating-system information.

- `os\apr_gid_compare`
- `os\apr_gid_get` — Get the groupid for a specified group name
- `os\apr_gid_name_get` — Get the group name for a specified groupid
- `os\apr_uid_compare`
- `os\apr_uid_current` — Get the userid (and groupid) of the calling process
- `os\apr_uid_get` — Get the userid (and groupid) for the specified username
- `os\apr_uid_homepath_get` — Get the home directory for the named user
- `os\apr_uid_name_get` — Get the user name for a specified userid

### LDAP directories

LDAP context and options prepare a connection and parse directory-service addresses.

- `os\apr_ldap_is_ldap_url` — Is this URL an ldap url? ldap://
- `os\apr_ldap_is_ldapi_url` — Is this URL an ldap socket url? ldapi://
- `os\apr_ldap_is_ldaps_url` — Is this URL an SSL ldap url? ldaps://
- `os\apr_ldap_rebind_add` — APR LDAP rebind_add function
- `os\apr_ldap_rebind_remove` — APR LDAP rebind_remove function
- `os\apr_ldap_url_parse` — Parse an LDAP URL.
- `os\apr_ldap_url_parse_ext` — Parse an LDAP URL.

### Platform handles

Conversions associate a portable resource representation with its platform handle.

- `os\apr_os_default_encoding` — Get the name of the system default character set.
- `os\apr_os_dir_get` — convert the dir from apr type to os specific type.
- `os\apr_os_dir_put` — convert the dir from os specific type to apr type.
- `os\apr_os_file_get` — convert the file from apr type to os specific type.
- `os\apr_os_file_put`
- `os\apr_os_global_mutex_get`
- `os\apr_os_locale_encoding` — Get the name of the current locale character set.
- `os\apr_os_pipe_put` — convert the file from os specific type to apr type.
- `os\apr_os_pipe_put_ex` — convert the file from os specific type to apr type.
- `os\apr_os_shm_get` — convert the shm from apr type to os specific type.
- `os\apr_os_shm_put` — convert the shared memory from os specific type to apr type.
- `os\apr_os_sock_get` — Convert the socket from an apr type to an OS specific socket
- `os\apr_os_sock_make` — Create a socket from an existing descriptor and local and remote socket addresses.
- `os\apr_os_sock_put` — Convert a socket from the os specific type to the APR type.
- `os\apr_os_thread_current` — Get the thread ID
- `os\apr_os_thread_equal` — Compare two thread id's
- `os\apr_os_thread_get` — convert the thread to os specific type from apr type.
- `os\apr_os_thread_put` — convert the thread from os specific type to apr type.
- `os\apr_os_threadkey_get`
- `os\apr_os_threadkey_put`
- `os\apr_os_uuid_get`

### Ordered storage and lookup

A skip list retains elements under a comparison order and supports lookup, insertion and deletion.

- `os\apr_skiplist_add` — Add an element into the skip list using the existing comparison function allowing for duplicates.
- `os\apr_skiplist_add_compare` — Add an element into the skip list using the specified comparison function allowing for duplicates.
- `os\apr_skiplist_add_index` — Set the indexing functions to the specified comparison functions and rebuild the index.
- `os\apr_skiplist_alloc` — Allocate memory using the same mechanism as the skip list.
- `os\apr_skiplist_element`
- `os\apr_skiplist_find`
- `os\apr_skiplist_find_compare`
- `os\apr_skiplist_free` — Free memory using the same mechanism as the skip list.
- `os\apr_skiplist_getlist`
- `os\apr_skiplist_height`
- `os\apr_skiplist_insert` — Insert an element into the skip list using the existing comparison function if it does not already exist.
- `os\apr_skiplist_insert_compare` — Insert an element into the skip list using the specified comparison function if it does not already exist.
- `os\apr_skiplist_last`
- `os\apr_skiplist_last_compare`
- `os\apr_skiplist_merge` — Merge two skip lists.
- `os\apr_skiplist_next`
- `os\apr_skiplist_peek`
- `os\apr_skiplist_pop`
- `os\apr_skiplist_preheight`
- `os\apr_skiplist_previous`
- `os\apr_skiplist_remove`
- `os\apr_skiplist_remove_all` — Remove all elements from the skip list.
- `os\apr_skiplist_remove_compare`
- `os\apr_skiplist_remove_node` — Remove a node from the skip list.
- `os\apr_skiplist_replace` — Add an element into the skip list using the existing comparison function removing the existing duplicates.
- `os\apr_skiplist_replace_compare` — Add an element into the skip list using the specified comparison function removing the existing duplicates.
- `os\apr_skiplist_size`

### Characters, strings and conversions

Supporting functions compare and convert textual values.

- `os\gb_char_first_occurence`
- `os\gb_char_is_alpha`
- `os\gb_char_is_alphanumeric`
- `os\gb_char_is_digit`
- `os\gb_char_is_hex_digit`
- `os\gb_char_is_space`
- `os\gb_char_last_occurence`
- `os\gb_char_to_lower`
- `os\gb_char_to_upper`
- `os\gb_digit_to_int`
- `os\gb_hex_digit_to_int`
- `os\gb_i64_to_str`
- `os\gb_u64_to_str`
- `os\gb_ucs2_to_utf8`
- `os\gb_ucs2_to_utf8_buf`
- `os\strcasecmp`
- `os\strncasecmp`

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

- `os\gb_scratch_allocator`
- `os\gb_scratch_allocator_proc`
- `os\gb_scratch_memory_is_in_use`
- `os\gb_temp_arena_memory_begin`
- `os\gb_temp_arena_memory_end`
- `os\gb_vm_alloc`
- `os\gb_vm_free`

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

- `os\gb_video_mode`
- `os\gb_video_mode_is_valid`

[All operator groups](../operators.en.md)
