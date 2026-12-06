# Operating system

Operating system — the Apache APR, Apache APR-util, gb and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os`.

System operations expose processes, environment settings, platform information and application resources. Choose a section by resource: loading a module, running a process, logging and time each have their own setup and completion steps.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L1564) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L14) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L1377) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5428) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`os\AppEvent`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16433e8a99b7f38b)

  App-implemented event entry point for SDL_MAIN_USE_CALLBACKS apps.

  **Result:** SDL_APP_FAILURE to terminate with an error, SDL_APP_SUCCESS to
  terminate with success, SDL_APP_CONTINUE to continue.

  **Call form:** application/port-owned hook requires an explicit owner implementation

  Source: [load-bitmaps.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/examples/asyncio/01-load-bitmaps/load-bitmaps.c#L60) · [SDL_main.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16433e8a99b7f38b).

- [`os\AppInit`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1777e9ffd18d1ac6)

  App-implemented initial entry point for SDL_MAIN_USE_CALLBACKS apps.

  **Result:** SDL_APP_FAILURE to terminate with an error, SDL_APP_SUCCESS to
  terminate with success, SDL_APP_CONTINUE to continue.

  **Call form:** application/port-owned hook requires an explicit owner implementation

  Source: [load-bitmaps.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/examples/asyncio/01-load-bitmaps/load-bitmaps.c#L26) · [SDL_main.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1777e9ffd18d1ac6).

- [`os\AppIterate`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f7223a500a4c7b4)

  App-implemented iteration entry point for SDL_MAIN_USE_CALLBACKS apps.

  **Result:** SDL_APP_FAILURE to terminate with an error, SDL_APP_SUCCESS to
  terminate with success, SDL_APP_CONTINUE to continue.

  **Call form:** application/port-owned hook requires an explicit owner implementation

  Source: [load-bitmaps.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/examples/asyncio/01-load-bitmaps/load-bitmaps.c#L70) · [SDL_main.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f7223a500a4c7b4).

- [`os\AppQuit`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ebd2fb37871bcc9c)

  App-implemented deinit entry point for SDL_MAIN_USE_CALLBACKS apps.

  **Call form:** application/port-owned hook requires an explicit owner implementation

  Source: [load-bitmaps.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/examples/asyncio/01-load-bitmaps/load-bitmaps.c#L113) · [SDL_main.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ebd2fb37871bcc9c).

- [`os\EnterAppMainCallbacks`](../../docs/core_catalog/bindings/os.lm2#L5945)

  An entry point for SDL's use in SDL_MAIN_USE_CALLBACKS.

  **Result:** standard Unix main return value.

  **Call shape:**

  ```lm2
  os\sdl\EnterAppMainCallbacks(argc := input_argc; argv := input_argv; appinit := input_appinit; appiter := input_appiter; appevent := input_appevent; appquit := input_appquit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_main.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L584) · [SDL_main.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L609)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2a983008b88633a).

- [`os\IsMainThread`](../../docs/core_catalog/bindings/os.lm2#L6220)

  Return whether this is the main thread.

  **Result:** true if this thread is the main thread, or false otherwise.

  **Call shape:**

  ```lm2
  os\sdl\IsMainThread()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_init.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L312) · [SDL_init.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d101cc35c238a113).

- [`os\RegisterApp`](../../docs/core_catalog/bindings/os.lm2#L5828)

  Register a win32 window class for SDL's use.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\RegisterApp(name := input_name; style := input_style; hInst := input_hInst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_main.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L614) · [SDL_main.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2c3d41a0b2497a3).

- [`os\RunApp`](../../docs/core_catalog/bindings/os.lm2#L5969)

  Initializes and launches an SDL application, by doing platform-specific initialization before calling your mainFunction and cleanups after it returns, if that is needed for a specific platform, otherwise it just calls mainFunction.

  **Result:** the return value from mainFunction: 0 on success, otherwise
  failure; SDL_GetError() might have more information on the
  failure.

  **Call shape:**

  ```lm2
  os\sdl\RunApp(argc := input_argc; argv := input_argv; mainFunction := input_mainFunction; reserved := input_reserved)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_sysmain_runapp.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/main/windows/SDL_sysmain_runapp.c#L28) · [SDL_main.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58b8860345fb186f).

- [`os\RunOnMainThread`](../../docs/core_catalog/bindings/os.lm2#L5682)

  Call a function on the main thread during event processing.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\RunOnMainThread(callback := input_callback; userdata := input_userdata; wait_complete := input_wait_complete)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_init.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L343) · [SDL_init.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_47a3c881b263302a).

- [`os\SetMainReady`](../../docs/core_catalog/bindings/os.lm2#L6448)

  Circumvent failure of SDL_Init() when not using SDL_main() as an entry point.

  **Call shape:**

  ```lm2
  os\sdl\SetMainReady()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_main.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L534) · [SDL_main.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3e399e4afaaea0e0).

- [`os\UnregisterApp`](../../docs/core_catalog/bindings/os.lm2#L6454)

  Deregister the win32 window class from an SDL_RegisterApp call.

  **Call shape:**

  ```lm2
  os\sdl\UnregisterApp()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_windowsevents.c:2862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/windows/SDL_windowsevents.c#L2862) · [SDL_main.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L643)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39150ed3c0075b9f).

- [`os\main`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_293475c79c20503d)

  An app-supplied function for program entry.

  **Result:** an ANSI-C main return code; generally 0 is considered successful
  program completion, and small non-zero values are considered
  errors.

  **Call form:** application/port-owned hook requires an explicit owner implementation

  Source: [SDL_main.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L501) · [SDL_main.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_293475c79c20503d).

### Environment and application properties

Named parameters store environment values, settings and application properties.

| Arguments | Purpose and use |
| --- | --- |
| `env`, `populated` | An SDL environment holds variables; populated selects copying the current process environment on creation. |
| `name`, `envvar`, `value`, `overwrite` | A name selects a variable; a setter stores value, and overwrite permits replacement. APR env_get writes the found value through output value. |
| `pool` | The APR pool owns a returned string-value copy. |

- [`os\CreateEnvironment`](../../docs/core_catalog/bindings/os.lm2#L5509)

  Create a set of environment variables

  **Result:** a pointer to the new environment or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape:**

  ```lm2
  os\sdl\CreateEnvironment(populated := input_populated)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:1675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1675) · [SDL_stdinc.h:1695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1695)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49e2d8e9e0cf1f7a).

- [`os\DestroyEnvironment`](../../docs/core_catalog/bindings/os.lm2#L6477)

  Destroy a set of environment variables.

  **Call shape:**

  ```lm2
  os\sdl\DestroyEnvironment(env := input_env)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1783) · [SDL_stdinc.h:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1795)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b176b03917fb8f2).

- [`os\GetEnvironment`](../../docs/core_catalog/bindings/os.lm2#L6358)

  Get the process environment.

  **Result:** a pointer to the environment for the process or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape:**

  ```lm2
  os\sdl\GetEnvironment()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_stdinc.h:1652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1652) · [SDL_stdinc.h:1673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1673)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0dd8ca0d8e317684).

- [`os\GetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L5996)

  Get the value of a variable in the environment.

  **Result:** a pointer to the value of the variable or NULL if it can't be
  found.

  **Call shape:**

  ```lm2
  os\sdl\GetEnvironmentVariable(env := input_env; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:1697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1697) · [SDL_stdinc.h:1715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ac6eab9fd1974fe).

- [`os\GetEnvironmentVariables`](../../docs/core_catalog/bindings/os.lm2#L6468)

  Get all variables in the environment.

  **Result:** a NULL terminated array of pointers to environment variables in
  the form "variable=value" or NULL on failure; call SDL_GetError()
  for more information. This is a single allocation that should be
  freed with SDL_free() when it is no longer needed.

  **Call shape:**

  ```lm2
  os\sdl\GetEnvironmentVariables(env := input_env)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:1717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1717) · [SDL_stdinc.h:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1736)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e2f2a62dfd4e5bf).

- [`os\SetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L6015)

  Set the value of a variable in the environment.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\SetEnvironmentVariable(env := input_env; name := input_name; value := input_value; overwrite := input_overwrite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:1738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1738) · [SDL_stdinc.h:1760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1760)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae736995ea2c6229).

- [`os\UnsetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L5983)

  Clear a variable from the environment.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\UnsetEnvironmentVariable(env := input_env; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:1762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1762) · [SDL_stdinc.h:1781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1781)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2cd888fe531c9cf6).

- [`os\getenv`](../../docs/core_catalog/bindings/os.lm2#L5564)

  Get the value of a variable in the environment.

  **Result:** a pointer to the value of the variable or NULL if it can't be
  found.

  **Call shape:**

  ```lm2
  os\sdl\getenv(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:1797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1797) · [SDL_stdinc.h:1812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1812)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da1d10744d2ccfef).

- [`os\getenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L5571)

  Get the value of a variable in the environment.

  **Result:** a pointer to the value of the variable or NULL if it can't be
  found.

  **Call shape:**

  ```lm2
  os\sdl\getenv_unsafe(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:1814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1814) · [SDL_stdinc.h:1836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1836)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f72c3a1b39c910a).

- [`os\setenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L5859)

  Set the value of a variable in the environment.

  **Result:** 0 on success, -1 on error.

  **Call shape:**

  ```lm2
  os\sdl\setenv_unsafe(name := input_name; value := input_value; overwrite := input_overwrite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:1838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1838) · [SDL_stdinc.h:1854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1854)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5793bd5f4d36ffd).

- [`os\unsetenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L5582)

  Clear a variable from the environment.

  **Result:** 0 on success, -1 on error.

  **Call shape:**

  ```lm2
  os\sdl\unsetenv_unsafe(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_getenv.c:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_getenv.c#L479) · [SDL_stdinc.h:1856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1856)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6dfc0e14e44717b5).

- [`os\env_delete`](../../docs/core_catalog/bindings/os.lm2#L164)

  Delete a variable from the environment

  **Call shape:**

  ```lm2
  os\apr\env_delete(envvar := input_envvar; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_env.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L54) · [apr_env.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_07eebfbbe25f6baf).

- [`os\env_get`](../../docs/core_catalog/bindings/os.lm2#L1073)

  Get the value of an environment variable

  **Call shape:**

  ```lm2
  os\apr\env_get(value := input_value; envvar := input_envvar; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_env.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L36) · [apr_env.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ba986ba3495420e2).

- [`os\env_set`](../../docs/core_catalog/bindings/os.lm2#L137)

  Set the value of an environment variable

  **Call shape:**

  ```lm2
  os\apr\env_set(envvar := input_envvar; value := input_value; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_env.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L45) · [apr_env.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a171191e79501ac3).

- [`os\set_env`](../../docs/core_catalog/bindings/os.lm2#L1659)

  **Call shape:**

  ```lm2
  os\gb\set_env(name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2150](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2150)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f56591458d7bf7d7).

- [`os\unset_env`](../../docs/core_catalog/bindings/os.lm2#L1649)

  **Call shape:**

  ```lm2
  os\gb\unset_env(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2151](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2151)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2d35e76072c95fdd).

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

There are no arguments: SDL_GDKSuspendComplete notifies the system that suspend preparation is complete; SDL_GetAndroidJNIEnv returns the current thread’s JNI environment.

- [`os\GDKSuspendComplete`](../../docs/core_catalog/bindings/os.lm2#L6376)

  Callback from the application to let the suspend continue.

  **Call shape:**

  ```lm2
  os\sdl\GDKSuspendComplete()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_main.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L664) · [SDL_main.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_main.h#L688)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2291481e9710e35a).

- [`os\GetAndroidJNIEnv`](../../docs/core_catalog/bindings/os.lm2#L6347)

  Get the Android Java Native Interface Environment of the current thread.

  **Result:** a pointer to Java native interface object (JNIEnv) to which the
  current thread is attached, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape:**

  ```lm2
  os\sdl\GetAndroidJNIEnv()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_android.c:2815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/core/android/SDL_android.c#L2815) · [SDL_system.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f213fa675fa533a2).

### Process creation and completion

Start a process with arguments and an environment; separate methods access its streams and wait for completion.

| Arguments | Purpose and use |
| --- | --- |
| `ospmutex`, `pmutex`, `mech`, `cont`, `register_cleanup` | APR converts native and APR process-mutex forms; mech selects the mechanism, cont the pool, and register_cleanup cleanup registration. |
| `dll`, `proc_name` | A GB DLL handle and exported-function name; the result is the found function’s address. |

- [`os\os_proc_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L289)

  Convert the proc mutex from apr type to os specific type

  **Call shape:**

  ```lm2
  os\apr\os_proc_mutex_get(ospmutex := input_ospmutex; pmutex := input_pmutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L250) · [apr_portable.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f73beff92e8eee36).

- [`os\os_proc_mutex_get_ex`](../../docs/core_catalog/bindings/os.lm2#L305)

  Convert the proc mutex from apr type to os specific type, also providing the mechanism used by the apr mutex. Allows for disambiguation for platforms with multiple mechanisms available.

  **Call shape:**

  ```lm2
  os\apr\os_proc_mutex_get_ex(ospmutex := input_ospmutex; pmutex := input_pmutex; mech := input_mech)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L258) · [apr_portable.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_103e1f21caace1ff).

- [`os\os_proc_mutex_put`](../../docs/core_catalog/bindings/os.lm2#L918)

  Convert the proc mutex from os specific type to apr type

  **Call shape:**

  ```lm2
  os\apr\os_proc_mutex_put(pmutex := input_pmutex; ospmutex := input_ospmutex; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L431) · [apr_portable.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_380e841a4697e681).

- [`os\os_proc_mutex_put_ex`](../../docs/core_catalog/bindings/os.lm2#L903)

  Convert the proc mutex from os specific type to apr type, using the specified mechanism. Allows for disambiguation for platforms with multiple mechanisms available.

  **Call shape:**

  ```lm2
  os\apr\os_proc_mutex_put_ex(pmutex := input_pmutex; ospmutex := input_ospmutex; mech := input_mech; register_cleanup := input_register_cleanup; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L441) · [apr_portable.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_daf00ada496a008e).

- [`os\dll_proc_address`](../../docs/core_catalog/bindings/os.lm2#L1826)

  **Call shape:**

  ```lm2
  os\gb\dll_proc_address(dll := input_dll; proc_name := input_proc_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2109](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2109)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b34e3a65d224ff34).

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

`code` is the process exit code passed to gb_exit.

- [`os\exit`](../../docs/core_catalog/bindings/os.lm2#L1700)

  **Call shape:**

  ```lm2
  os\gb\exit(code := input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2148](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2148)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_67bdb86ff98eddd6).

<a id="purpose-libraries"></a>
## Dynamic modules

Load a module, locate a named symbol and keep the module loaded while using the returned address.

| Arguments | Purpose and use |
| --- | --- |
| `handle`, `name`, `sofile`, `path`, `ctx`, `pool` | Load opens a dynamic module by path; symbol lookup takes a handle and export name. Pool/ctx owns an APR module. |
| `dso`, `res_handle`, `ressym`, `symname`, `aprdso`, `thedso` | Outputs receive a module/symbol; get/put converts between APR DSO and native handles. |
| `buf`, `bufsize` | Dso_error writes error text into a buffer of the specified byte capacity. |

- [`os\LoadFunction`](../../docs/core_catalog/bindings/os.lm2#L6041)

  Look up the address of the named function in a shared object.

  **Result:** a pointer to the function or NULL on failure; call SDL_GetError()
  for more information.

  **Call shape:**

  ```lm2
  os\sdl\LoadFunction(handle := input_handle; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_loadso.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L95) · [SDL_loadso.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aee954a28fa03a60).

- [`os\LoadObject`](../../docs/core_catalog/bindings/os.lm2#L5612)

  Dynamically load a shared object.

  **Result:** an opaque pointer to the object handle or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape:**

  ```lm2
  os\sdl\LoadObject(sofile := input_sofile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_sysloadso.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/loadso/dlopen/SDL_sysloadso.c#L26) · [SDL_loadso.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab0e88c4c9760931).

- [`os\UnloadObject`](../../docs/core_catalog/bindings/os.lm2#L6487)

  Unload a shared object from memory.

  **Call shape:**

  ```lm2
  os\sdl\UnloadObject(handle := input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_loadso.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L123) · [SDL_loadso.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_loadso.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb453615a28982ad).

- [`os\dso_error`](../../docs/core_catalog/bindings/os.lm2#L222)

  Report more information when a DSO function fails.

  **Call shape:**

  ```lm2
  os\apr\dso_error(dso := input_dso; buf := input_buf; bufsize := input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_dso.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L78) · [apr_dso.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_67188f2b45dcc57e).

- [`os\dso_load`](../../docs/core_catalog/bindings/os.lm2#L778)

  Load a DSO library. We aught to provide an alternative to RTLD_GLOBAL, which is the only supported method of loading DSOs today.

  **Call shape:**

  ```lm2
  os\apr\dso_load(res_handle := input_res_handle; path := input_path; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_dso.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L51) · [apr_dso.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ff55f1bc0152a70c).

- [`os\dso_sym`](../../docs/core_catalog/bindings/os.lm2#L207)

  Load a symbol from a DSO handle.

  **Call shape:**

  ```lm2
  os\apr\dso_sym(ressym := input_ressym; handle := input_handle; symname := input_symname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_dso.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L68) · [apr_dso.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_536eed7b2f3a1871).

- [`os\dso_unload`](../../docs/core_catalog/bindings/os.lm2#L1134)

  Close a DSO library.

  **Call shape:**

  ```lm2
  os\apr\dso_unload(handle := input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_dso.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L62) · [apr_dso.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6bb665cf0f04d669).

- [`os\os_dso_handle_get`](../../docs/core_catalog/bindings/os.lm2#L250)

  convert the apr dso handle into an os specific one

  **Call shape:**

  ```lm2
  os\apr\os_dso_handle_get(dso := input_dso; aprdso := input_aprdso)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L508) · [apr_portable.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a73adf254f0a530a).

- [`os\os_dso_handle_put`](../../docs/core_catalog/bindings/os.lm2#L762)

  convert the dso handle from os specific to apr

  **Call shape:**

  ```lm2
  os\apr\os_dso_handle_put(dso := input_dso; thedso := input_thedso; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L498) · [apr_portable.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e5f269d6ae4657e4).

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

- [`os\GetAndroidActivity`](../../docs/core_catalog/bindings/os.lm2#L6339)

  Retrieve the Java instance of the Android activity class.

  **Result:** the jobject representing the instance of the Activity class of the
  Android application, or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape:**

  ```lm2
  os\sdl\GetAndroidActivity()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L328) · [SDL_system.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61c08d1b0022821a).

- [`os\GetAndroidCachePath`](../../docs/core_catalog/bindings/os.lm2#L6252)

  Get the path used for caching data for this Android application.

  **Result:** the path used for caches for this application on success or NULL
  on failure; call SDL_GetError() for more information.

  **Call shape:**

  ```lm2
  os\sdl\GetAndroidCachePath()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L502) · [SDL_system.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16df6890f201f682).

- [`os\GetAndroidExternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L6260)

  Get the path used for external storage for this Android application.

  **Result:** the path used for external storage for this application on success
  or NULL on failure; call SDL_GetError() for more information.

  **Call shape:**

  ```lm2
  os\sdl\GetAndroidExternalStoragePath()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L478) · [SDL_system.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56a1ce6be78b67ac).

- [`os\GetAndroidExternalStorageState`](../../docs/core_catalog/bindings/os.lm2#L6091)

  Get the current state of external storage for this Android application.

  **Result:** the current state of external storage, or 0 if external storage is
  currently unavailable.

  **Call shape:**

  ```lm2
  os\sdl\GetAndroidExternalStorageState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L461) · [SDL_system.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f94d0851df334f41).

- [`os\GetAndroidInternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L6267)

  Get the path used for internal storage for this Android application.

  **Result:** the path used for internal storage or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape:**

  ```lm2
  os\sdl\GetAndroidInternalStoragePath()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L438) · [SDL_system.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d605b5595ddb91a5).

- [`os\GetAndroidSDKVersion`](../../docs/core_catalog/bindings/os.lm2#L6292)

  Query Android API level of the current device.

  **Result:** the Android API level.

  **Call shape:**

  ```lm2
  os\sdl\GetAndroidSDKVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L353) · [SDL_system.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e21c7bd64425c08b).

- [`os\GetCPUCacheLineSize`](../../docs/core_catalog/bindings/os.lm2#L6299)

  Determine the L1 cache line size of the CPU.

  **Result:** the L1 cache line size of the CPU, in bytes.

  **Call shape:**

  ```lm2
  os\sdl\GetCPUCacheLineSize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L75) · [SDL_cpuinfo.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13df3323a48f3c3b).

- [`os\GetDXGIOutputInfo`](../../docs/core_catalog/bindings/os.lm2#L5640)

  Get the DXGI Adapter and Output indices for the specified display.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\GetDXGIOutputInfo(displayID := input_displayID; adapterIndex := input_adapterIndex; outputIndex := input_outputIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_system.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L116) · [SDL_system.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_766ba448b566e769).

- [`os\GetDirect3D9AdapterIndex`](../../docs/core_catalog/bindings/os.lm2#L5438)

  Get the D3D9 adapter index that matches the specified display.

  **Result:** the D3D9 adapter index on success or -1 on failure; call
  SDL_GetError() for more information.

  **Call shape:**

  ```lm2
  os\sdl\GetDirect3D9AdapterIndex(displayID := input_displayID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_system.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L102) · [SDL_system.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7fee4d8f55ef52d7).

- [`os\GetGDKDefaultUser`](../../docs/core_catalog/bindings/os.lm2#L6511)

  Gets a reference to the default user handle for GDK.

  **Result:** true if success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\GetGDKDefaultUser(outUserHandle := input_outUserHandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_system.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L817) · [SDL_system.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L830)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b3390127801f7d6).

- [`os\GetGDKTaskQueue`](../../docs/core_catalog/bindings/os.lm2#L6499)

  Gets a reference to the global async task queue handle for GDK, initializing if needed.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\GetGDKTaskQueue(outTaskQueue := input_outTaskQueue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_system.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L801) · [SDL_system.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L815)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_872e7e2f3583dcaf).

- [`os\GetPowerInfo`](../../docs/core_catalog/bindings/os.lm2#L6528)

  Get the current power supply details.

  **Result:** the current battery state or `SDL_POWERSTATE_ERROR` on failure;
  call SDL_GetError() for more information.

  **Call shape:**

  ```lm2
  os\sdl\GetPowerInfo(seconds := input_seconds; percent := input_percent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_power.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_power.h#L66) · [SDL_power.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_power.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4664260aa60f8771).

- [`os\GetRevision`](../../docs/core_catalog/bindings/os.lm2#L6282)

  Get the code revision of the SDL library that is linked against your program.

  **Result:** an arbitrary string, uniquely identifying the exact revision of
  the SDL library in use.

  **Call shape:**

  ```lm2
  os\sdl\GetRevision()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL.c:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL.c#L754) · [SDL_version.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_version.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6a0b123543054c1).

- [`os\GetSIMDAlignment`](../../docs/core_catalog/bindings/os.lm2#L6368)

  Report the alignment this system needs for SIMD allocations.

  **Result:** the alignment in bytes needed for available, known SIMD
  instructions.

  **Call shape:**

  ```lm2
  os\sdl\GetSIMDAlignment()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L323) · [SDL_cpuinfo.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_748e7ae9415dcbdb).

- [`os\GetSystemPageSize`](../../docs/core_catalog/bindings/os.lm2#L6314)

  Report the size of a page of memory.

  **Result:** the size of a single page of memory, in bytes, or 0 if SDL can't
  determine this information.

  **Call shape:**

  ```lm2
  os\sdl\GetSystemPageSize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L347) · [SDL_cpuinfo.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da41d10165d3f622).

- [`os\GetSystemRAM`](../../docs/core_catalog/bindings/os.lm2#L6321)

  Get the amount of RAM configured in the system.

  **Result:** the amount of RAM configured in the system in MiB.

  **Call shape:**

  ```lm2
  os\sdl\GetSystemRAM()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L312) · [SDL_cpuinfo.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_622efd5d67b10966).

- [`os\GetVersion`](../../docs/core_catalog/bindings/os.lm2#L6328)

  Get the version of SDL that is linked against your program.

  **Result:** the version of the linked library.

  **Call shape:**

  ```lm2
  os\sdl\GetVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL.c:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL.c#L748) · [SDL_version.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_version.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a394e04aaf5c17f8).

- [`os\HasARMSIMD`](../../docs/core_catalog/bindings/os.lm2#L6108)

  Determine whether the CPU has ARM SIMD (ARMv6) features.

  **Result:** true if the CPU has ARM SIMD features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasARMSIMD()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L254) · [SDL_cpuinfo.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8288bd332e40020).

- [`os\HasAVX`](../../docs/core_catalog/bindings/os.lm2#L6115)

  Determine whether the CPU has AVX features.

  **Result:** true if the CPU has AVX features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasAVX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L206) · [SDL_cpuinfo.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ce97b6961d18ee4).

- [`os\HasAVX2`](../../docs/core_catalog/bindings/os.lm2#L6122)

  Determine whether the CPU has AVX2 features.

  **Result:** true if the CPU has AVX2 features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasAVX2()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L222) · [SDL_cpuinfo.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4cd3c9c99491684).

- [`os\HasAVX512F`](../../docs/core_catalog/bindings/os.lm2#L6129)

  Determine whether the CPU has AVX-512F (foundation) features.

  **Result:** true if the CPU has AVX-512F features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasAVX512F()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L238) · [SDL_cpuinfo.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f31c629140eaff62).

- [`os\HasAltiVec`](../../docs/core_catalog/bindings/os.lm2#L6136)

  Determine whether the CPU has AltiVec features.

  **Result:** true if the CPU has AltiVec features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasAltiVec()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L89) · [SDL_cpuinfo.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06308db5aacdc075).

- [`os\HasLASX`](../../docs/core_catalog/bindings/os.lm2#L6143)

  Determine whether the CPU has LASX (LOONGARCH SIMD) features.

  **Result:** true if the CPU has LOONGARCH LASX features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasLASX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L298) · [SDL_cpuinfo.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81b9c5c9f3911665).

- [`os\HasLSX`](../../docs/core_catalog/bindings/os.lm2#L6150)

  Determine whether the CPU has LSX (LOONGARCH SIMD) features.

  **Result:** true if the CPU has LOONGARCH LSX features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasLSX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L284) · [SDL_cpuinfo.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f52d67ce6ce55f2).

- [`os\HasMMX`](../../docs/core_catalog/bindings/os.lm2#L6157)

  Determine whether the CPU has MMX features.

  **Result:** true if the CPU has MMX features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasMMX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L103) · [SDL_cpuinfo.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af61232b51f75aec).

- [`os\HasNEON`](../../docs/core_catalog/bindings/os.lm2#L6164)

  Determine whether the CPU has NEON (ARM SIMD) features.

  **Result:** true if the CPU has ARM NEON features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasNEON()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L271) · [SDL_cpuinfo.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7a434ef3ee9b3a7).

- [`os\HasSSE`](../../docs/core_catalog/bindings/os.lm2#L6171)

  Determine whether the CPU has SSE features.

  **Result:** true if the CPU has SSE features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasSSE()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L116) · [SDL_cpuinfo.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_849460993c8712d6).

- [`os\HasSSE2`](../../docs/core_catalog/bindings/os.lm2#L6178)

  Determine whether the CPU has SSE2 features.

  **Result:** true if the CPU has SSE2 features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasSSE2()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L134) · [SDL_cpuinfo.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8dd9654c9a5ba5c0).

- [`os\HasSSE3`](../../docs/core_catalog/bindings/os.lm2#L6185)

  Determine whether the CPU has SSE3 features.

  **Result:** true if the CPU has SSE3 features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasSSE3()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L152) · [SDL_cpuinfo.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e210b56211613350).

- [`os\HasSSE41`](../../docs/core_catalog/bindings/os.lm2#L6192)

  Determine whether the CPU has SSE4.1 features.

  **Result:** true if the CPU has SSE4.1 features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasSSE41()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L170) · [SDL_cpuinfo.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b36cb2a1ebb24604).

- [`os\HasSSE42`](../../docs/core_catalog/bindings/os.lm2#L6199)

  Determine whether the CPU has SSE4.2 features.

  **Result:** true if the CPU has SSE4.2 features or false if not.

  **Call shape:**

  ```lm2
  os\sdl\HasSSE42()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L188) · [SDL_cpuinfo.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1c9112d034f75dc).

- [`os\RequestAndroidPermission`](../../docs/core_catalog/bindings/os.lm2#L5810)

  Request permissions at runtime, asynchronously.

  **Result:** true if the request was submitted, false if there was an error
  submitting. The result of the request is only ever reported
  through the callback, not this return value.

  **Call shape:**

  ```lm2
  os\sdl\RequestAndroidPermission(permission := input_permission; cb := input_cb; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_system.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L537) · [SDL_system.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L571)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1f257b8e07dad10).

- [`os\SendAndroidBackButton`](../../docs/core_catalog/bindings/os.lm2#L6442)

  Trigger the Android system back button behavior.

  **Call shape:**

  ```lm2
  os\sdl\SendAndroidBackButton()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L413) · [SDL_system.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3cf603e2f92d3ea1).

- [`os\SendAndroidMessage`](../../docs/core_catalog/bindings/os.lm2#L5750)

  Send a user command to SDLActivity.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\SendAndroidMessage(command := input_command; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_android.c:2681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/core/android/SDL_android.c#L2681) · [SDL_system.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_415bdc74e890f9a8).

- [`os\ShowAndroidToast`](../../docs/core_catalog/bindings/os.lm2#L5895)

  Shows an Android toast notification.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\ShowAndroidToast(message := input_message; duration := input_duration; gravity := input_gravity; xoffset := input_xoffset; yoffset := input_yoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_system.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L573) · [SDL_system.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7fa76b7e944582bf).

- [`os\platform_destroy`](../../docs/core_catalog/bindings/os.lm2#L2323)

  **Call shape:**

  ```lm2
  os\gb\platform_destroy(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2509](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2509)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0d4a2f4786c8cdf0).

- [`os\platform_display`](../../docs/core_catalog/bindings/os.lm2#L2328)

  **Call shape:**

  ```lm2
  os\gb\platform_display(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2508](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2508)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_5adbdc155d45539d).

- [`os\platform_get_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2084)

  Handle UTF-8

  **Call shape:**

  ```lm2
  os\gb\platform_get_clipboard_text(p := input_p; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:10014](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L10014) · [gb.h:2515](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2515)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0dcd4905f95fa95e).

- [`os\platform_has_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2315)

  **Call shape:**

  ```lm2
  os\gb\platform_has_clipboard_text(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2513](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2513)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ecee9bcf31fe155c).

- [`os\platform_hide_window`](../../docs/core_catalog/bindings/os.lm2#L2333)

  **Call shape:**

  ```lm2
  os\gb\platform_hide_window(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2522](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2522)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_05c319c8dcc5b1b0).

- [`os\platform_init_with_opengl`](../../docs/core_catalog/bindings/os.lm2#L2158)

  OpenGL Rendering

  **Call shape:**

  ```lm2
  os\gb\platform_init_with_opengl(p := input_p; window_title := input_window_title; width := input_width; height := input_height; window_flags := input_window_flags; major := input_major; minor := input_minor; core := input_core; compatible := input_compatible)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2505](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2505) · [gb.h:2506](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2506)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e1e5e145624e3aff).

- [`os\platform_init_with_software`](../../docs/core_catalog/bindings/os.lm2#L2177)

  Software rendering

  **Call shape:**

  ```lm2
  os\gb\platform_init_with_software(p := input_p; window_title := input_window_title; width := input_width; height := input_height; window_flags := input_window_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:10277](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L10277) · [gb.h:2504](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2504)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_299576d7081d5a85).

- [`os\platform_make_opengl_context_current`](../../docs/core_catalog/bindings/os.lm2#L2338)

  **Call shape:**

  ```lm2
  os\gb\platform_make_opengl_context_current(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2520](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2520)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3b97dd718d6d266b).

- [`os\platform_set_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2131)

  Handle UTF-8

  **Call shape:**

  ```lm2
  os\gb\platform_set_clipboard_text(p := input_p; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:9984](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L9984) · [gb.h:2514](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2514)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7b3588b522889912).

- [`os\platform_set_controller_vibration`](../../docs/core_catalog/bindings/os.lm2#L2119)

  **Call shape:**

  ```lm2
  os\gb\platform_set_controller_vibration(p := input_p; index := input_index; left_motor := input_left_motor; right_motor := input_right_motor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2512](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2512)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_833929bf47192154).

- [`os\platform_set_mouse_position`](../../docs/core_catalog/bindings/os.lm2#L2097)

  **Call shape:**

  ```lm2
  os\gb\platform_set_mouse_position(p := input_p; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2511](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2511)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_13336cf50bb88b40).

- [`os\platform_set_window_position`](../../docs/core_catalog/bindings/os.lm2#L2104)

  **Call shape:**

  ```lm2
  os\gb\platform_set_window_position(p := input_p; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2516](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2516)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_007076a433fbd023).

- [`os\platform_set_window_title`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_29a693d83677efb4)

  **Call form:** variadic arguments require a finite typed specialization

  Source: [gb.h:2517](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2517)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_29a693d83677efb4).

- [`os\platform_show_cursor`](../../docs/core_catalog/bindings/os.lm2#L2071)

  **Call shape:**

  ```lm2
  os\gb\platform_show_cursor(p := input_p; show := input_show)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2510](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2510)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b67185914bb0e4df).

- [`os\platform_show_window`](../../docs/core_catalog/bindings/os.lm2#L2343)

  **Call shape:**

  ```lm2
  os\gb\platform_show_window(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2521](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2521)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fc741f192c32e0be).

- [`os\platform_toggle_borderless`](../../docs/core_catalog/bindings/os.lm2#L2348)

  **Call shape:**

  ```lm2
  os\gb\platform_toggle_borderless(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2519](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2519)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_bfb2f70c631f4e8f).

- [`os\platform_toggle_fullscreen`](../../docs/core_catalog/bindings/os.lm2#L2061)

  **Call shape:**

  ```lm2
  os\gb\platform_toggle_fullscreen(p := input_p; fullscreen_desktop := input_fullscreen_desktop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2518](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2518)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_de498578b9c924c3).

- [`os\platform_update`](../../docs/core_catalog/bindings/os.lm2#L2353)

  **Call shape:**

  ```lm2
  os\gb\platform_update(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2507](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2507)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9c77a3832a86e40d).

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

| Arguments | Purpose and use |
| --- | --- |
| `threadID`, `priority`, `sdlPriority`, `schedPolicy` | A Linux thread ID selects a thread; priority/policy configures the native scheduler, while sdlPriority supplies the SDL priority for the corresponding function. |
| `callback`, `userdata`, `window`, `interval`, `callbackParam`, `enabled` | Platform hooks take a callback and user data; an iOS animation callback is associated with a window and frame interval. Enabled controls the iOS event pump. |
| `pvsn`, `x` | APR version writes its version into pvsn; gb_is_power_of_two tests integer x. |

- [`os\GetSandbox`](../../docs/core_catalog/bindings/os.lm2#L6081)

  Get the application sandbox environment, if any.

  **Result:** the application sandbox environment or SDL_SANDBOX_NONE if the
  application is not running in a sandbox environment.

  **Call shape:**

  ```lm2
  os\sdl\GetSandbox()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L659) · [SDL_system.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L667)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9bbc068ab7ab25c).

- [`os\IsChromebook`](../../docs/core_catalog/bindings/os.lm2#L6206)

  Query if the application is running on a Chromebook.

  **Result:** true if this is a Chromebook, false otherwise.

  **Call shape:**

  ```lm2
  os\sdl\IsChromebook()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L391) · [SDL_system.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f058ab29f4766e2).

- [`os\IsDeXMode`](../../docs/core_catalog/bindings/os.lm2#L6213)

  Query if the application is running on a Samsung DeX docking station.

  **Result:** true if this is a DeX docking station, false otherwise.

  **Call shape:**

  ```lm2
  os\sdl\IsDeXMode()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L402) · [SDL_system.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76784b9def00f934).

- [`os\IsTV`](../../docs/core_catalog/bindings/os.lm2#L6227)

  Query if the current device is a TV.

  **Result:** true if the device is a TV, false otherwise.

  **Call shape:**

  ```lm2
  os\sdl\IsTV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L632) · [SDL_system.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L643)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c68521cf3f51f5a1).

- [`os\IsTablet`](../../docs/core_catalog/bindings/os.lm2#L6234)

  Query if the current device is a tablet.

  **Result:** true if the device is a tablet, false otherwise.

  **Call shape:**

  ```lm2
  os\sdl\IsTablet()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L619) · [SDL_system.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcee8ef3fee32b93).

- [`os\SetLinuxThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L5720)

  Sets the UNIX nice value for a thread.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\SetLinuxThreadPriority(threadID := input_threadID; priority := input_priority)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_system.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L183) · [SDL_system.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9938693bf1dfef49).

- [`os\SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/bindings/os.lm2#L5736)

  Sets the priority (not nice level) and scheduling policy for a thread.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\SetLinuxThreadPriorityAndPolicy(threadID := input_threadID; sdlPriority := input_sdlPriority; schedPolicy := input_schedPolicy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_threadprio.c:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/core/linux/SDL_threadprio.c#L283) · [SDL_system.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1cbfd36e1d121c19).

- [`os\SetWindowsMessageHook`](../../docs/core_catalog/bindings/os.lm2#L5694)

  Set a callback for every Windows message, run before TranslateMessage().

  **Call shape:**

  ```lm2
  os\sdl\SetWindowsMessageHook(callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_system.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L80) · [SDL_system.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83f66e1603a9542d).

- [`os\SetX11EventHook`](../../docs/core_catalog/bindings/os.lm2#L5706)

  Set a callback for every X11 event.

  **Call shape:**

  ```lm2
  os\sdl\SetX11EventHook(callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_system.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L165) · [SDL_system.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65fc7bb5ef3d0535).

- [`os\SetiOSAnimationCallback`](../../docs/core_catalog/bindings/os.lm2#L6059)

  Use this function to set the animation callback on Apple iOS.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\SetiOSAnimationCallback(window := input_window; interval := input_interval; callback := input_callback; callbackParam := input_callbackParam)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_system.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L242) · [SDL_system.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1cc519a8f1a1150).

- [`os\SetiOSEventPump`](../../docs/core_catalog/bindings/os.lm2#L5498)

  Use this function to enable or disable the SDL event pump on Apple iOS.

  **Call shape:**

  ```lm2
  os\sdl\SetiOSEventPump(enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_system.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L283) · [SDL_system.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3fc968127ce5882a).

- [`os\version`](../../docs/core_catalog/bindings/os.lm2#L1207)

  Return APR's version information information in a numeric form.

  **Call shape:**

  ```lm2
  os\apr\version(pvsn := input_pvsn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_version.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L146) · [apr_version.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4bfc5ebc665dab20).

- [`os\apu_version`](../../docs/core_catalog/bindings/os.lm2#L1535)

  Return APR-util's version information information in a numeric form.

  **Call shape:**

  ```lm2
  os\apr_util\apu_version(pvsn := input_pvsn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apu_version.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L121) · [apu_version.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e32c57226c3109ba).

- [`os\is_power_of_two`](../../docs/core_catalog/bindings/os.lm2#L1630)

  /////////////////////////////////////////////////////////////

  **Call shape:**

  ```lm2
  os\gb\is_power_of_two(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:792](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L792) · [gb.h:799](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L799)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9969bf89bc7a0aef).

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`flags` is an SDL_INIT_* bitmask; the selected subsystems are initialized or shut down.

- [`os\InitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L5469)

  Compatibility function to initialize the SDL library.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\InitSubSystem(flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_init.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L240) · [SDL_init.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_409294002a7c55de).

- [`os\QuitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L5478)

  Shut down specific SDL subsystems.

  **Call shape:**

  ```lm2
  os\sdl\QuitSubSystem(flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_init.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L259) · [SDL_init.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6031578eaa41546).

### Application lifecycle

Entry points and notifications connect application startup, event handling and shutdown.

There are no arguments; each function notifies SDL of the application-lifecycle event named by that function.

- [`os\OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/bindings/os.lm2#L6382)

  Let iOS apps with external event handling report onApplicationDidChangeStatusBarOrientation.

  **Call shape:**

  ```lm2
  os\sdl\OnApplicationDidChangeStatusBarOrientation()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L776) · [SDL_system.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L791)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_487aa4fa878cacea).

- [`os\OnApplicationDidEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L6388)

  Let iOS apps with external event handling report onApplicationDidEnterBackground.

  **Call shape:**

  ```lm2
  os\sdl\OnApplicationDidEnterBackground()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L723) · [SDL_system.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b05faf77ff165a92).

- [`os\OnApplicationDidEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L6394)

  Let iOS apps with external event handling report onApplicationDidBecomeActive.

  **Call shape:**

  ```lm2
  os\sdl\OnApplicationDidEnterForeground()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L757) · [SDL_system.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L772)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57ce2af1b08dd481).

- [`os\OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/bindings/os.lm2#L6400)

  Let iOS apps with external event handling report onApplicationDidReceiveMemoryWarning.

  **Call shape:**

  ```lm2
  os\sdl\OnApplicationDidReceiveMemoryWarning()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L689) · [SDL_system.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L704)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d4df74aee44a6ae).

- [`os\OnApplicationWillEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L6406)

  Let iOS apps with external event handling report onApplicationWillResignActive.

  **Call shape:**

  ```lm2
  os\sdl\OnApplicationWillEnterBackground()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L706) · [SDL_system.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L721)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff0e31513d1acad6).

- [`os\OnApplicationWillEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L6412)

  Let iOS apps with external event handling report onApplicationWillEnterForeground.

  **Call shape:**

  ```lm2
  os\sdl\OnApplicationWillEnterForeground()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_system.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L740) · [SDL_system.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L755)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c2415525a8f0f03).

- [`os\OnApplicationWillTerminate`](../../docs/core_catalog/bindings/os.lm2#L6418)

  Let iOS apps with external event handling report onApplicationWillTerminate.

  **Call shape:**

  ```lm2
  os\sdl\OnApplicationWillTerminate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_video.c:6210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_video.c#L6210) · [SDL_system.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_system.h#L672)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a167feae4a3dd4e2).

### Characters, strings and conversions

Supporting functions compare and convert textual values.

There are no arguments; the result is the APR or APR-util version string.

- [`os\version_string`](../../docs/core_catalog/bindings/os.lm2#L1103)

  Return APR's version information as a string.

  **Call shape:**

  ```lm2
  os\apr\version_string()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [apr_version.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L154) · [apr_version.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_593dc0c95709b738).

- [`os\apu_version_string`](../../docs/core_catalog/bindings/os.lm2#L1511)

  Return APU's version information as a string.

  **Call shape:**

  ```lm2
  os\apr_util\apu_version_string()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [apu_version.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L129) · [apu_version.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ba740464e3b6fd1d).

<a id="purpose-timing"></a>
## Time, delays and scheduling

These functions handle time and waiting; units and clock kinds are defined by each method contract.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `value`, `priority` | An SDL hint takes a name, value and replacement priority. |
| `ostime`, `aprtime`, `cont` | APR native-time get/put converts between native and APR time; cont owns a created representation. |
| `ms` | Gb_sleep_ms takes a delay in milliseconds; yield and utc_time_now take no arguments. |

- [`os\SetHintWithPriority`](../../docs/core_catalog/bindings/os.lm2#L5875)

  Set a hint with a specific priority.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\SetHintWithPriority(name := input_name; value := input_value; priority := input_priority)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_hints.h:4862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4862) · [SDL_hints.h:4883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4883)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c56436fd822f9f31).

- [`os\os_exp_time_get`](../../docs/core_catalog/bindings/os.lm2#L856)

  Get the exploded time in the platforms native format.

  **Call shape:**

  ```lm2
  os\apr\os_exp_time_get(ostime := input_ostime; aprtime := input_aprtime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L271) · [apr_portable.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2e1c40dc84105770).

- [`os\os_exp_time_put`](../../docs/core_catalog/bindings/os.lm2#L667)

  Put the exploded time in the APR format.

  **Call shape:**

  ```lm2
  os\apr\os_exp_time_put(aprtime := input_aprtime; ostime := input_ostime; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L469) · [apr_portable.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2646947f72102820).

- [`os\os_imp_time_get`](../../docs/core_catalog/bindings/os.lm2#L869)

  Get the imploded time in the platforms native format.

  **Call shape:**

  ```lm2
  os\apr\os_imp_time_get(ostime := input_ostime; aprtime := input_aprtime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L279) · [apr_portable.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a016da5902164ea8).

- [`os\os_imp_time_put`](../../docs/core_catalog/bindings/os.lm2#L682)

  Put the imploded time in the APR format.

  **Call shape:**

  ```lm2
  os\apr\os_imp_time_put(aprtime := input_aprtime; ostime := input_ostime; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L459) · [apr_portable.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1069d2a0e99e7c16).

- [`os\sleep_ms`](../../docs/core_catalog/bindings/os.lm2#L1717)

  **Call shape:**

  ```lm2
  os\gb\sleep_ms(ms := input_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2121](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2121)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8e3e40488a5ab0b2).

- [`os\utc_time_now`](../../docs/core_catalog/bindings/os.lm2#L2251)

  **Call shape:**

  ```lm2
  os\gb\utc_time_now()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [gb.h:2120](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2120)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_21eb697661654123).

- [`os\yield`](../../docs/core_catalog/bindings/os.lm2#L2273)

  **Call shape:**

  ```lm2
  os\gb\yield()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [gb.h:2149](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2149)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_477df23ada38cdb7).

- [`os\yield_thread`](../../docs/core_catalog/bindings/os.lm2#L2279)

  Fences

  **Call shape:**

  ```lm2
  os\gb\yield_thread()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [gb.h:913](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L913) · [gb.h:914](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L914)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b8d5d5bcb3d52dc2).

<a id="purpose-hooks"></a>
## Signals, events and callbacks

Register a handler for an event or parameter change and remove the registration before its data becomes unavailable.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `value`, `default_value`, `callback`, `userdata` | An SDL hint is selected by name; a callback receives changes with user data, and default_value is used for boolean lookup. |
| `fmt`, `varargs`, `ap`, `statcode`, `buf`, `bufsize` | SetError formats error text; apr_strerror converts statcode to a string with explicit byte capacity. |
| `szName`, `szHookName`, `pfn`, `nOrder`, `aszPre`, `aszSucc`, `aHooks` | APR hooks are registered by name with a function, order and before/after dependencies; aHooks selects the collection to sort. |

- [`os\AddHintCallback`](../../docs/core_catalog/bindings/os.lm2#L5780)

  Add a function to watch a particular hint.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\AddHintCallback(name := input_name; callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_hints.h:4996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4996) · [SDL_hints.h:5015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L5015)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22cae20e06e2905e).

- [`os\GetHint`](../../docs/core_catalog/bindings/os.lm2#L5557)

  Get the value of a hint.

  **Result:** the string value of a hint or NULL if the hint isn't set.

  **Call shape:**

  ```lm2
  os\sdl\GetHint(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_hints.h:4942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4942) · [SDL_hints.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4955)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94be8a349b936058).

- [`os\GetHintBoolean`](../../docs/core_catalog/bindings/os.lm2#L5842)

  Get the boolean value of a hint variable.

  **Result:** the boolean value of a hint or the provided default value if the
  hint does not exist.

  **Call shape:**

  ```lm2
  os\sdl\GetHintBoolean(name := input_name; default_value := input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_hints.h:4957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4957) · [SDL_hints.h:4972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4972)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a023738841552e12).

- [`os\RemoveHintCallback`](../../docs/core_catalog/bindings/os.lm2#L5793)

  Remove a function watching a particular hint.

  **Call shape:**

  ```lm2
  os\sdl\RemoveHintCallback(name := input_name; callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_hints.h:5017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L5017) · [SDL_hints.h:5031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L5031)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10db4ea264fc1277).

- [`os\ResetHint`](../../docs/core_catalog/bindings/os.lm2#L5538)

  Reset a hint to the default value.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\ResetHint(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_hints.h:4907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4907) · [SDL_hints.h:4925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4925)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32657fa205e68ea7).

- [`os\ResetHints`](../../docs/core_catalog/bindings/os.lm2#L6430)

  Reset all hints to the default values.

  **Call shape:**

  ```lm2
  os\sdl\ResetHints()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_hints.h:4927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4927) · [SDL_hints.h:4940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4940)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d02cc445f8f2bc4).

- [`os\SetError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4eb1dada236a9155)

  Set the SDL error message for the current thread.

  **Result:** false.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [SDL_error.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L62) · [SDL_error.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4eb1dada236a9155).

- [`os\SetErrorV`](../../docs/core_catalog/bindings/os.lm2#L5764)

  Set the SDL error message for the current thread.

  **Result:** false.

  **Call shape:**

  ```lm2
  os\sdl\SetErrorV(fmt := input_fmt; ap := input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_error.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L91) · [SDL_error.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b7b6140197a0c24).

- [`os\SetHint`](../../docs/core_catalog/bindings/os.lm2#L5601)

  Set a hint with normal priority.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\SetHint(name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_hints.h:4885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4885) · [SDL_hints.h:4905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hints.h#L4905)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61d44efcce78c66a).

- [`os\hook_debug_show`](../../docs/core_catalog/bindings/os.lm2#L1452)

  Print all of the information about the current hook. This is used for debugging purposes.

  **Call shape:**

  ```lm2
  os\apr_util\hook_debug_show(szName := input_szName; aszPre := input_aszPre; aszSucc := input_aszSucc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_hooks.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L337) · [apr_hooks.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f2798b17fcef3bf4).

- [`os\hook_deregister_all`](../../docs/core_catalog/bindings/os.lm2#L1519)

  Remove all currently registered functions.

  **Call shape:**

  ```lm2
  os\apr_util\hook_deregister_all()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [apr_hooks.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L348) · [apr_hooks.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bad3f18a02484903).

- [`os\hook_sort_all`](../../docs/core_catalog/bindings/os.lm2#L1525)

  Sort all of the registered functions for a given hook.

  **Call shape:**

  ```lm2
  os\apr_util\hook_sort_all()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [apr_hooks.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L332) · [apr_hooks.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3f57e94f41348b69).

- [`os\hook_sort_register`](../../docs/core_catalog/bindings/os.lm2#L1475)

  Register a hook function to be sorted.

  **Call shape:**

  ```lm2
  os\apr_util\hook_sort_register(szHookName := input_szHookName; aHooks := input_aHooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_hooks.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L325) · [apr_hooks.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_140d5b89a8157590).

- [`os\optional_hook_add`](../../docs/core_catalog/bindings/os.lm2#L1438)

  Function to implement the APR_OPTIONAL_HOOK Macro

  **Call shape:**

  ```lm2
  os\apr_util\optional_hook_add(szName := input_szName; pfn := input_pfn; aszPre := input_aszPre; aszSucc := input_aszSucc; nOrder := input_nOrder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_optional_hooks.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L35) · [apr_optional_hooks.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9e37ab8e8043b221).

- [`os\optional_hook_get`](../../docs/core_catalog/bindings/os.lm2#L1386)

  **Result:** the hook structure for a given hook

  **Call shape:**

  ```lm2
  os\apr_util\optional_hook_get(szName := input_szName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_optional_hooks.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L69) · [apr_optional_hooks.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_46f0e26ed0b5aefd).

- [`os\strerror`](../../docs/core_catalog/bindings/os.lm2#L122)

  Return a human readable string describing the specified error.

  **Call shape:**

  ```lm2
  os\apr\strerror(statcode := input_statcode; buf := input_buf; bufsize := input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_errno.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_errno.h#L46) · [apr_errno.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_errno.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fcd46e3fceb303d0).

<a id="purpose-initialization"></a>
## Initialization and shutdown

Initialization creates shared application resources; shutdown releases them after dependent operations stop.

### Environment and application properties

Named parameters store environment values, settings and application properties.

`appname`, `appversion`, `appidentifier` supply basic application metadata. For an individual property, `name` selects the key and `value` supplies its value; the getter returns the stored string.

- [`os\GetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L5550)

  Get metadata about your app.

  **Result:** the current value of the metadata property, or the default if it
  is not set, NULL for properties with no default.

  **Call shape:**

  ```lm2
  os\sdl\GetAppMetadataProperty(name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_init.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L479) · [SDL_init.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7dd0ba0b89583c9f).

- [`os\SetAppMetadata`](../../docs/core_catalog/bindings/os.lm2#L5527)

  Specify basic metadata about your app.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\SetAppMetadata(appname := input_appname; appversion := input_appversion; appidentifier := input_appidentifier)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL.c#L121) · [SDL_init.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00cb291fde5be83f).

- [`os\SetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L5593)

  **Call shape:**

  ```lm2
  os\sdl\SetAppMetadataProperty(name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_init.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_186b0da8a461c7ac).

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `flags`, `argc`, `argv`, `env` | SDL flags selects subsystems; APR app init takes argv/environment and updates parameters for platform startup. |
| `a`, `core`, `thread` | GB affinity a holds CPU topology; core/thread selects an available hardware thread for affinity. |

- [`os\Init`](../../docs/core_catalog/bindings/os.lm2#L5462)

  Initialize the SDL library.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\Init(flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_init.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L181) · [SDL_init.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2aa61475695e0c60).

- [`os\Quit`](../../docs/core_catalog/bindings/os.lm2#L6424)

  Clean up all initialized subsystems.

  **Call shape:**

  ```lm2
  os\sdl\Quit()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_init.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L292) · [SDL_init.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67dc2ab451e17925).

- [`os\WasInit`](../../docs/core_catalog/bindings/os.lm2#L5451)

  Get a mask of the specified subsystems which are currently initialized.

  **Result:** a mask of all initialized subsystems if `flags` is 0, otherwise it
  returns the initialization status of the specified subsystems.

  **Call shape:**

  ```lm2
  os\sdl\WasInit(flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_init.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L276) · [SDL_init.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_init.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2714e745a6ad9e07).

- [`os\app_initialize`](../../docs/core_catalog/bindings/os.lm2#L732)

  Set up an application with normalized argc, argv (and optionally env) in order to deal with platform-specific oddities, such as Win32 services, code pages and signals. This must be the first function called for any APR program. See apr_initialize() if this is a library consumer of apr. Otherwise, this call is identical to apr_initialize(), and must be closed with a call to apr_terminate() at the end of program execution.

  **Call shape:**

  ```lm2
  os\apr\app_initialize(argc := input_argc; argv := input_argv; env := input_env)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_general.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L186) · [apr_general.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fce9271aefbeb732).

- [`os\initialize`](../../docs/core_catalog/bindings/os.lm2#L1094)

  Setup any APR internal data structures. This MUST be the first function called for any APR library. It is safe to call apr_initialize several times as long as apr_terminate() is called the same number of times. See apr_app_initialize() if this is an application, rather than a library consumer of apr.

  **Call shape:**

  ```lm2
  os\apr\initialize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [apr_general.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L177) · [apr_general.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ec6699cedc87f849).

- [`os\terminate`](../../docs/core_catalog/bindings/os.lm2#L1114)

  Tear down any APR internal data structures which aren't torn down automatically. apr_terminate must be called once for every call to apr_initialize() or apr_app_initialize(). An APR program must call this function at termination once it has stopped using APR services. The APR developers suggest using atexit(apr_terminate) to ensure this is called. When using APR from a language other than C that has problems with the calling convention, use apr_terminate2() instead.

  **Call shape:**

  ```lm2
  os\apr\terminate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [apr_general.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L202) · [apr_general.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e088ee009e819d70).

- [`os\terminate2`](../../docs/core_catalog/bindings/os.lm2#L1123)

  Tear down any APR internal data structures which aren't torn down automatically, same as apr_terminate() An APR program must call either the apr_terminate() or apr_terminate2 function once it it has finished using APR services. The APR developers suggest using `atexit`(apr_terminate) to ensure this is done. apr_terminate2 exists to allow non-c language apps to tear down apr, while apr_terminate() is recommended from c language applications.

  **Call shape:**

  ```lm2
  os\apr\terminate2()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [apr_general.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L215) · [apr_general.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0e010497c34f7c33).

- [`os\affinity_init`](../../docs/core_catalog/bindings/os.lm2#L2295)

  IMPORTANT TODO(bill): This gbAffinity stuff for linux needs be improved a lot! NOTE(zangent): I have to read /proc/cpuinfo to get the number of threads per core.

  **Call shape:**

  ```lm2
  os\gb\affinity_init(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:5081](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L5081) · [gb.h:1049](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1049)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1322e1ba75833e44).

- [`os\affinity_set`](../../docs/core_catalog/bindings/os.lm2#L2039)

  **Call shape:**

  ```lm2
  os\gb\affinity_set(a := input_a; core := input_core; thread := input_thread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1051](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1051)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d5eef3bb6c109d34).

- [`os\affinity_thread_count_for_core`](../../docs/core_catalog/bindings/os.lm2#L2025)

  **Call shape:**

  ```lm2
  os\gb\affinity_thread_count_for_core(a := input_a; core := input_core)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1052](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1052)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3fc1e303bcbf1768).

### LDAP directories

LDAP context and options prepare a connection and parse directory-service addresses.

| Arguments | Meaning and use |
| --- | --- |
| `pool`, `ldap` | APR pool and LDAP connection. `init` writes the new connection through `ldap`; get/set-option use an existing handle. |
| `hostname`, `portno`, `secure` | Server, port number and `APR_LDAP_*` security mode. |
| `option`, `invalue`, `outvalue` | Option identifier; set reads `invalue`, while get writes `outvalue`. The option determines the value type. |
| `cert_auth_file`, `cert_file_type` | Trusted-CA file and certificate type/format for TLS setup. |
| `result_err` | Output result/error description allocated from the pool. |

- [`os\ldap_get_option`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4aaa1548f62a4f22)

  APR LDAP get option function

  **Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [apr_ldap_option.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L205) · [apr_ldap_option.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4aaa1548f62a4f22).

- [`os\ldap_info`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4b413b6d75915493)

  APR LDAP info function

  **Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [apr_ldap_init.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L146) · [apr_ldap_init.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4b413b6d75915493).

- [`os\ldap_init`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_48c47bb17372a2ab)

  APR LDAP initialise function

  **Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [apr_ldap_init.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L105) · [apr_ldap_init.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_48c47bb17372a2ab).

- [`os\ldap_rebind_init`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4d00e96a31030c5e)

  APR LDAP initialize rebind lock

  **Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [apr_ldap_rebind.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L45) · [apr_ldap_rebind.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4d00e96a31030c5e).

- [`os\ldap_set_option`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2d6016c025484b8a)

  APR LDAP set option function

  **Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [apr_ldap_option.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L223) · [apr_ldap_option.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2d6016c025484b8a).

- [`os\ldap_ssl_deinit`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_91fcfa5753909a00)

  APR LDAP SSL De-Initialise function

  **Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [apr_ldap_init.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L94) · [apr_ldap_init.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_91fcfa5753909a00).

- [`os\ldap_ssl_init`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7a3cacdf1c29c9b0)

  APR LDAP SSL Initialise function

  **Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [apr_ldap_init.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L66) · [apr_ldap_init.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7a3cacdf1c29c9b0).

### Ordered storage and lookup

A skip list retains elements under a comparison order and supports lookup, insertion and deletion.

| Arguments | Purpose and use |
| --- | --- |
| `sl`, `p`, `to` | Sl is the skiplist; init creates it in pool p, and preheight takes integer to. |
| `XXX1`, `XXX2`, `myfree` | XXX1/XXX2 are APR comparator functions for element order and lookup; myfree is called for a released element. |

- [`os\skiplist_destroy`](../../docs/core_catalog/bindings/os.lm2#L393)

  Remove each element from the skip list.

  **Call shape:**

  ```lm2
  os\apr\skiplist_destroy(sl := input_sl; myfree := input_myfree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L312) · [apr_skiplist.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a05e3436021b76ad).

- [`os\skiplist_init`](../../docs/core_catalog/bindings/os.lm2#L949)

  Allocate a new skip list Unlike most APR functions, a pool is optional. If no pool is provided, the C standard library heap functions will be used instead.

  **Call shape:**

  ```lm2
  os\apr\skiplist_init(sl := input_sl; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L90) · [apr_skiplist.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_21ca28a32df250ae).

- [`os\skiplist_set_compare`](../../docs/core_catalog/bindings/os.lm2#L368)

  Set the comparison functions to be used for searching the skip list. If existing comparison functions are being replaced, the index will be replaced during this call. That is a potentially expensive operation.

  **Call shape:**

  ```lm2
  os\apr\skiplist_set_compare(sl := input_sl; XXX1 := input_XXX1; XXX2 := input_XXX2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L99) · [apr_skiplist.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d4d62e9ce62635d9).

- [`os\skiplist_set_preheight`](../../docs/core_catalog/bindings/os.lm2#L414)

  Set a predefined maximum height for the skip list. When a preheight is used, the height of each inserted element is computed randomly up to this preheight instead of the current skip list's height plus one used by the default implementation. Using a preheight can probably ensure more fairness with long living elements (since with an adaptative height, former elements may have been created with a low height, hence a longest path to reach them while the skip list grows). On the other hand, the default behaviour (preheight <= 0) with a growing and decreasing maximum height is more adaptative/suitable for short living values.

  **Call shape:**

  ```lm2
  os\apr\skiplist_set_preheight(sl := input_sl; to := input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L352) · [apr_skiplist.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b22f932a198d4d51).

### Characters, strings and conversions

Supporting functions compare and convert textual values.

`a` is the gbAffinity whose resources are released by gb_affinity_destroy.

- [`os\affinity_destroy`](../../docs/core_catalog/bindings/os.lm2#L2288)

  **Call shape:**

  ```lm2
  os\gb\affinity_destroy(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1050](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1050)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2f9649307cb2c4d9).

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

`mask` is a 64-bit integer; the result is its number of set bits.

- [`os\count_set_bits`](../../docs/core_catalog/bindings/os.lm2#L1736)

  **Call shape:**

  ```lm2
  os\gb\count_set_bits(mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2157](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2157)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_4d253ce1e719ffe9).

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

`s` is a gbScratchMemory; `start` and `size` supply an external memory region and its byte length for the scratch allocator.

- [`os\scratch_memory_init`](../../docs/core_catalog/bindings/os.lm2#L2202)

  **Call shape:**

  ```lm2
  os\gb\scratch_memory_init(s := input_s; start := input_start; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1283](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1283)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_383a53f98977704b).

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

`modes` is an output gbVideoMode array, and `max_mode_count` is its element capacity. Get_fullscreen_modes returns the number of written modes; get_desktop takes no arguments and returns the desktop mode.

- [`os\video_mode_get_desktop`](../../docs/core_catalog/bindings/os.lm2#L2237)

  **Call shape:**

  ```lm2
  os\gb\video_mode_get_desktop()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [gb.h:2497](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2497)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8279e7a9a52a15c4).

- [`os\video_mode_get_fullscreen_modes`](../../docs/core_catalog/bindings/os.lm2#L2214)

  **Call shape:**

  ```lm2
  os\gb\video_mode_get_fullscreen_modes(modes := input_modes; max_mode_count := input_max_mode_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2498](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2498)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_977c0a6eaee9a684).

<a id="purpose-support"></a>
## System support operations

Supporting families handle logging, environment values and value conversions.

### Logging and error messages

A category and priority characterize a log entry; an error message describes the latest operation failure.

| Arguments | Purpose and use |
| --- | --- |
| `category`, `priority`, `fmt`, `varargs`, `ap` | Log takes a category, level and format string with arguments; SetLogPriority sets a category’s message filter. |
| `prefix`, `callback`, `userdata` | Prefix supplies a level string; callback/userdata sets or retrieves the log-output function. |

- [`os\Log`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03319629d92a113e)

  Log a message with SDL_LOG_CATEGORY_APPLICATION and SDL_LOG_PRIORITY_INFO.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [SDL_log.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L227) · [SDL_log.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03319629d92a113e).

- [`os\LogCritical`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbe0efbfd7bde1a3)

  Log a message with SDL_LOG_PRIORITY_CRITICAL.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [SDL_log.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L393) · [SDL_log.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbe0efbfd7bde1a3).

- [`os\LogDebug`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7c83708eee6fea1)

  Log a message with SDL_LOG_PRIORITY_DEBUG.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [SDL_log.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L297) · [SDL_log.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7c83708eee6fea1).

- [`os\LogInfo`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b17672d9fdc60ce9)

  Log a message with SDL_LOG_PRIORITY_INFO.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [SDL_log.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L321) · [SDL_log.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b17672d9fdc60ce9).

- [`os\LogMessage`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a2aaec18f6532e8)

  Log a message with the specified category and priority.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [SDL_log.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L417) · [SDL_log.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a2aaec18f6532e8).

- [`os\LogMessageV`](../../docs/core_catalog/bindings/os.lm2#L5923)

  Log a message with the specified category and priority.

  **Call shape:**

  ```lm2
  os\sdl\LogMessageV(category := input_category; priority := input_priority; fmt := input_fmt; ap := input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_log.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L444) · [SDL_log.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07e152253befec32).

- [`os\LogTrace`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acd777fbb0962b24)

  Log a message with SDL_LOG_PRIORITY_TRACE.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [SDL_log.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L250) · [SDL_log.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acd777fbb0962b24).

- [`os\LogVerbose`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93c5a19e10c5e37e)

  Log a message with SDL_LOG_PRIORITY_VERBOSE.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [SDL_log.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L274) · [SDL_log.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93c5a19e10c5e37e).

- [`os\LogWarn`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79b174b0ec5c4b5b)

  Log a message with SDL_LOG_PRIORITY_WARN.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [SDL_log.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L345) · [SDL_log.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79b174b0ec5c4b5b).

- [`os\GetNumLogicalCPUCores`](../../docs/core_catalog/bindings/os.lm2#L6307)

  Get the number of logical CPU cores available.

  **Result:** the total number of logical CPU cores. On CPUs that include
  technologies such as hyperthreading, the number of logical cores
  may be more than the number of physical cores.

  **Call shape:**

  ```lm2
  os\sdl\GetNumLogicalCPUCores()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_cpuinfo.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L62) · [SDL_cpuinfo.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_cpuinfo.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d9cdddf02e8d36c).

- [`os\GetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L5624)

  Get the priority of a particular log category.

  **Result:** the SDL_LogPriority for the requested category.

  **Call shape:**

  ```lm2
  os\sdl\GetLogPriority(category := input_category)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_log.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L174) · [SDL_log.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ab35f1945c1cf10).

- [`os\SetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L5907)

  Set the priority of a particular log category.

  **Call shape:**

  ```lm2
  os\sdl\SetLogPriority(category := input_category; priority := input_priority)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_log.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L158) · [SDL_log.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c9a339abddbdc0d).

- [`os\SetLogPriorityPrefix`](../../docs/core_catalog/bindings/os.lm2#L5666)

  Set the text prepended to log messages of a given priority.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  os\sdl\SetLogPriorityPrefix(priority := input_priority; prefix := input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_log.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L202) · [SDL_log.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae4227a432913277).

- [`os\ClearError`](../../docs/core_catalog/bindings/os.lm2#L6101)

  Clear any previous error message for this thread.

  **Result:** true.

  **Call shape:**

  ```lm2
  os\sdl\ClearError()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_error.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L160) · [SDL_error.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee181ac0f24ca426).

- [`os\GetError`](../../docs/core_catalog/bindings/os.lm2#L6275)

  Retrieve a message about the last error that occurred on the current thread.

  **Result:** a message with information about the specific error that occurred,
  or an empty string if there hasn't been an error message set since
  the last call to SDL_ClearError().

  **Call shape:**

  ```lm2
  os\sdl\GetError()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_error.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L123) · [SDL_error.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58a362bedd3f6501).

- [`os\LogError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e03aba7bf5e45f79)

  Log a message with SDL_LOG_PRIORITY_ERROR.

  **Call form:** variadic arguments require a finite typed specialization

  Source: [SDL_log.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L369) · [SDL_log.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e03aba7bf5e45f79).

- [`os\OutOfMemory`](../../docs/core_catalog/bindings/os.lm2#L6241)

  Set an error indicating that memory allocation failed.

  **Result:** false.

  **Call shape:**

  ```lm2
  os\sdl\OutOfMemory()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_error.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L110) · [SDL_error.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_error.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0751845f66631d7a).

- [`os\GetDefaultLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L6070)

  Get the default log output function.

  **Result:** the default log output callback. It should be called with NULL for
  the userdata argument.

  **Call shape:**

  ```lm2
  os\sdl\GetDefaultLogOutputFunction()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_log.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L487) · [SDL_log.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98b82d2ba78262eb).

- [`os\GetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L6027)

  Get the current log output function.

  **Call shape:**

  ```lm2
  os\sdl\GetLogOutputFunction(callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_log.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L502) · [SDL_log.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c49dc98dcd21b67e).

- [`os\ResetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L6436)

  Reset all priorities to default.

  **Call shape:**

  ```lm2
  os\sdl\ResetLogPriorities()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_log.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L188) · [SDL_log.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d24cc31ddcd3450).

- [`os\SetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L5652)

  Replace the default log output function with one of your own.

  **Call shape:**

  ```lm2
  os\sdl\SetLogOutputFunction(callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_log.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L519) · [SDL_log.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b05f6f68c14bc14).

- [`os\SetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L5488)

  Set the priority of all log categories.

  **Call shape:**

  ```lm2
  os\sdl\SetLogPriorities(priority := input_priority)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_log.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L144) · [SDL_log.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_log.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e94b0f8a8ae2ac9).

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

- [`os\dynamic_fn_register`](../../docs/core_catalog/bindings/os.lm2#L1463)

  **Call shape:**

  ```lm2
  os\apr_util\dynamic_fn_register(szName := input_szName; pfn := input_pfn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_optional.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L60) · [apr_optional.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f8d951be2bf15aaa).

- [`os\dynamic_fn_retrieve`](../../docs/core_catalog/bindings/os.lm2#L1396)

  Private function! DO NOT USE!

  **Call shape:**

  ```lm2
  os\apr_util\dynamic_fn_retrieve(szName := input_szName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_optional.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L75) · [apr_optional.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_574657af30eabda2).

- [`os\generate_random_bytes`](../../docs/core_catalog/bindings/os.lm2#L192)

  Generate random bytes.

  **Call shape:**

  ```lm2
  os\apr\generate_random_bytes(buf := input_buf; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_general.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L236) · [apr_general.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_83f41cb3509e3af4).

- [`os\align_forward`](../../docs/core_catalog/bindings/os.lm2#L1966)

  **Call shape:**

  ```lm2
  os\gb\align_forward(ptr := input_ptr; alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:801](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L801)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8d481e00ef323b37).

- [`os\assert_handler`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a1413e0e84d174cd)

  **Call form:** variadic arguments require a finite typed specialization

  Source: [gb.h:788](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L788)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a1413e0e84d174cd).

- [`os\binary_search`](../../docs/core_catalog/bindings/os.lm2#L1908)

  Returns index or -1 if not found

  **Call shape:**

  ```lm2
  os\gb\binary_search(base := input_base; count := input_count; size := input_size; key := input_key; compare_proc := input_compare_proc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1336](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1336) · [gb.h:1338](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1338)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b1663dc2275477d1).

- [`os\default_resize_align`](../../docs/core_catalog/bindings/os.lm2#L1814)

  Use this if you don't need a "fancy" resize allocation

  **Call shape:**

  ```lm2
  os\gb\default_resize_align(a := input_a; ptr := input_ptr; old_size := input_old_size; new_size := input_new_size; alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1137](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1137) · [gb.h:1138](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1138)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2c2bc6dfc6efea98).

- [`os\dll_load`](../../docs/core_catalog/bindings/os.lm2#L1641)

  /////////////////////////////////////////////////////////////

  **Call shape:**

  ```lm2
  os\gb\dll_load(filepath := input_filepath)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:8649](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L8649) · [gb.h:2107](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2107)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d88fd549525bfec7).

- [`os\dll_unload`](../../docs/core_catalog/bindings/os.lm2#L1571)

  **Call shape:**

  ```lm2
  os\gb\dll_unload(dll := input_dll)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2108](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2108)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_12a355d78bdb9ef9).

- [`os\endian_swap16`](../../docs/core_catalog/bindings/os.lm2#L1691)

  **Call shape:**

  ```lm2
  os\gb\endian_swap16(i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2153](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2153)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8d61f29f29effb59).

- [`os\endian_swap32`](../../docs/core_catalog/bindings/os.lm2#L1709)

  **Call shape:**

  ```lm2
  os\gb\endian_swap32(i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2154](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2154)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d8fdf168ab829d34).

- [`os\endian_swap64`](../../docs/core_catalog/bindings/os.lm2#L1727)

  **Call shape:**

  ```lm2
  os\gb\endian_swap64(i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2155](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a8093d770ed9a73c).

- [`os\key_state_update`](../../docs/core_catalog/bindings/os.lm2#L2050)

  **Call shape:**

  ```lm2
  os\gb\key_state_update(s := input_s; is_down := input_is_down)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2314](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2314)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9b5564f03bb198ed).

- [`os\lfence`](../../docs/core_catalog/bindings/os.lm2#L2258)

  **Call shape:**

  ```lm2
  os\gb\lfence()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [gb.h:917](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L917)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_acc12f29d47aa774).

- [`os\mfence`](../../docs/core_catalog/bindings/os.lm2#L2263)

  **Call shape:**

  ```lm2
  os\gb\mfence()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [gb.h:915](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L915)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_5efe38b7599bceb1).

- [`os\pointer_add`](../../docs/core_catalog/bindings/os.lm2#L1977)

  **Call shape:**

  ```lm2
  os\gb\pointer_add(ptr := input_ptr; bytes := input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:803](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L803)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7563bd2cbe8228e9).

- [`os\pointer_add_const`](../../docs/core_catalog/bindings/os.lm2#L1883)

  **Call shape:**

  ```lm2
  os\gb\pointer_add_const(ptr := input_ptr; bytes := input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:805](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L805)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b47bbfd09d3e424e).

- [`os\pointer_diff`](../../docs/core_catalog/bindings/os.lm2#L1681)

  **Call shape:**

  ```lm2
  os\gb\pointer_diff(begin := input_begin; end := input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:807](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L807)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_af22a50486b74cda).

- [`os\pointer_sub`](../../docs/core_catalog/bindings/os.lm2#L1983)

  **Call shape:**

  ```lm2
  os\gb\pointer_sub(ptr := input_ptr; bytes := input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:804](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L804)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ea1650053f0e0ef6).

- [`os\pointer_sub_const`](../../docs/core_catalog/bindings/os.lm2#L1889)

  **Call shape:**

  ```lm2
  os\gb\pointer_sub_const(ptr := input_ptr; bytes := input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:806](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L806)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_4fdb629e8e8feb63).

- [`os\rdtsc`](../../docs/core_catalog/bindings/os.lm2#L2246)

  /////////////////////////////////////////////////////////////

  **Call shape:**

  ```lm2
  os\gb\rdtsc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [gb.h:2112](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2112) · [gb.h:2118](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2118)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7dd6c36530deb284).

- [`os\reverse`](../../docs/core_catalog/bindings/os.lm2#L2006)

  **Call shape:**

  ```lm2
  os\gb\reverse(base := input_base; count := input_count; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1344](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1344)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9b13fd7ff7d20219).

- [`os\sfence`](../../docs/core_catalog/bindings/os.lm2#L2268)

  **Call shape:**

  ```lm2
  os\gb\sfence()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [gb.h:916](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L916)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_127fa273d07a6247).

- [`os\shuffle`](../../docs/core_catalog/bindings/os.lm2#L2013)

  **Call shape:**

  ```lm2
  os\gb\shuffle(base := input_base; count := input_count; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1341](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1341)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_faa3772da35ebc34).

- [`os\vm_purge`](../../docs/core_catalog/bindings/os.lm2#L1605)

  **Call shape:**

  ```lm2
  os\gb\vm_purge(vm := input_vm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1072](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1072)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0fcf26c63f7e15d9).

- [`os\vm_trim`](../../docs/core_catalog/bindings/os.lm2#L1840)

  **Call shape:**

  ```lm2
  os\gb\vm_trim(vm := input_vm; lead_size := input_lead_size; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1071](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1071)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ac87d128fbbf118d).

- [`os\zero_size`](../../docs/core_catalog/bindings/os.lm2#L1993)

  **Call shape:**

  ```lm2
  os\gb\zero_size(ptr := input_ptr; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:810](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L810)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_6fdf7cd6b4b47109).

- [`os\memchr`](../../docs/core_catalog/bindings/os.lm2#L179)

  Helper macro for APR_STRINGIFY

  **Call shape:**

  ```lm2
  os\apr\memchr(s := input_s; c := input_c; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_general.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L158) · [apr_general.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2d197b9d1cdc1d36).

### Users and groups

User or group identifiers and names are converted using operating-system information.

| Arguments | Meaning and use |
| --- | --- |
| `userid`, `groupid`, `username`, `groupname` | User/group identifiers and names. `*_get` finds an ID by name, `*_name_get` returns a name by ID, and `uid_current` outputs the current user/group IDs. |
| `dirname`, `p` | `dirname` receives the named user’s home directory; output strings are allocated from APR pool `p`. |
| `left`, `right` | Two identifiers of the same kind to compare. |

- [`os\gid_compare`](../../docs/core_catalog/bindings/os.lm2#L27)

  Compare two group identifiers for equality. This function is available only if APR_HAS_USER is defined.

  **Result:** APR_SUCCESS if the apr_gid_t structures identify the same group,
  APR_EMISMATCH if not, APR_BADARG if an apr_gid_t is invalid.

  **Call shape:**

  ```lm2
  os\apr\gid_compare(left := input_left; right := input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_user.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L136) · [apr_user.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_af828884b3263df4).

- [`os\gid_get`](../../docs/core_catalog/bindings/os.lm2#L237)

  Get the groupid for a specified group name This function is available only if APR_HAS_USER is defined.

  **Call shape:**

  ```lm2
  os\apr\gid_get(groupid := input_groupid; groupname := input_groupname; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_user.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L126) · [apr_user.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4bed8b3e6db7ab4d).

- [`os\gid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1029)

  Get the group name for a specified groupid This function is available only if APR_HAS_USER is defined.

  **Call shape:**

  ```lm2
  os\apr\gid_name_get(groupname := input_groupname; groupid := input_groupid; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_user.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L116) · [apr_user.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dac79a01a564236f).

- [`os\uid_compare`](../../docs/core_catalog/bindings/os.lm2#L56)

  Compare two user identifiers for equality. This function is available only if APR_HAS_USER is defined.

  **Result:** APR_SUCCESS if the apr_uid_t structures identify the same user,
  APR_EMISMATCH if not, APR_BADARG if an apr_uid_t is invalid.

  **Call shape:**

  ```lm2
  os\apr\uid_compare(left := input_left; right := input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_user.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L102) · [apr_user.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_54bf12fa39f833ac).

- [`os\uid_current`](../../docs/core_catalog/bindings/os.lm2#L715)

  Get the userid (and groupid) of the calling process This function is available only if APR_HAS_USER is defined.

  **Call shape:**

  ```lm2
  os\apr\uid_current(userid := input_userid; groupid := input_groupid; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_user.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L59) · [apr_user.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9c32122c6786e730).

- [`os\uid_get`](../../docs/core_catalog/bindings/os.lm2#L700)

  Get the userid (and groupid) for the specified username This function is available only if APR_HAS_USER is defined.

  **Call shape:**

  ```lm2
  os\apr\uid_get(userid := input_userid; groupid := input_groupid; username := input_username; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_user.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L80) · [apr_user.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_16bfe2587ea0333e).

- [`os\uid_homepath_get`](../../docs/core_catalog/bindings/os.lm2#L1059)

  Get the home directory for the named user This function is available only if APR_HAS_USER is defined.

  **Call shape:**

  ```lm2
  os\apr\uid_homepath_get(dirname := input_dirname; username := input_username; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_user.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L91) · [apr_user.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_66f78dd68d01cb06).

- [`os\uid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1044)

  Get the user name for a specified userid This function is available only if APR_HAS_USER is defined.

  **Call shape:**

  ```lm2
  os\apr\uid_name_get(username := input_username; userid := input_userid; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_user.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L70) · [apr_user.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3dca7d36c50bc847).

### LDAP directories

LDAP context and options prepare a connection and parse directory-service addresses.

| Arguments | Meaning and use |
| --- | --- |
| `url`, `url_in`, `ludpp` | Input LDAP URL; parse functions write its parsed descriptor through `ludpp`. |
| `ld`, `bindDN`, `bindPW` | LDAP connection and bind name/password for rebinding when following a referral. |
| `pool`, `result_err` | APR pool for created data and output result/error details. |

- [`os\ldap_is_ldap_url`](../../docs/core_catalog/bindings/os.lm2#L1406)

  Is this URL an ldap url? ldap://

  **Call shape:**

  ```lm2
  os\apr_util\ldap_is_ldap_url(url := input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_ldap_url.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L70) · [apr_ldap_url.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_efbec99ade192405).

- [`os\ldap_is_ldapi_url`](../../docs/core_catalog/bindings/os.lm2#L1412)

  Is this URL an ldap socket url? ldapi://

  **Call shape:**

  ```lm2
  os\apr_util\ldap_is_ldapi_url(url := input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_ldap_url.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L82) · [apr_ldap_url.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3ed1f46050fa5750).

- [`os\ldap_is_ldaps_url`](../../docs/core_catalog/bindings/os.lm2#L1418)

  Is this URL an SSL ldap url? ldaps://

  **Call shape:**

  ```lm2
  os\apr_util\ldap_is_ldaps_url(url := input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_ldap_url.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L76) · [apr_ldap_url.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_02b19af014b32af1).

- [`os\ldap_rebind_add`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2024a8a47aa497c8)

  APR LDAP rebind_add function

  **Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [apr_ldap_rebind.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L54) · [apr_ldap_rebind.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2024a8a47aa497c8).

- [`os\ldap_rebind_remove`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e1f4fa297c19e7b4)

  APR LDAP rebind_remove function

  **Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [apr_ldap_rebind.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L80) · [apr_ldap_rebind.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e1f4fa297c19e7b4).

- [`os\ldap_url_parse`](../../docs/core_catalog/bindings/os.lm2#L1492)

  Parse an LDAP URL.

  **Call shape:**

  ```lm2
  os\apr_util\ldap_url_parse(pool := input_pool; url_in := input_url_in; ludpp := input_ludpp; result_err := input_result_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_ldap_url.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L100) · [apr_ldap_url.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f9a39d891d8398ac).

- [`os\ldap_url_parse_ext`](../../docs/core_catalog/bindings/os.lm2#L1501)

  Parse an LDAP URL.

  **Call shape:**

  ```lm2
  os\apr_util\ldap_url_parse_ext(pool := input_pool; url_in := input_url_in; ludpp := input_ludpp; result_err := input_result_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_ldap_url.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L88) · [apr_ldap_url.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bec7663d376d29b6).

### Platform handles

Conversions associate a portable resource representation with its platform handle.

| Arguments | Purpose and use |
| --- | --- |
| `thedir`, `dir`, `thefile`, `file`, `thesock`, `sock`, `apr_sock`, `os_sock_info` | APR get/put converts file/directory/socket handles between APR and the native OS. Make takes a native-socket description. |
| `ospmutex`, `pmutex`, `osshm`, `shm`, `thethd`, `thd`, `thekey`, `key` | Corresponding pairs represent a process mutex, shared memory, thread and thread-local key. |
| `pool`, `cont`, `flags`, `register_cleanup` | A pool owns the wrapper; flags select file behavior, and register_cleanup selects cleanup when the pool ends. |
| `tid1`, `tid2`, `uuid_data` | Thread_equal compares two native thread IDs; uuid_data receives a 16-byte UUID. |

- [`os\os_default_encoding`](../../docs/core_catalog/bindings/os.lm2#L1145)

  Get the name of the system default character set.

  **Call shape:**

  ```lm2
  os\apr\os_default_encoding(pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L528) · [apr_portable.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4bcb529e3576d5b1).

- [`os\os_dir_get`](../../docs/core_catalog/bindings/os.lm2#L843)

  convert the dir from apr type to os specific type.

  **Call shape:**

  ```lm2
  os\apr\os_dir_get(thedir := input_thedir; dir := input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L234) · [apr_portable.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_da2abbbe615049f4).

- [`os\os_dir_put`](../../docs/core_catalog/bindings/os.lm2#L747)

  convert the dir from os specific type to apr type.

  **Call shape:**

  ```lm2
  os\apr\os_dir_put(dir := input_dir; thedir := input_thedir; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L392) · [apr_portable.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_21b2a10c25aad6b2).

- [`os\os_file_get`](../../docs/core_catalog/bindings/os.lm2#L264)

  convert the file from apr type to os specific type. On Unix, it is only possible to get a file descriptor from an apr file type.

  **Call shape:**

  ```lm2
  os\apr\os_file_get(thefile := input_thefile; file := input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L224) · [apr_portable.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_63495d02455c9e5a).

- [`os\os_file_put`](../../docs/core_catalog/bindings/os.lm2#L796)

  convert the file from os specific type to apr type. On Unix, it is only possible to put a file descriptor into an apr file type.

  **Call shape:**

  ```lm2
  os\apr\os_file_put(file := input_file; thefile := input_thefile; flags := input_flags; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L352) · [apr_portable.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7dc2d0b9efe37212).

- [`os\os_global_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L276)

  **Call shape:**

  ```lm2
  os\apr\os_global_mutex_get(ospmutex := input_ospmutex; pmutex := input_pmutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ca489cd225ebd756).

- [`os\os_locale_encoding`](../../docs/core_catalog/bindings/os.lm2#L1152)

  Get the name of the current locale character set. Defers to apr_os_default_encoding() if the current locale's data can't be retrieved on this system.

  **Call shape:**

  ```lm2
  os\apr\os_locale_encoding(pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L535) · [apr_portable.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a3844acb91487cb2).

- [`os\os_pipe_put`](../../docs/core_catalog/bindings/os.lm2#L830)

  convert the file from os specific type to apr type. On Unix, it is only possible to put a file descriptor into an apr file type.

  **Call shape:**

  ```lm2
  os\apr\os_pipe_put(file := input_file; thefile := input_thefile; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L365) · [apr_portable.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_70414c2b6a6f2fd4).

- [`os\os_pipe_put_ex`](../../docs/core_catalog/bindings/os.lm2#L814)

  convert the file from os specific type to apr type. On Unix, it is only possible to put a file descriptor into an apr file type.

  **Call shape:**

  ```lm2
  os\apr\os_pipe_put_ex(file := input_file; thefile := input_thefile; register_cleanup := input_register_cleanup; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L377) · [apr_portable.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1ce656e6b232e2fc).

- [`os\os_shm_get`](../../docs/core_catalog/bindings/os.lm2#L318)

  convert the shm from apr type to os specific type.

  **Call shape:**

  ```lm2
  os\apr\os_shm_get(osshm := input_osshm; shm := input_shm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L287) · [apr_portable.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_79b6ac03ba25b738).

- [`os\os_shm_put`](../../docs/core_catalog/bindings/os.lm2#L935)

  convert the shared memory from os specific type to apr type. On fork()ed architectures, this is typically nothing more than the memory block mapped. On non-fork architectures, this is typically some internal handle to pass the mapping from process to process.

  **Call shape:**

  ```lm2
  os\apr\os_shm_put(shm := input_shm; osshm := input_osshm; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L479) · [apr_portable.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b3088b1c0338e653).

- [`os\os_sock_get`](../../docs/core_catalog/bindings/os.lm2#L331)

  Convert the socket from an apr type to an OS specific socket

  **Call shape:**

  ```lm2
  os\apr\os_sock_get(thesock := input_thesock; sock := input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L242) · [apr_portable.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2d6b9c56693173de).

- [`os\os_sock_make`](../../docs/core_catalog/bindings/os.lm2#L966)

  Create a socket from an existing descriptor and local and remote socket addresses. If you only know the descriptor/handle or if it isn't really a true socket, use apr_os_sock_put() instead.

  **Call shape:**

  ```lm2
  os\apr\os_sock_make(apr_sock := input_apr_sock; os_sock_info := input_os_sock_info; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L417) · [apr_portable.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0f878120e3651d19).

- [`os\os_sock_put`](../../docs/core_catalog/bindings/os.lm2#L984)

  Convert a socket from the os specific type to the APR type. If sock points to NULL, a socket will be created from the pool provided. If **sock does not point to NULL, the structure pointed to by sock will be reused and updated with the given socket. If it is a true socket, it is best to call apr_os_sock_make() and provide APR with more information about the socket.

  **Call shape:**

  ```lm2
  os\apr\os_sock_put(sock := input_sock; thesock := input_thesock; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L402) · [apr_portable.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_addce4698f2509eb).

- [`os\os_thread_current`](../../docs/core_catalog/bindings/os.lm2#L1083)

  Get the thread ID

  **Call shape:**

  ```lm2
  os\apr\os_thread_current()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [apr_portable.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L335) · [apr_portable.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c986fd177943dca4).

- [`os\os_thread_equal`](../../docs/core_catalog/bindings/os.lm2#L41)

  Compare two thread id's

  **Result:** non-zero if the two threads are equal, zero otherwise

  **Call shape:**

  ```lm2
  os\apr\os_thread_equal(tid1 := input_tid1; tid2 := input_tid2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L340) · [apr_portable.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fe3003a3f58e26b1).

- [`os\os_thread_get`](../../docs/core_catalog/bindings/os.lm2#L882)

  convert the thread to os specific type from apr type.

  **Call shape:**

  ```lm2
  os\apr\os_thread_get(thethd := input_thethd; thd := input_thd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L300) · [apr_portable.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_56457c4e03d0c586).

- [`os\os_thread_put`](../../docs/core_catalog/bindings/os.lm2#L999)

  convert the thread from os specific type to apr type.

  **Call shape:**

  ```lm2
  os\apr\os_thread_put(thd := input_thd; thethd := input_thethd; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L316) · [apr_portable.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7e833a27ba316837).

- [`os\os_threadkey_get`](../../docs/core_catalog/bindings/os.lm2#L344)

  convert the thread private memory key to os specific type from an apr type.

  **Call shape:**

  ```lm2
  os\apr\os_threadkey_get(thekey := input_thekey; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L308) · [apr_portable.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3aebe013c1f5ae7c).

- [`os\os_threadkey_put`](../../docs/core_catalog/bindings/os.lm2#L1014)

  convert the thread private memory key from os specific type to apr type.

  **Call shape:**

  ```lm2
  os\apr\os_threadkey_put(key := input_key; thekey := input_thekey; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L326) · [apr_portable.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_49cdbfa2a44f2147).

- [`os\os_uuid_get`](../../docs/core_catalog/bindings/os.lm2#L107)

  Private: apr-util's apr_uuid module when supported by the platform

  **Call shape:**

  ```lm2
  os\apr\os_uuid_get(uuid_data := input_uuid_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_portable.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L521) · [apr_portable.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_07485b534ce4c6c1).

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

- [`os\skiplist_add`](../../docs/core_catalog/bindings/os.lm2#L428)

  Add an element into the skip list using the existing comparison function allowing for duplicates. If no comparison function has been set for the skip list, the element will not be inserted and NULL will be returned.

  **Call shape:**

  ```lm2
  os\apr\skiplist_add(sl := input_sl; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L233) · [apr_skiplist.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fc2536677cfcbb5d).

- [`os\skiplist_add_compare`](../../docs/core_catalog/bindings/os.lm2#L465)

  Add an element into the skip list using the specified comparison function allowing for duplicates.

  **Call shape:**

  ```lm2
  os\apr\skiplist_add_compare(sl := input_sl; data := input_data; comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L223) · [apr_skiplist.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_df2b4e2888d2fcb5).

- [`os\skiplist_add_index`](../../docs/core_catalog/bindings/os.lm2#L359)

  Set the indexing functions to the specified comparison functions and rebuild the index. If an index already exists, it will not be replaced and the comparison functions will not be changed.

  **Call shape:**

  ```lm2
  os\apr\skiplist_add_index(sl := input_sl; XXX1 := input_XXX1; XXX2 := input_XXX2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L112) · [apr_skiplist.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0bac282c926a8a72).

- [`os\skiplist_alloc`](../../docs/core_catalog/bindings/os.lm2#L652)

  Allocate memory using the same mechanism as the skip list. If a pool was provided to apr_skiplist_init(), memory will be allocated from the pool or from a free list maintained with the skip list. Otherwise, memory will be allocated using the C standard library heap functions.

  **Call shape:**

  ```lm2
  os\apr\skiplist_alloc(sl := input_sl; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L67) · [apr_skiplist.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_24e99b44c16298b5).

- [`os\skiplist_element`](../../docs/core_catalog/bindings/os.lm2#L1197)

  Return the element of the skip list node

  **Call shape:**

  ```lm2
  os\apr\skiplist_element(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L197) · [apr_skiplist.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ee80e28f8c4b5c15).

- [`os\skiplist_find`](../../docs/core_catalog/bindings/os.lm2#L559)

  Return the next matching element in the skip list using the current comparison function.

  **Call shape:**

  ```lm2
  os\apr\skiplist_find(sl := input_sl; data := input_data; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L145) · [apr_skiplist.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f869fdb583a2d3b1).

- [`os\skiplist_find_compare`](../../docs/core_catalog/bindings/os.lm2#L600)

  Return the next matching element in the skip list using the specified comparison function.

  **Call shape:**

  ```lm2
  os\apr\skiplist_find_compare(sl := input_sl; data := input_data; iter := input_iter; func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L131) · [apr_skiplist.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_817768bcb84df6eb).

- [`os\skiplist_free`](../../docs/core_catalog/bindings/os.lm2#L450)

  Free memory using the same mechanism as the skip list. If a pool was provided to apr_skiplist_init(), memory will be added to a free list maintained with the skip list and be available to operations on the skip list or to other calls to apr_skiplist_alloc(). Otherwise, memory will be freed using the C standard library heap functions.

  **Call shape:**

  ```lm2
  os\apr\skiplist_free(sl := input_sl; mem := input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L78) · [apr_skiplist.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cb8814c0e4c1d123).

- [`os\skiplist_getlist`](../../docs/core_catalog/bindings/os.lm2#L1186)

  Return the list maintained by the skip list abstraction.

  **Call shape:**

  ```lm2
  os\apr\skiplist_getlist(sl := input_sl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L125) · [apr_skiplist.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5e3d2b0d4304015e).

- [`os\skiplist_height`](../../docs/core_catalog/bindings/os.lm2#L67)

  Return the height of the list (number of skip paths), in O(1).

  **Call shape:**

  ```lm2
  os\apr\skiplist_height(sl := input_sl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L340) · [apr_skiplist.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5c8b710c41614701).

- [`os\skiplist_insert`](../../docs/core_catalog/bindings/os.lm2#L436)

  Insert an element into the skip list using the existing comparison function if it does not already exist. If no comparison function has been set for the skip list, the element will not be inserted and NULL will be returned.

  **Call shape:**

  ```lm2
  os\apr\skiplist_insert(sl := input_sl; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L213) · [apr_skiplist.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6a9b950114caf5c0).

- [`os\skiplist_insert_compare`](../../docs/core_catalog/bindings/os.lm2#L473)

  Insert an element into the skip list using the specified comparison function if it does not already exist.

  **Call shape:**

  ```lm2
  os\apr\skiplist_insert_compare(sl := input_sl; data := input_data; comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L203) · [apr_skiplist.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_620e1ef06441c747).

- [`os\skiplist_last`](../../docs/core_catalog/bindings/os.lm2#L567)

  Return the last matching element in the skip list using the current comparison function.

  **Call shape:**

  ```lm2
  os\apr\skiplist_last(sl := input_sl; data := input_data; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L168) · [apr_skiplist.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_92d72ea72b5439b8).

- [`os\skiplist_last_compare`](../../docs/core_catalog/bindings/os.lm2#L584)

  Return the last matching element in the skip list using the specified comparison function.

  **Call shape:**

  ```lm2
  os\apr\skiplist_last_compare(sl := input_sl; data := input_data; iter := input_iter; comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L155) · [apr_skiplist.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_80a7b3bf158061a3).

- [`os\skiplist_merge`](../../docs/core_catalog/bindings/os.lm2#L1165)

  Merge two skip lists. XXX SEMANTICS

  **Call shape:**

  ```lm2
  os\apr\skiplist_merge(sl1 := input_sl1; sl2 := input_sl2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L368) · [apr_skiplist.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_64102e55fd811d81).

- [`os\skiplist_next`](../../docs/core_catalog/bindings/os.lm2#L629)

  Return the next element in the skip list. If iter points to a NULL value on entry, NULL will be returned.

  **Call shape:**

  ```lm2
  os\apr\skiplist_next(sl := input_sl; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L179) · [apr_skiplist.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f648c139ab3a4f71).

- [`os\skiplist_peek`](../../docs/core_catalog/bindings/os.lm2#L1176)

  Return the first element in the skip list, leaving the element in the skip list. NULL will be returned if there are no elements

  **Call shape:**

  ```lm2
  os\apr\skiplist_peek(sl := input_sl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L327) · [apr_skiplist.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_51fba7ba690bfc8a).

- [`os\skiplist_pop`](../../docs/core_catalog/bindings/os.lm2#L382)

  Return the first element in the skip list, removing the element from the skip list. NULL will be returned if there are no elements

  **Call shape:**

  ```lm2
  os\apr\skiplist_pop(sl := input_sl; myfree := input_myfree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L319) · [apr_skiplist.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_043797c40684c978).

- [`os\skiplist_preheight`](../../docs/core_catalog/bindings/os.lm2#L73)

  Return the predefined maximum height of the skip list.

  **Call shape:**

  ```lm2
  os\apr\skiplist_preheight(sl := input_sl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L346) · [apr_skiplist.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2c93d4ebb5b045b7).

- [`os\skiplist_previous`](../../docs/core_catalog/bindings/os.lm2#L637)

  Return the previous element in the skip list. If iter points to a NULL value on entry, NULL will be returned.

  **Call shape:**

  ```lm2
  os\apr\skiplist_previous(sl := input_sl; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L188) · [apr_skiplist.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fe42934ba09fcd6c).

- [`os\skiplist_remove`](../../docs/core_catalog/bindings/os.lm2#L491)

  Remove an element from the skip list using the existing comparison function for locating the element. In the case of duplicates, the 1st entry will be removed. If the element is not found, 0 will be returned. Otherwise, the heightXXX will be returned. If no comparison function has been set for the skip list, the element will not be removed and 0 will be returned.

  **Call shape:**

  ```lm2
  os\apr\skiplist_remove(sl := input_sl; data := input_data; myfree := input_myfree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L292) · [apr_skiplist.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2c834201de754cbc).

- [`os\skiplist_remove_all`](../../docs/core_catalog/bindings/os.lm2#L400)

  Remove all elements from the skip list.

  **Call shape:**

  ```lm2
  os\apr\skiplist_remove_all(sl := input_sl; myfree := input_myfree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L305) · [apr_skiplist.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c00c04170f05d87a).

- [`os\skiplist_remove_compare`](../../docs/core_catalog/bindings/os.lm2#L526)

  Remove an element from the skip list using the specified comparison function for locating the element. In the case of duplicates, the 1st entry will be removed. If the element is not found, 0 will be returned. Otherwise, the heightXXX will be returned.

  **Call shape:**

  ```lm2
  os\apr\skiplist_remove_compare(sl := input_sl; data := input_data; myfree := input_myfree; comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L279) · [apr_skiplist.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_50c47cb3e95e2f9a).

- [`os\skiplist_remove_node`](../../docs/core_catalog/bindings/os.lm2#L615)

  Remove a node from the skip list.

  **Call shape:**

  ```lm2
  os\apr\skiplist_remove_node(sl := input_sl; iter := input_iter; myfree := input_myfree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L269) · [apr_skiplist.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_801e2b4b717d26fa).

- [`os\skiplist_replace`](../../docs/core_catalog/bindings/os.lm2#L507)

  Add an element into the skip list using the existing comparison function removing the existing duplicates. If no comparison function has been set for the skip list, the element will not be inserted, none will be replaced, and NULL will be returned.

  **Call shape:**

  ```lm2
  os\apr\skiplist_replace(sl := input_sl; data := input_data; myfree := input_myfree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L257) · [apr_skiplist.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7ffec6ccde8ab614).

- [`os\skiplist_replace_compare`](../../docs/core_catalog/bindings/os.lm2#L544)

  Add an element into the skip list using the specified comparison function removing the existing duplicates. If no comparison function has been set for the skip list, the element will not be inserted, none will be replaced, and NULL will be returned.

  **Call shape:**

  ```lm2
  os\apr\skiplist_replace_compare(sl := input_sl; data := input_data; myfree := input_myfree; comp := input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L243) · [apr_skiplist.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b18dff08a1e78bca).

- [`os\skiplist_size`](../../docs/core_catalog/bindings/os.lm2#L83)

  Return the size of the list (number of elements), in O(1).

  **Call shape:**

  ```lm2
  os\apr\skiplist_size(sl := input_sl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_skiplist.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L334) · [apr_skiplist.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_22aaadfb0d4800eb).

### Characters, strings and conversions

Supporting functions compare and convert textual values.

| Arguments | Purpose and use |
| --- | --- |
| `str`, `string`, `c`, `value`, `base` | Character helpers take a character code; first/last occurrence searches for c in str. Integer-to-string takes a number and radix base. |
| `buffer`, `len` | UCS-2 → UTF-8 writes buffer with byte capacity len. |
| `a`, `b`, `n` | Case-insensitive comparison takes two strings; n limits comparison to their first n bytes. |

- [`os\char_first_occurence`](../../docs/core_catalog/bindings/os.lm2#L1865)

  **Call shape:**

  ```lm2
  os\gb\char_first_occurence(str := input_str; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1381](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1381)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0a3ec27a5f0de4c9).

- [`os\char_is_alpha`](../../docs/core_catalog/bindings/os.lm2#L1761)

  **Call shape:**

  ```lm2
  os\gb\char_is_alpha(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1357](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1357)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_79d4dc89deacd6e8).

- [`os\char_is_alphanumeric`](../../docs/core_catalog/bindings/os.lm2#L1766)

  **Call shape:**

  ```lm2
  os\gb\char_is_alphanumeric(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1358](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1358)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b9545684c2539ab4).

- [`os\char_is_digit`](../../docs/core_catalog/bindings/os.lm2#L1771)

  **Call shape:**

  ```lm2
  os\gb\char_is_digit(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1355](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1355)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_90e1c678f2d290b2).

- [`os\char_is_hex_digit`](../../docs/core_catalog/bindings/os.lm2#L1776)

  **Call shape:**

  ```lm2
  os\gb\char_is_hex_digit(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1356](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1356)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8d0622a2860cb52c).

- [`os\char_is_space`](../../docs/core_catalog/bindings/os.lm2#L1781)

  **Call shape:**

  ```lm2
  os\gb\char_is_space(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1354](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1354)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_753a3e0d92b56f2c).

- [`os\char_last_occurence`](../../docs/core_catalog/bindings/os.lm2#L1871)

  **Call shape:**

  ```lm2
  os\gb\char_last_occurence(str := input_str; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1382](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1382)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe1614ca8209e761).

- [`os\char_to_lower`](../../docs/core_catalog/bindings/os.lm2#L1747)

  /////////////////////////////////////////////////////////////

  **Call shape:**

  ```lm2
  os\gb\char_to_lower(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1346](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1346) · [gb.h:1352](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1352)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c74dca6e262e96e0).

- [`os\char_to_upper`](../../docs/core_catalog/bindings/os.lm2#L1752)

  **Call shape:**

  ```lm2
  os\gb\char_to_upper(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1353](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1353)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_44b76cc98929ab3d).

- [`os\digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L1790)

  **Call shape:**

  ```lm2
  os\gb\digit_to_int(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1359](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1359)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_897f8836c285c580).

- [`os\hex_digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L1795)

  **Call shape:**

  ```lm2
  os\gb\hex_digit_to_int(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1360](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1360)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_be538fc6bd3a4758).

- [`os\i64_to_str`](../../docs/core_catalog/bindings/os.lm2#L1853)

  **Call shape:**

  ```lm2
  os\gb\i64_to_str(value := input_value; string := input_string; base := input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1392](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1392)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_390abbf68a7bc06a).

- [`os\u64_to_str`](../../docs/core_catalog/bindings/os.lm2#L1921)

  **Call shape:**

  ```lm2
  os\gb\u64_to_str(value := input_value; string := input_string; base := input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1393](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1393)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fd31bd3085212627).

- [`os\ucs2_to_utf8`](../../docs/core_catalog/bindings/os.lm2#L2228)

  **Call shape:**

  ```lm2
  os\gb\ucs2_to_utf8(buffer := input_buffer; len := input_len; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1408](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1408)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e830254c2dc3628b).

- [`os\ucs2_to_utf8_buf`](../../docs/core_catalog/bindings/os.lm2#L1669)

  **Call shape:**

  ```lm2
  os\gb\ucs2_to_utf8_buf(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1410](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1410)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_17c6a93c9c3793df).

- [`os\strcasecmp`](../../docs/core_catalog/bindings/os.lm2#L96)

  A couple of prototypes for functions in case some platform doesn't have it

  **Call shape:**

  ```lm2
  os\apr\strcasecmp(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cpystrn.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/strings/apr_cpystrn.c#L246) · [apr_general.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bb9748c98bd1db26).

- [`os\strncasecmp`](../../docs/core_catalog/bindings/os.lm2#L151)

  **Call shape:**

  ```lm2
  os\apr\strncasecmp(a := input_a; b := input_b; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_general.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2fdef6af28758033).

<a id="example-capi_c74dca6e262e96e0"></a>
#### Call template: `os\char_to_lower`

Convert the ASCII letter A to its lowercase code point.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        char: c
        return: char
        run:
            return: os\char_to_lower(c := c)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `c` | `65` — The native char value 65, ASCII A. |

Conditions of this example:

- This fixture uses the ASCII execution character set of the supported build profile.

The check expects the native result: `97`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2#L60)

Test execution status: `NOT_RUN`.

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `arena`, `tmp_mem` | Scratch memory or an arena selects temporary storage; begin returns checkpoint tmp_mem, and end releases allocations made after it. |
| `allocator_data`, `type`, `size`, `alignment`, `old_memory`, `old_size`, `flags` | The allocator callback takes the operation type, byte size/alignment and the old allocation for resize. |
| `addr`, `vm`, `ptr` | VM alloc/free takes a requested address/mapping description; scratch is_in_use checks whether ptr belongs to an active scratch allocation. |

- [`os\scratch_allocator`](../../docs/core_catalog/bindings/os.lm2#L2364)

  Allocation Types: alloc, free, free_all, resize

  **Call shape:**

  ```lm2
  os\gb\scratch_allocator(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1287](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1287) · [gb.h:1288](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1288)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9ae8f54c876bbf9a).

- [`os\scratch_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L1943)

  **Call shape:**

  ```lm2
  os\gb\scratch_allocator_proc(allocator_data := input_allocator_data; type := input_type; size := input_size; alignment := input_alignment; old_memory := input_old_memory; old_size := input_old_size; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1289](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1289)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_816fd9b4a53d7376).

- [`os\scratch_memory_is_in_use`](../../docs/core_catalog/bindings/os.lm2#L2189)

  **Call shape:**

  ```lm2
  os\gb\scratch_memory_is_in_use(s := input_s; ptr := input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1284](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1284)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_32dfc451a0b98b17).

- [`os\temp_arena_memory_begin`](../../docs/core_catalog/bindings/os.lm2#L2305)

  **Call shape:**

  ```lm2
  os\gb\temp_arena_memory_begin(arena := input_arena)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1187](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1187)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f14fc4a2feff298c).

- [`os\temp_arena_memory_end`](../../docs/core_catalog/bindings/os.lm2#L1580)

  **Call shape:**

  ```lm2
  os\gb\temp_arena_memory_end(tmp_mem := input_tmp_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1188](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1188)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_10f36c3774c9eb99).

- [`os\vm_alloc`](../../docs/core_catalog/bindings/os.lm2#L1955)

  **Call shape:**

  ```lm2
  os\gb\vm_alloc(addr := input_addr; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1069](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1069)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_afb4501447584fdf).

- [`os\vm_free`](../../docs/core_catalog/bindings/os.lm2#L1600)

  **Call shape:**

  ```lm2
  os\gb\vm_free(vm := input_vm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1070](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1070)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f2960eb1fea78028).

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

| Arguments | Purpose and use |
| --- | --- |
| `width`, `height`, `bits_per_pixel` | Pixel dimensions and bits per pixel form a gbVideoMode value. |
| `mode` | A gbVideoMode value is passed to the mode-availability check. |

- [`os\video_mode`](../../docs/core_catalog/bindings/os.lm2#L1619)

  **Call shape:**

  ```lm2
  os\gb\video_mode(width := input_width; height := input_height; bits_per_pixel := input_bits_per_pixel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2495](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2495)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d43d557636583d92).

- [`os\video_mode_is_valid`](../../docs/core_catalog/bindings/os.lm2#L1590)

  **Call shape:**

  ```lm2
  os\gb\video_mode_is_valid(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2496](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2496)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c9110a952cdb67a9).

[All operator groups](../operators.en.md)
