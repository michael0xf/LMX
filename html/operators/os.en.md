# Operating system

Operating system — the Apache APR, Apache APR-util, gb and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os`.

System operations expose processes, environment settings, platform information and application resources. Choose a section by resource: loading a module, running a process, logging and time each have their own setup and completion steps.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L2005) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L14) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L1738) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L6658) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

  **Call form `SDL_AppEvent`:** application/port-owned hook requires an explicit owner implementation

  <details>
  <summary>Details from the library documentation</summary>

  Apps implement this function when using SDL_MAIN_USE_CALLBACKS. If using a
  standard "main" function, you should not supply this.

  This function is called as needed by SDL after SDL_AppInit returns
  SDL_APP_CONTINUE. It is called once for each new event.

  There is (currently) no guarantee about what thread this will be called
  from; whatever thread pushes an event onto SDL's queue will trigger this
  function. SDL is responsible for pumping the event queue between each call
  to SDL_AppIterate, so in normal operation one should only get events in a
  serial fashion, but be careful if you have a thread that explicitly calls
  SDL_PushEvent. SDL itself will push events to the queue on the main thread.

  Events sent to this function are not owned by the app; if you need to save
  the data, you should copy it.

  This function should not go into an infinite mainloop; it should handle the
  provided event appropriately and return.

  The `appstate` parameter is an optional pointer provided by the app during
  SDL_AppInit(). If the app never provided a pointer, this will be NULL.

  If this function returns SDL_APP_CONTINUE, the app will continue normal
  operation, receiving repeated calls to SDL_AppIterate and SDL_AppEvent for
  the life of the program. If this function returns SDL_APP_FAILURE, SDL will
  call SDL_AppQuit and terminate the process with an exit code that reports
  an error to the platform. If it returns SDL_APP_SUCCESS, SDL calls
  SDL_AppQuit and terminates with an exit code that reports success to the
  platform.

  This function runs when a new event (mouse input, keypresses, etc) occurs.

  threadsafety: This function may get called concurrently with
  SDL_AppIterate() or SDL_AppQuit() for events not pushed from
  the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AppInit
  sa: SDL_AppIterate

  </details>

  Source: [load-bitmaps.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fexamples%2Fasyncio%2F01-load-bitmaps%2Fload-bitmaps.c&lang=en#line-60) · [SDL_main.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-398) · [LMX description: platform_extra_sdl3.lmx:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4657)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16433e8a99b7f38b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AppEvent](https://wiki.libsdl.org/SDL3/SDL_AppEvent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\AppInit`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1777e9ffd18d1ac6)

  App-implemented initial entry point for SDL_MAIN_USE_CALLBACKS apps.

  **Result:** SDL_APP_FAILURE to terminate with an error, SDL_APP_SUCCESS to
  terminate with success, SDL_APP_CONTINUE to continue.

  **Call form `SDL_AppInit`:** application/port-owned hook requires an explicit owner implementation

  <details>
  <summary>Details from the library documentation</summary>

  Apps implement this function when using SDL_MAIN_USE_CALLBACKS. If using a
  standard "main" function, you should not supply this.

  This function is called by SDL once, at startup. The function should
  initialize whatever is necessary, possibly create windows and open audio
  devices, etc. The `argc` and `argv` parameters work like they would with a
  standard "main" function.

  This function should not go into an infinite mainloop; it should do any
  one-time setup it requires and then return.

  The app may optionally assign a pointer to `*appstate`. This pointer will
  be provided on every future call to the other entry points, to allow
  application state to be preserved between functions without the app needing
  to use a global variable. If this isn't set, the pointer will be NULL in
  future entry points.

  If this function returns SDL_APP_CONTINUE, the app will proceed to normal
  operation, and will begin receiving repeated calls to SDL_AppIterate and
  SDL_AppEvent for the life of the program. If this function returns
  SDL_APP_FAILURE, SDL will call SDL_AppQuit and terminate the process with
  an exit code that reports an error to the platform. If it returns
  SDL_APP_SUCCESS, SDL calls SDL_AppQuit and terminates with an exit code
  that reports success to the platform.

  This function is called by SDL on the main thread.

  This function runs once at startup.

  threadsafety: This function is called once by SDL, at startup, on a single
  thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AppIterate
  sa: SDL_AppEvent
  sa: SDL_AppQuit

  </details>

  Source: [load-bitmaps.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fexamples%2Fasyncio%2F01-load-bitmaps%2Fload-bitmaps.c&lang=en#line-26) · [SDL_main.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-298) · [LMX description: platform_extra_sdl3.lmx:4659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4659)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1777e9ffd18d1ac6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AppInit](https://wiki.libsdl.org/SDL3/SDL_AppInit) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\AppIterate`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f7223a500a4c7b4)

  App-implemented iteration entry point for SDL_MAIN_USE_CALLBACKS apps.

  **Result:** SDL_APP_FAILURE to terminate with an error, SDL_APP_SUCCESS to
  terminate with success, SDL_APP_CONTINUE to continue.

  **Call form `SDL_AppIterate`:** application/port-owned hook requires an explicit owner implementation

  <details>
  <summary>Details from the library documentation</summary>

  Apps implement this function when using SDL_MAIN_USE_CALLBACKS. If using a
  standard "main" function, you should not supply this.

  This function is called repeatedly by SDL after SDL_AppInit returns
  SDL_APP_CONTINUE. The function should operate as a single iteration the
  program's primary loop; it should update whatever state it needs and draw a
  new frame of video, usually.

  On some platforms, this function will be called at the refresh rate of the
  display (which might change during the life of your app!). There are no
  promises made about what frequency this function might run at. You should
  use SDL's timer functions if you need to see how much time has passed since
  the last iteration.

  There is no need to process the SDL event queue during this function; SDL
  will send events as they arrive in SDL_AppEvent, and in most cases the
  event queue will be empty when this function runs anyhow.

  This function should not go into an infinite mainloop; it should do one
  iteration of whatever the program does and return.

  The `appstate` parameter is an optional pointer provided by the app during
  SDL_AppInit(). If the app never provided a pointer, this will be NULL.

  If this function returns SDL_APP_CONTINUE, the app will continue normal
  operation, receiving repeated calls to SDL_AppIterate and SDL_AppEvent for
  the life of the program. If this function returns SDL_APP_FAILURE, SDL will
  call SDL_AppQuit and terminate the process with an exit code that reports
  an error to the platform. If it returns SDL_APP_SUCCESS, SDL calls
  SDL_AppQuit and terminates with an exit code that reports success to the
  platform.

  This function is called by SDL on the main thread.

  This function runs once per frame, and is the heart of the program.

  threadsafety: This function may get called concurrently with SDL_AppEvent()
  for events not pushed on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AppInit
  sa: SDL_AppEvent

  </details>

  Source: [load-bitmaps.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fexamples%2Fasyncio%2F01-load-bitmaps%2Fload-bitmaps.c&lang=en#line-70) · [SDL_main.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-347) · [LMX description: platform_extra_sdl3.lmx:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4661)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f7223a500a4c7b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AppIterate](https://wiki.libsdl.org/SDL3/SDL_AppIterate) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\AppQuit`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ebd2fb37871bcc9c)

  App-implemented deinit entry point for SDL_MAIN_USE_CALLBACKS apps.

  **Call form `SDL_AppQuit`:** application/port-owned hook requires an explicit owner implementation

  <details>
  <summary>Details from the library documentation</summary>

  Apps implement this function when using SDL_MAIN_USE_CALLBACKS. If using a
  standard "main" function, you should not supply this.

  This function is called once by SDL before terminating the program.

  This function will be called in all cases, even if SDL_AppInit requests
  termination at startup.

  This function should not go into an infinite mainloop; it should
  deinitialize any resources necessary, perform whatever shutdown activities,
  and return.

  You do not need to call SDL_Quit() in this function, as SDL will call it
  after this function returns and before the process terminates, but it is
  safe to do so.

  The `appstate` parameter is an optional pointer provided by the app during
  SDL_AppInit(). If the app never provided a pointer, this will be NULL. This
  function call is the last time this pointer will be provided, so any
  resources to it should be cleaned up here.

  This function is called by SDL on the main thread.

  This function runs once at shutdown.

  threadsafety: SDL_AppEvent() may get called concurrently with this function
  if other threads that push events are still active.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AppInit

  </details>

  Source: [load-bitmaps.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fexamples%2Fasyncio%2F01-load-bitmaps%2Fload-bitmaps.c&lang=en#line-113) · [SDL_main.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-447) · [LMX description: platform_extra_sdl3.lmx:4663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4663)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ebd2fb37871bcc9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AppQuit](https://wiki.libsdl.org/SDL3/SDL_AppQuit) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\EnterAppMainCallbacks`](../../docs/core_catalog/bindings/os.lm2#L7430)

  An entry point for SDL's use in SDL_MAIN_USE_CALLBACKS.

  **Result:** standard Unix main return value.

  **Call shape [`SDL_EnterAppMainCallbacks`](../../docs/core_catalog/bindings/os.lm2#L7430):**

  ```lm2
  os\sdl\EnterAppMainCallbacks(input_argc input_argv input_appinit input_appiter input_appevent input_appquit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Generally, you should not call this function directly. This only exists to
  hand off work into SDL as soon as possible, where it has a lot more control
  and functionality available, and make the inline code in SDL_main.h as
  small as possible.

  Not all platforms use this, it's actual use is hidden in a magic
  header-only library, and you should not call this directly unless you
  _really_ know what you're doing.

  threadsafety: It is not safe to call this anywhere except as the only
  function call in SDL_main.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [emscripten/SDL_sysmain_callbacks.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Femscripten%2FSDL_sysmain_callbacks.c&lang=en#line-89) · [generic/SDL_sysmain_callbacks.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fgeneric%2FSDL_sysmain_callbacks.c&lang=en#line-54) · [ngage/SDL_sysmain_callbacks.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fngage%2FSDL_sysmain_callbacks.c&lang=en#line-25)

  Source: [SDL_main.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-584) · [LMX adapter: os.lm2:7413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7413) · [SDL_main.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-609) · [LMX adapter: os.lm2:7413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7413)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2a983008b88633a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EnterAppMainCallbacks](https://wiki.libsdl.org/SDL3/SDL_EnterAppMainCallbacks) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\IsMainThread`](../../docs/core_catalog/bindings/os.lm2#L7827)

  Return whether this is the main thread.

  **Result:** true if this thread is the main thread, or false otherwise.

  **Call shape [`SDL_IsMainThread`](../../docs/core_catalog/bindings/os.lm2#L7827):**

  ```lm2
  os\sdl\IsMainThread()
  ```

  <a id="worked-capi_d101cc35c238a113"></a>
  **LMX example · `SDL_IsMainThread`**

  Before a window operation, check whether the caller runs on SDL’s main thread.

  ```lm2
  OnMainThread:
      return: native_bool
      run:
          return: os\sdl\IsMainThread()
  ```

  If the result is false, send the window work to the main thread.

  <details>
  <summary>Details from the library documentation</summary>

  On Apple platforms, the main thread is the thread that runs your program's
  main() entry point. On other platforms, the main thread is the one that
  calls SDL_Init(SDL_INIT_VIDEO), which should usually be the one that runs
  your program's main() entry point. If you are using the main callbacks,
  SDL_AppInit(), SDL_AppIterate(), and SDL_AppQuit() are all called on the
  main thread.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RunOnMainThread

  </details>

  **C implementation:** [SDL.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-272)

  Source: [SDL_init.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-312) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_init.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-330) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d101cc35c238a113).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IsMainThread](https://wiki.libsdl.org/SDL3/SDL_IsMainThread) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\RegisterApp`](../../docs/core_catalog/bindings/os.lm2#L7313)

  Register a win32 window class for SDL's use.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RegisterApp`](../../docs/core_catalog/bindings/os.lm2#L7313):**

  ```lm2
  os\sdl\RegisterApp(input_name input_style input_hInst)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called to set the application window class at startup. It is
  safe to call this multiple times, as long as every call is eventually
  paired with a call to SDL_UnregisterApp, but a second registration attempt
  while a previous registration is still active will be ignored, other than
  to increment a counter.

  Most applications do not need to, and should not, call this directly; SDL
  will call it when initializing the video subsystem.

  If `name` is NULL, SDL currently uses `(CS_BYTEALIGNCLIENT | CS_OWNDC)` for
  the style, regardless of what is specified here.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-76) · [SDL_video_unsupported.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=en#line-29) · [SDL_windowsevents.c:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsevents.c&lang=en#line-2807)

  Source: [SDL_main.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-614) · [LMX adapter: os.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7300) · [SDL_main.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-641) · [LMX adapter: os.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7300)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2c3d41a0b2497a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RegisterApp](https://wiki.libsdl.org/SDL3/SDL_RegisterApp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\RunApp`](../../docs/core_catalog/bindings/os.lm2#L7454)

  Initializes and launches an SDL application, by doing platform-specific initialization before calling your mainFunction and cleanups after it returns, if that is needed for a specific platform, otherwise it just calls mainFunction.

  **Result:** the return value from mainFunction: 0 on success, otherwise
  failure; SDL_GetError() might have more information on the
  failure.

  **Call shape [`SDL_RunApp`](../../docs/core_catalog/bindings/os.lm2#L7454):**

  ```lm2
  os\sdl\RunApp(input_argc input_argv input_mainFunction input_reserved)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can use this if you want to use your own main() implementation without
  using SDL_main (like when using SDL_MAIN_HANDLED). When using this, you do
  *not* need SDL_SetMainReady().

  If `argv` is NULL, SDL will provide command line arguments, either by
  querying the OS for them if possible, or supplying a filler array if not.

  Win32-specific SDL_RunApp(), which does most of the SDL_main work,
  based on SDL_windows_main.c, placed in the public domain by Sam Lantinga  4/13/98

  threadsafety: Generally this is called once, near startup, from the
  process's initial thread.

  since: This function is available since SDL 3.2.0.

  </details>

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [SDL_runapp.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2FSDL_runapp.c&lang=en#line-34)
  - [emscripten/SDL_sysmain_runapp.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Femscripten%2FSDL_sysmain_runapp.c&lang=en#line-36)
  - [n3ds/SDL_sysmain_runapp.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fn3ds%2FSDL_sysmain_runapp.c&lang=en#line-30)
  - [ps2/SDL_sysmain_runapp.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fps2%2FSDL_sysmain_runapp.c&lang=en#line-69)
  - [psp/SDL_sysmain_runapp.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fpsp%2FSDL_sysmain_runapp.c&lang=en#line-73)
  - [windows/SDL_sysmain_runapp.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fwindows%2FSDL_sysmain_runapp.c&lang=en#line-31)

  </details>

  Source: [SDL_sysmain_runapp.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmain%2Fwindows%2FSDL_sysmain_runapp.c&lang=en#line-28) · [SDL_main.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-551) · [LMX adapter: os.lm2:7435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7435)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58b8860345fb186f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RunApp](https://wiki.libsdl.org/SDL3/SDL_RunApp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\RunOnMainThread`](../../docs/core_catalog/bindings/os.lm2#L7181)

  Call a function on the main thread during event processing.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RunOnMainThread`](../../docs/core_catalog/bindings/os.lm2#L7181):**

  ```lm2
  os\sdl\RunOnMainThread(input_callback input_userdata input_wait_complete)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If this is called on the main thread, the callback is executed immediately.
  If this is called on another thread, this callback is queued for execution
  on the main thread during event processing.

  Be careful of deadlocks when using this functionality. You should not have
  the main thread wait for the current thread while this function is being
  called with `wait_complete` true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_IsMainThread

  </details>

  **C implementation:** [SDL_events.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1405)

  Source: [SDL_init.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-343) · [LMX adapter: os.lm2:7170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7170) · [SDL_init.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-367) · [LMX adapter: os.lm2:7170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7170)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_47a3c881b263302a).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RunOnMainThread](https://wiki.libsdl.org/SDL3/SDL_RunOnMainThread) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetMainReady`](../../docs/core_catalog/bindings/os.lm2#L7968)

  Circumvent failure of SDL_Init() when not using SDL_main() as an entry point.

  **Call shape [`SDL_SetMainReady`](../../docs/core_catalog/bindings/os.lm2#L7968):**

  ```lm2
  os\sdl\SetMainReady()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is defined in SDL_main.h, along with the preprocessor rule to
  redefine main() as SDL_main(). Thus to ensure that your main() function
  will not be changed it is necessary to define SDL_MAIN_HANDLED before
  including SDL.h.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Init

  </details>

  **C implementation:** [SDL.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-263)

  Source: [SDL_main.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-534) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_main.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-549) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3e399e4afaaea0e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetMainReady](https://wiki.libsdl.org/SDL3/SDL_SetMainReady) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\UnregisterApp`](../../docs/core_catalog/bindings/os.lm2#L7974)

  Deregister the win32 window class from an SDL_RegisterApp call.

  **Call shape [`SDL_UnregisterApp`](../../docs/core_catalog/bindings/os.lm2#L7974):**

  ```lm2
  os\sdl\UnregisterApp()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called to undo the effects of SDL_RegisterApp.

  Most applications do not need to, and should not, call this directly; SDL
  will call it when deinitializing the video subsystem.

  It is safe to call this multiple times, as long as every call is eventually
  paired with a prior call to SDL_RegisterApp. The window class will only be
  deregistered when the registration counter in SDL_RegisterApp decrements to
  zero through calls to this function.

  Unregisters the windowclass registered in SDL_RegisterApp above.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-91) · [SDL_video_unsupported.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=en#line-37) · [SDL_windowsevents.c:2863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsevents.c&lang=en#line-2863)

  Source: [SDL_windowsevents.c:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsevents.c&lang=en#line-2862) · [SDL_main.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-643) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39150ed3c0075b9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UnregisterApp](https://wiki.libsdl.org/SDL3/SDL_UnregisterApp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\main`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_293475c79c20503d)

  An app-supplied function for program entry.

  **Result:** an ANSI-C main return code; generally 0 is considered successful
  program completion, and small non-zero values are considered
  errors.

  **Call form `SDL_main`:** application/port-owned hook requires an explicit owner implementation

  <details>
  <summary>Details from the library documentation</summary>

  Apps do not directly create this function; they should create a standard
  ANSI-C `main` function instead. If SDL needs to insert some startup code
  before `main` runs, or the platform doesn't actually _use_ a function
  called "main", SDL will do some macro magic to redefine `main` to
  `SDL_main` and provide its own `main`.

  Apps should include `SDL_main.h` in the same file as their `main` function,
  and they should not use that symbol for anything else in that file, as it
  might get redefined.

  This function is only provided by the app if it isn't using
  SDL_MAIN_USE_CALLBACKS.

  Program startup is a surprisingly complex topic. Please see
  [README-main-functions](README-main-functions), (or
  docs/README-main-functions.md in the source tree) for a more detailed
  explanation.

  threadsafety: This is the program entry point.

  since: This function is available since SDL 3.2.0.

  </details>

  **Implementation in header:** [SDL_main_impl.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main_impl.h&lang=en#line-55) · [LMX description: platform_extra_sdl3.lmx:6297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6297)

  Source: [SDL_main.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-501) · [LMX description: platform_extra_sdl3.lmx:6297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6297) · [SDL_main.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-532) · [LMX description: platform_extra_sdl3.lmx:6297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6297)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_293475c79c20503d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_main](https://wiki.libsdl.org/SDL3/SDL_main) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Environment and application properties

Named parameters store environment values, settings and application properties.

| Arguments | Purpose and use |
| --- | --- |
| `env`, `populated` | An SDL environment holds variables; populated selects copying the current process environment on creation. |
| `name`, `envvar`, `value`, `overwrite` | A name selects a variable; a setter stores value, and overwrite permits replacement. APR env_get writes the found value through output value. |
| `pool` | The APR pool owns a returned string-value copy. |

- [`os\CreateEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7579)

  Create a set of environment variables

  **Result:** a pointer to the new environment or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7579):**

  ```lm2
  os\sdl\CreateEnvironment(input_populated)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: If `populated` is false, it is safe to call this function
  from any thread, otherwise it is safe if no other threads are
  calling setenv() or unsetenv()

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetEnvironmentVariable
  sa: SDL_GetEnvironmentVariables
  sa: SDL_SetEnvironmentVariable
  sa: SDL_UnsetEnvironmentVariable
  sa: SDL_DestroyEnvironment

  </details>

  **C implementation:** [SDL_getenv.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-89)

  Source: [SDL_stdinc.h:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1675) · [LMX adapter: os.lm2:7572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7572) · [SDL_stdinc.h:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1695) · [LMX adapter: os.lm2:7572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7572)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49e2d8e9e0cf1f7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateEnvironment](https://wiki.libsdl.org/SDL3/SDL_CreateEnvironment) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\DestroyEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7997)

  Destroy a set of environment variables.

  **Call shape [`SDL_DestroyEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7997):**

  ```lm2
  os\sdl\DestroyEnvironment(input_env)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread, as long as
  the environment is no longer in use.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateEnvironment

  </details>

  **C implementation:** [SDL_getenv.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-318)

  Source: [SDL_stdinc.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1783) · [LMX adapter: os.lm2:7992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7992) · [SDL_stdinc.h:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1795) · [LMX adapter: os.lm2:7992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7992)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b176b03917fb8f2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyEnvironment](https://wiki.libsdl.org/SDL3/SDL_DestroyEnvironment) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7878)

  Get the process environment.

  **Result:** a pointer to the environment for the process or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GetEnvironment`](../../docs/core_catalog/bindings/os.lm2#L7878):**

  ```lm2
  os\sdl\GetEnvironment()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is initialized at application start and is not affected by setenv()
  and unsetenv() calls after that point. Use SDL_SetEnvironmentVariable() and
  SDL_UnsetEnvironmentVariable() if you want to modify this environment, or
  SDL_setenv_unsafe() or SDL_unsetenv_unsafe() if you want changes to persist
  in the C runtime environment after SDL_Quit().

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetEnvironmentVariable
  sa: SDL_GetEnvironmentVariables
  sa: SDL_SetEnvironmentVariable
  sa: SDL_UnsetEnvironmentVariable

  </details>

  **C implementation:** [SDL_getenv.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-66)

  Source: [SDL_stdinc.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1652) · [LMX adapter: os.lm2:7870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7870) · [SDL_stdinc.h:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1673) · [LMX adapter: os.lm2:7870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7870)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0dd8ca0d8e317684).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetEnvironment](https://wiki.libsdl.org/SDL3/SDL_GetEnvironment) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7468)

  Get the value of a variable in the environment.

  **Result:** a pointer to the value of the variable or NULL if it can't be
  found.

  **Call shape [`SDL_GetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7468):**

  ```lm2
  os\sdl\GetEnvironmentVariable(input_env input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetEnvironment
  sa: SDL_CreateEnvironment
  sa: SDL_GetEnvironmentVariables
  sa: SDL_SetEnvironmentVariable
  sa: SDL_UnsetEnvironmentVariable

  </details>

  **C implementation:** [SDL_getenv.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-155)

  Source: [SDL_stdinc.h:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1697) · [LMX adapter: os.lm2:7459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7459) · [SDL_stdinc.h:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1715) · [LMX adapter: os.lm2:7459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7459)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ac6eab9fd1974fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetEnvironmentVariable](https://wiki.libsdl.org/SDL3/SDL_GetEnvironmentVariable) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetEnvironmentVariables`](../../docs/core_catalog/bindings/os.lm2#L7988)

  Get all variables in the environment.

  **Result:** a NULL terminated array of pointers to environment variables in
  the form "variable=value" or NULL on failure; call SDL_GetError()
  for more information. This is a single allocation that should be
  freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetEnvironmentVariables`](../../docs/core_catalog/bindings/os.lm2#L7988):**

  ```lm2
  os\sdl\GetEnvironmentVariables(input_env)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetEnvironment
  sa: SDL_CreateEnvironment
  sa: SDL_GetEnvironmentVariables
  sa: SDL_SetEnvironmentVariable
  sa: SDL_UnsetEnvironmentVariable

  </details>

  **C implementation:** [SDL_getenv.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-221)

  Source: [SDL_stdinc.h:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1717) · [LMX adapter: os.lm2:7979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7979) · [SDL_stdinc.h:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1736) · [LMX adapter: os.lm2:7979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7979)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e2f2a62dfd4e5bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetEnvironmentVariables](https://wiki.libsdl.org/SDL3/SDL_GetEnvironmentVariables) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7500)

  Set the value of a variable in the environment.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7500):**

  ```lm2
  os\sdl\SetEnvironmentVariable(input_env input_name input_value input_overwrite)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetEnvironment
  sa: SDL_CreateEnvironment
  sa: SDL_GetEnvironmentVariable
  sa: SDL_GetEnvironmentVariables
  sa: SDL_UnsetEnvironmentVariable

  </details>

  **C implementation:** [SDL_getenv.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-252)

  Source: [SDL_stdinc.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1738) · [LMX adapter: os.lm2:7486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7486) · [SDL_stdinc.h:1760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1760) · [LMX adapter: os.lm2:7486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7486)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae736995ea2c6229).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetEnvironmentVariable](https://wiki.libsdl.org/SDL3/SDL_SetEnvironmentVariable) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\UnsetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7481)

  Clear a variable from the environment.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UnsetEnvironmentVariable`](../../docs/core_catalog/bindings/os.lm2#L7481):**

  ```lm2
  os\sdl\UnsetEnvironmentVariable(input_env input_name)
  ```

  <a id="worked-capi_2cd888fe531c9cf6"></a>
  **LMX example · `SDL_UnsetEnvironmentVariable`**

  Record the answer from `UnsetEnvironmentVariable` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\UnsetEnvironmentVariable(env name)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetEnvironment
  sa: SDL_CreateEnvironment
  sa: SDL_GetEnvironmentVariable
  sa: SDL_GetEnvironmentVariables
  sa: SDL_SetEnvironmentVariable
  sa: SDL_UnsetEnvironmentVariable

  </details>

  **C implementation:** [SDL_getenv.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-293)

  Source: [SDL_stdinc.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1762) · [LMX adapter: os.lm2:7472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7472) · [SDL_stdinc.h:1781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1781) · [LMX adapter: os.lm2:7472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7472)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2cd888fe531c9cf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UnsetEnvironmentVariable](https://wiki.libsdl.org/SDL3/SDL_UnsetEnvironmentVariable) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\getenv`](../../docs/core_catalog/bindings/os.lm2#L7052)

  Get the value of a variable in the environment.

  **Result:** a pointer to the value of the variable or NULL if it can't be
  found.

  **Call shape [`SDL_getenv`](../../docs/core_catalog/bindings/os.lm2#L7052):**

  ```lm2
  os\sdl\getenv(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The name of the variable is case sensitive on all platforms.

  This function uses SDL's cached copy of the environment and is thread-safe.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_getenv.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-620)

  Source: [SDL_stdinc.h:1797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1797) · [LMX adapter: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7030) · [SDL_stdinc.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1812) · [LMX adapter: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da1d10744d2ccfef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_getenv](https://wiki.libsdl.org/SDL3/SDL_getenv) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\getenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7059)

  Get the value of a variable in the environment.

  **Result:** a pointer to the value of the variable or NULL if it can't be
  found.

  **Call shape [`SDL_getenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7059):**

  ```lm2
  os\sdl\getenv_unsafe(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function bypasses SDL's cached copy of the environment and is not
  thread-safe.

  On some platforms, this may make case-insensitive matches, while other
  platforms are case-sensitive. It is best to be precise with strings used
  for queries through this interface. SDL_getenv is always case-sensitive,
  however.

  threadsafety: This function is not thread safe, consider using SDL_getenv()
  instead.

  since: This function is available since SDL 3.2.0.

  sa: SDL_getenv

  </details>

  **C implementation — source variants:** [SDL_getenv.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-544) · [SDL_getenv.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-559) · [SDL_getenv.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-596)

  Source: [SDL_stdinc.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1814) · [LMX adapter: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7030) · [SDL_stdinc.h:1836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1836) · [LMX adapter: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f72c3a1b39c910a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_getenv_unsafe](https://wiki.libsdl.org/SDL3/SDL_getenv_unsafe) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\setenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7346)

  Set the value of a variable in the environment.

  **Result:** 0 on success, -1 on error.

  **Call shape [`SDL_setenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7346):**

  ```lm2
  os\sdl\setenv_unsafe(input_name input_value input_overwrite)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function is not thread safe, consider using
  SDL_SetEnvironmentVariable() instead.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetEnvironmentVariable

  </details>

  **C implementation — source variants:** [SDL_getenv.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-333) · [SDL_getenv.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-348) · [SDL_getenv.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-376) · [SDL_getenv.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-399)

  Source: [SDL_stdinc.h:1838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1838) · [LMX adapter: os.lm2:7334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7334) · [SDL_stdinc.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1854) · [LMX adapter: os.lm2:7334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7334)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5793bd5f4d36ffd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_setenv_unsafe](https://wiki.libsdl.org/SDL3/SDL_setenv_unsafe) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\unsetenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7070)

  Clear a variable from the environment.

  **Result:** 0 on success, -1 on error.

  **Call shape [`SDL_unsetenv_unsafe`](../../docs/core_catalog/bindings/os.lm2#L7070):**

  ```lm2
  os\sdl\unsetenv_unsafe(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  We have a real environment table, but no unsetenv? Fake it w/ putenv.

  threadsafety: This function is not thread safe, consider using
  SDL_UnsetEnvironmentVariable() instead.

  since: This function is available since SDL 3.2.0.

  sa: SDL_UnsetEnvironmentVariable

  </details>

  **C implementation — source variants:** [SDL_getenv.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-466) · [SDL_getenv.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-481) · [SDL_getenv.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-497) · [SDL_getenv.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-514)

  Source: [SDL_getenv.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_getenv.c&lang=en#line-479) · [SDL_stdinc.h:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1856) · [LMX adapter: os.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7063)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6dfc0e14e44717b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_unsetenv_unsafe](https://wiki.libsdl.org/SDL3/SDL_unsetenv_unsafe) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\env_delete`](../../docs/core_catalog/bindings/os.lm2#L486)

  Delete a variable from the environment

  **Call shape [`apr_env_delete`](../../docs/core_catalog/bindings/os.lm2#L486):**

  ```lm2
  os\apr\env_delete(input_envvar input_pool)
  ```

  **C implementation — source variants:** [unix/env.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fenv.c&lang=en#line-71) · [win32/env.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fenv.c&lang=en#line-163)

  Source: [apr_env.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=en#line-54) · [LMX adapter: os.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-478) · [apr_env.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=en#line-59) · [LMX adapter: os.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-478)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_07eebfbbe25f6baf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\env_get`](../../docs/core_catalog/bindings/os.lm2#L1383)

  Get the value of an environment variable

  **Call shape [`apr_env_get`](../../docs/core_catalog/bindings/os.lm2#L1383):**

  ```lm2
  os\apr\env_get(input_value input_envvar input_pool)
  ```

  **C implementation — source variants:** [unix/env.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fenv.c&lang=en#line-31) · [win32/env.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fenv.c&lang=en#line-45)

  Source: [apr_env.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=en#line-36) · [LMX adapter: os.lm2:1373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1373) · [apr_env.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=en#line-42) · [LMX adapter: os.lm2:1373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1373)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ba986ba3495420e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\env_set`](../../docs/core_catalog/bindings/os.lm2#L459)

  Set the value of an environment variable

  **Call shape [`apr_env_set`](../../docs/core_catalog/bindings/os.lm2#L459):**

  ```lm2
  os\apr\env_set(input_envvar input_value input_pool)
  ```

  **C implementation — source variants:** [unix/env.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fenv.c&lang=en#line-49) · [win32/env.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fenv.c&lang=en#line-121)

  Source: [apr_env.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=en#line-45) · [LMX adapter: os.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-449) · [apr_env.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_env.h&lang=en#line-51) · [LMX adapter: os.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-449)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a171191e79501ac3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\set_env`](../../docs/core_catalog/bindings/os.lm2#L2101)

  **Call shape [`gb_set_env`](../../docs/core_catalog/bindings/os.lm2#L2101):**

  ```lm2
  os\gb\set_env(input_name input_value)
  ```

  **Implementation in header:** [gb.h:8984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8984) · [LMX adapter: os.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2095)

  Source: [gb.h:2150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2150) · [LMX adapter: os.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2095)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f56591458d7bf7d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2150 (gb: gb_set_env)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2150) · [LMX adapter: os.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2095)

- [`os\unset_env`](../../docs/core_catalog/bindings/os.lm2#L2091)

  **Call shape [`gb_unset_env`](../../docs/core_catalog/bindings/os.lm2#L2091):**

  ```lm2
  os\gb\unset_env(input_name)
  ```

  **Implementation in header:** [gb.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8993) · [LMX adapter: os.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2087)

  Source: [gb.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2151) · [LMX adapter: os.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2087)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2d35e76072c95fdd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2151 (gb: gb_unset_env)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2151) · [LMX adapter: os.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2087)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

There are no arguments: SDL_GDKSuspendComplete notifies the system that suspend preparation is complete; SDL_GetAndroidJNIEnv returns the current thread’s JNI environment.

- [`os\GDKSuspendComplete`](../../docs/core_catalog/bindings/os.lm2#L7896)

  Callback from the application to let the suspend continue.

  **Call shape [`SDL_GDKSuspendComplete`](../../docs/core_catalog/bindings/os.lm2#L7896):**

  ```lm2
  os\sdl\GDKSuspendComplete()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called from an event watch in response to an
  `SDL_EVENT_DID_ENTER_BACKGROUND` event.

  When using SDL_Render, your event watch should be added _after_ creating
  the `SDL_Renderer`; this allows the timing of the D3D12 command queue
  suspension to execute in the correct order.

  When using SDL_GPU, this should be called after calling SDL_GDKSuspendGPU.

  If you're writing your own D3D12 renderer, this should be called after
  calling `ID3D12CommandQueue::SuspendX`.

  This function is only needed for Xbox GDK support; all other platforms will
  do nothing and set an "unsupported" error message.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddEventWatch

  </details>

  **C implementation:** [SDL_core_unsupported.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-54)

  Source: [SDL_main.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-664) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_main.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_main.h&lang=en#line-688) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2291481e9710e35a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GDKSuspendComplete](https://wiki.libsdl.org/SDL3/SDL_GDKSuspendComplete) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidJNIEnv`](../../docs/core_catalog/bindings/os.lm2#L7867)

  Get the Android Java Native Interface Environment of the current thread.

  **Result:** a pointer to Java native interface object (JNIEnv) to which the
  current thread is attached, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetAndroidJNIEnv`](../../docs/core_catalog/bindings/os.lm2#L7867):**

  ```lm2
  os\sdl\GetAndroidJNIEnv()
  ```

  <a id="worked-capi_f213fa675fa533a2"></a>
  **LMX example · `SDL_GetAndroidJNIEnv`**

  Save the address returned by `GetAndroidJNIEnv` and check it before accessing the data.

  ```lm2
  @: address := os\sdl\GetAndroidJNIEnv()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  This is the JNIEnv one needs to access the Java virtual machine from native
  code, and is needed for many Android APIs to be usable from C.

  The prototype of the function in SDL's code actually declare a void* return
  type, even if the implementation returns a pointer to a JNIEnv. The
  rationale being that the SDL headers can avoid including jni.h.

  ///////////////////////////////////////////////////////////////////////////

  Functions exposed to SDL applications in SDL_system.h
  ///////////////////////////////////////////////////////////////////////////

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAndroidActivity

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-135) · [SDL_android.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-2822)

  Source: [SDL_android.c:2815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-2815) · [SDL_system.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-306) · [LMX adapter: os.lm2:7851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7851)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f213fa675fa533a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAndroidJNIEnv](https://wiki.libsdl.org/SDL3/SDL_GetAndroidJNIEnv) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Process creation and completion

Start a process with arguments and an environment; separate methods access its streams and wait for completion.

| Arguments | Purpose and use |
| --- | --- |
| `ospmutex`, `pmutex`, `mech`, `cont`, `register_cleanup` | APR converts native and APR process-mutex forms; mech selects the mechanism, cont the pool, and register_cleanup cleanup registration. |
| `dll`, `proc_name` | A GB DLL handle and exported-function name; the result is the found function’s address. |

- [`os\os_proc_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L599)

  Convert the proc mutex from apr type to os specific type

  **Call shape [`apr_os_proc_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L599):**

  ```lm2
  os\apr\os_proc_mutex_get(input_ospmutex input_pmutex)
  ```

  <a id="worked-capi_f73beff92e8eee36"></a>
  **LMX example · `apr_os_proc_mutex_get`**

  Call `os_proc_mutex_get` once and compare the status with the one expected for this case.

  ```lm2
  os\apr\apr_status_t: observed := os\apr\os_proc_mutex_get(ospmutex pmutex)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-202)
  - [netware/proc_mutex.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-147)
  - [os2/proc_mutex.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-248)
  - [unix/proc_mutex.c:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1653)
  - [win32/proc_mutex.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-261)

  </details>

  Source: [apr_portable.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-250) · [LMX adapter: os.lm2:591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-591) · [apr_portable.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-255) · [LMX adapter: os.lm2:591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-591)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f73beff92e8eee36).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_proc_mutex_get_ex`](../../docs/core_catalog/bindings/os.lm2#L615)

  Convert the proc mutex from apr type to os specific type, also providing the mechanism used by the apr mutex. Allows for disambiguation for platforms with multiple mechanisms available.

  **Call shape [`apr_os_proc_mutex_get_ex`](../../docs/core_catalog/bindings/os.lm2#L615):**

  ```lm2
  os\apr\os_proc_mutex_get_ex(input_ospmutex input_pmutex input_mech)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-190)
  - [netware/proc_mutex.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-128)
  - [os2/proc_mutex.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-237)
  - [unix/proc_mutex.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1642)
  - [win32/proc_mutex.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-250)

  </details>

  Source: [apr_portable.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-258) · [LMX adapter: os.lm2:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-604) · [apr_portable.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-267) · [LMX adapter: os.lm2:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_103e1f21caace1ff).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_proc_mutex_put`](../../docs/core_catalog/bindings/os.lm2#L1228)

  Convert the proc mutex from os specific type to apr type

  **Call shape [`apr_os_proc_mutex_put`](../../docs/core_catalog/bindings/os.lm2#L1228):**

  ```lm2
  os\apr\os_proc_mutex_put(input_pmutex input_ospmutex input_cont)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-235)
  - [netware/proc_mutex.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-187)
  - [os2/proc_mutex.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-282)
  - [unix/proc_mutex.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1690)
  - [win32/proc_mutex.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-294)

  </details>

  Source: [apr_portable.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-431) · [LMX adapter: os.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1218) · [apr_portable.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-437) · [LMX adapter: os.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1218)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_380e841a4697e681).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_proc_mutex_put_ex`](../../docs/core_catalog/bindings/os.lm2#L1213)

  Convert the proc mutex from os specific type to apr type, using the specified mechanism. Allows for disambiguation for platforms with multiple mechanisms available.

  **Call shape [`apr_os_proc_mutex_put_ex`](../../docs/core_catalog/bindings/os.lm2#L1213):**

  ```lm2
  os\apr\os_proc_mutex_put_ex(input_pmutex input_ospmutex input_mech input_register_cleanup input_cont)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/proc_mutex.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fbeos%2Fproc_mutex.c&lang=en#line-208)
  - [netware/proc_mutex.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fnetware%2Fproc_mutex.c&lang=en#line-153)
  - [os2/proc_mutex.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fos2%2Fproc_mutex.c&lang=en#line-254)
  - [unix/proc_mutex.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fproc_mutex.c&lang=en#line-1659)
  - [win32/proc_mutex.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Fwin32%2Fproc_mutex.c&lang=en#line-267)

  </details>

  Source: [apr_portable.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-441) · [LMX adapter: os.lm2:1197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1197) · [apr_portable.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-453) · [LMX adapter: os.lm2:1197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1197)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_daf00ada496a008e).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\dll_proc_address`](../../docs/core_catalog/bindings/os.lm2#L2437)

  **Call shape [`gb_dll_proc_address`](../../docs/core_catalog/bindings/os.lm2#L2437):**

  ```lm2
  os\gb\dll_proc_address(input_dll input_proc_name)
  ```

  **Implementation in header — source variants:** [gb.h:8661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8661) · [LMX adapter: os.lm2:2430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2430) · [gb.h:8671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8671) · [LMX adapter: os.lm2:2430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2430)

  Source: [gb.h:2109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2109) · [LMX adapter: os.lm2:2430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2430)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b34e3a65d224ff34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2109 (gb: gb_dll_proc_address)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2109) · [LMX adapter: os.lm2:2430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2430)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

`code` is the process exit code passed to gb_exit.

- [`os\exit`](../../docs/core_catalog/bindings/os.lm2#L2972)

  **Call shape [`gb_exit`](../../docs/core_catalog/bindings/os.lm2#L2972):**

  ```lm2
  os\gb\exit(input_code)
  ```

  <a id="worked-capi_67bdb86ff98eddd6"></a>
  **LMX example · `gb_exit`**

  Count calls to `exit` while processing the next item.

  ```lm2
  if: hasItem
      os\gb\exit(code)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header — source variants:** [gb.h:8971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8971) · [LMX adapter: os.lm2:2968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2968) · [gb.h:8973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8973) · [LMX adapter: os.lm2:2968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2968)

  Source: [gb.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2148) · [LMX adapter: os.lm2:2968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2968)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_67bdb86ff98eddd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2148 (gb: gb_exit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2148) · [LMX adapter: os.lm2:2968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2968)

<a id="purpose-libraries"></a>
## Dynamic modules

Load a module, locate a named symbol and keep the module loaded while using the returned address.

| Arguments | Purpose and use |
| --- | --- |
| `handle`, `name`, `sofile`, `path`, `ctx`, `pool` | Load opens a dynamic module by path; symbol lookup takes a handle and export name. Pool/ctx owns an APR module. |
| `dso`, `res_handle`, `ressym`, `symname`, `aprdso`, `thedso` | Outputs receive a module/symbol; get/put converts between APR DSO and native handles. |
| `buf`, `bufsize` | Dso_error writes error text into a buffer of the specified byte capacity. |

- [`os\LoadFunction`](../../docs/core_catalog/bindings/os.lm2#L7540)

  Look up the address of the named function in a shared object.

  **Result:** a pointer to the function or NULL on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_LoadFunction`](../../docs/core_catalog/bindings/os.lm2#L7540):**

  ```lm2
  os\sdl\LoadFunction(input_handle input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function pointer is no longer valid after calling SDL_UnloadObject().

  This function can only look up C function names. Other languages may have
  name mangling and intrinsic language support that varies from compiler to
  compiler.

  Make sure you declare your function pointers with the same calling
  convention as the actual library function. Your code will crash
  mysteriously if you do not do this.

  If the requested function doesn't exist, NULL is returned.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LoadObject

  </details>

  **C implementation — source variants:** [dlopen/SDL_sysloadso.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdlopen%2FSDL_sysloadso.c&lang=en#line-55) · [dummy/SDL_sysloadso.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdummy%2FSDL_sysloadso.c&lang=en#line-34) · [windows/SDL_sysloadso.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fwindows%2FSDL_sysloadso.c&lang=en#line-50)

  Source: [SDL_loadso.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_loadso.h&lang=en#line-95) · [LMX adapter: os.lm2:7531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7531) · [SDL_loadso.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_loadso.h&lang=en#line-121) · [LMX adapter: os.lm2:7531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7531)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aee954a28fa03a60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadFunction](https://wiki.libsdl.org/SDL3/SDL_LoadFunction) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LoadObject`](../../docs/core_catalog/bindings/os.lm2#L7111)

  Dynamically load a shared object.

  **Result:** an opaque pointer to the object handle or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_LoadObject`](../../docs/core_catalog/bindings/os.lm2#L7111):**

  ```lm2
  os\sdl\LoadObject(input_sofile)
  ```

  <a id="worked-capi_ab0e88c4c9760931"></a>
  **LMX example · `SDL_LoadObject`**

  Save the address returned by `LoadObject` and check it before accessing the data.

  ```lm2
  @os\sdl\SDL_SharedObject: address := os\sdl\LoadObject(sofile)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  System dependent library loading routines

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LoadFunction
  sa: SDL_UnloadObject

  </details>

  **C implementation — source variants:** [dlopen/SDL_sysloadso.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdlopen%2FSDL_sysloadso.c&lang=en#line-35) · [dummy/SDL_sysloadso.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdummy%2FSDL_sysloadso.c&lang=en#line-28) · [windows/SDL_sysloadso.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fwindows%2FSDL_sysloadso.c&lang=en#line-30)

  Source: [SDL_sysloadso.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdlopen%2FSDL_sysloadso.c&lang=en#line-26) · [SDL_loadso.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_loadso.h&lang=en#line-79) · [LMX adapter: os.lm2:7104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab0e88c4c9760931).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadObject](https://wiki.libsdl.org/SDL3/SDL_LoadObject) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\UnloadObject`](../../docs/core_catalog/bindings/os.lm2#L8007)

  Unload a shared object from memory.

  **Call shape [`SDL_UnloadObject`](../../docs/core_catalog/bindings/os.lm2#L8007):**

  ```lm2
  os\sdl\UnloadObject(input_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that any pointers from this object looked up through
  SDL_LoadFunction() will no longer be valid.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LoadObject

  </details>

  **C implementation — source variants:** [dlopen/SDL_sysloadso.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdlopen%2FSDL_sysloadso.c&lang=en#line-75) · [dummy/SDL_sysloadso.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fdummy%2FSDL_sysloadso.c&lang=en#line-40) · [windows/SDL_sysloadso.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Floadso%2Fwindows%2FSDL_sysloadso.c&lang=en#line-61)

  Source: [SDL_loadso.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_loadso.h&lang=en#line-123) · [LMX adapter: os.lm2:8002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8002) · [SDL_loadso.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_loadso.h&lang=en#line-137) · [LMX adapter: os.lm2:8002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8002)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb453615a28982ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UnloadObject](https://wiki.libsdl.org/SDL3/SDL_UnloadObject) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\dso_error`](../../docs/core_catalog/bindings/os.lm2#L531)

  Report more information when a DSO function fails.

  **Call shape [`apr_dso_error`](../../docs/core_catalog/bindings/os.lm2#L531):**

  ```lm2
  os\apr\dso_error(input_dso input_buf input_bufsize)
  ```

  <details>
  <summary>C implementation — source variants (7)</summary>

  - [aix/dso.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=en#line-169)
  - [beos/dso.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=en#line-75)
  - [netware/dso.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=en#line-128)
  - [os2/dso.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=en#line-94)
  - [os390/dso.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=en#line-102)
  - [unix/dso.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=en#line-241)
  - [win32/dso.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=en#line-162)

  </details>

  Source: [apr_dso.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=en#line-78) · [LMX adapter: os.lm2:521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-521) · [apr_dso.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=en#line-84) · [LMX adapter: os.lm2:521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-521)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_67188f2b45dcc57e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\dso_load`](../../docs/core_catalog/bindings/os.lm2#L1088)

  Load a DSO library. We aught to provide an alternative to RTLD_GLOBAL, which is the only supported method of loading DSOs today.

  **Call shape [`apr_dso_load`](../../docs/core_catalog/bindings/os.lm2#L1088):**

  ```lm2
  os\apr\dso_load(input_res_handle input_path input_ctx)
  ```

  <details>
  <summary>C implementation — source variants (7)</summary>

  - [aix/dso.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=en#line-128)
  - [beos/dso.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=en#line-33)
  - [netware/dso.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=en#line-68)
  - [os2/dso.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=en#line-42)
  - [os390/dso.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=en#line-60)
  - [unix/dso.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=en#line-80)
  - [win32/dso.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=en#line-54)

  </details>

  Source: [apr_dso.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=en#line-51) · [LMX adapter: os.lm2:1077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1077) · [apr_dso.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=en#line-59) · [LMX adapter: os.lm2:1077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1077)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ff55f1bc0152a70c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\dso_sym`](../../docs/core_catalog/bindings/os.lm2#L516)

  Load a symbol from a DSO handle.

  **Call shape [`apr_dso_sym`](../../docs/core_catalog/bindings/os.lm2#L516):**

  ```lm2
  os\apr\dso_sym(input_ressym input_handle input_symname)
  ```

  <details>
  <summary>C implementation — source variants (7)</summary>

  - [aix/dso.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=en#line-154)
  - [beos/dso.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=en#line-58)
  - [netware/dso.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=en#line-106)
  - [os2/dso.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=en#line-73)
  - [os390/dso.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=en#line-83)
  - [unix/dso.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=en#line-172)
  - [win32/dso.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=en#line-134)

  </details>

  Source: [apr_dso.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=en#line-68) · [LMX adapter: os.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-506) · [apr_dso.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=en#line-74) · [LMX adapter: os.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-506)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_536eed7b2f3a1871).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\dso_unload`](../../docs/core_catalog/bindings/os.lm2#L1457)

  Close a DSO library.

  **Call shape [`apr_dso_unload`](../../docs/core_catalog/bindings/os.lm2#L1457):**

  ```lm2
  os\apr\dso_unload(input_handle)
  ```

  <details>
  <summary>C implementation — source variants (7)</summary>

  - [aix/dso.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=en#line-149)
  - [beos/dso.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=en#line-53)
  - [netware/dso.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=en#line-101)
  - [os2/dso.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=en#line-66)
  - [os390/dso.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=en#line-78)
  - [unix/dso.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=en#line-167)
  - [win32/dso.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=en#line-129)

  </details>

  Source: [apr_dso.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=en#line-62) · [LMX adapter: os.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1451) · [apr_dso.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_dso.h&lang=en#line-66) · [LMX adapter: os.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6bb665cf0f04d669).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_dso_handle_get`](../../docs/core_catalog/bindings/os.lm2#L559)

  convert the apr dso handle into an os specific one

  **Call shape [`apr_os_dso_handle_get`](../../docs/core_catalog/bindings/os.lm2#L559):**

  ```lm2
  os\apr\os_dso_handle_get(input_dso input_aprdso)
  ```

  <details>
  <summary>C implementation — source variants (7)</summary>

  - [aix/dso.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=en#line-110)
  - [beos/dso.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=en#line-91)
  - [netware/dso.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=en#line-34)
  - [os2/dso.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=en#line-125)
  - [os390/dso.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=en#line-35)
  - [unix/dso.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=en#line-51)
  - [win32/dso.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=en#line-35)

  </details>

  Source: [apr_portable.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-508) · [LMX adapter: os.lm2:551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-551) · [apr_portable.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-513) · [LMX adapter: os.lm2:551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-551)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a73adf254f0a530a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_dso_handle_put`](../../docs/core_catalog/bindings/os.lm2#L1072)

  convert the dso handle from os specific to apr

  **Call shape [`apr_os_dso_handle_put`](../../docs/core_catalog/bindings/os.lm2#L1072):**

  ```lm2
  os\apr\os_dso_handle_put(input_dso input_thedso input_pool)
  ```

  <details>
  <summary>C implementation — source variants (7)</summary>

  - [aix/dso.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Faix%2Fdso.c&lang=en#line-100)
  - [beos/dso.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fbeos%2Fdso.c&lang=en#line-81)
  - [netware/dso.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fnetware%2Fdso.c&lang=en#line-24)
  - [os2/dso.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos2%2Fdso.c&lang=en#line-111)
  - [os390/dso.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fos390%2Fdso.c&lang=en#line-25)
  - [unix/dso.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Funix%2Fdso.c&lang=en#line-41)
  - [win32/dso.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fdso%2Fwin32%2Fdso.c&lang=en#line-25)

  </details>

  Source: [apr_portable.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-498) · [LMX adapter: os.lm2:1062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1062) · [apr_portable.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-504) · [LMX adapter: os.lm2:1062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1062)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e5f269d6ae4657e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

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

- [`os\GetAndroidActivity`](../../docs/core_catalog/bindings/os.lm2#L7859)

  Retrieve the Java instance of the Android activity class.

  **Result:** the jobject representing the instance of the Activity class of the
  Android application, or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_GetAndroidActivity`](../../docs/core_catalog/bindings/os.lm2#L7859):**

  ```lm2
  os\sdl\GetAndroidActivity()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The prototype of the function in SDL's code actually declares a void*
  return type, even if the implementation returns a jobject. The rationale
  being that the SDL headers can avoid including jni.h.

  The jobject returned by the function is a local reference and must be
  released by the caller. See the PushLocalFrame() and PopLocalFrame() or
  DeleteLocalRef() functions of the Java native interface:

  https://docs.oracle.com/javase/1.5.0/docs/guide/jni/spec/functions.html

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAndroidJNIEnv

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-105) · [SDL_android.c:2827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-2827)

  Source: [SDL_system.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-328) · [LMX adapter: os.lm2:7851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7851) · [SDL_system.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-351) · [LMX adapter: os.lm2:7851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7851)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61c08d1b0022821a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAndroidActivity](https://wiki.libsdl.org/SDL3/SDL_GetAndroidActivity) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidCachePath`](../../docs/core_catalog/bindings/os.lm2#L7622)

  Get the path used for caching data for this Android application.

  **Result:** the path used for caches for this application on success or NULL
  on failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetAndroidCachePath`](../../docs/core_catalog/bindings/os.lm2#L7622):**

  ```lm2
  os\sdl\GetAndroidCachePath()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This path is unique to your application, but is public and can be written
  to by other applications.

  Your cache path is typically: `/data/data/your.app.package/cache/`.

  This is a C wrapper over `android.content.Context.getCacheDir()`:

  https://developer.android.com/reference/android/content/Context#getCacheDir()

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAndroidInternalStoragePath
  sa: SDL_GetAndroidExternalStoragePath

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-111) · [SDL_android.c:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-3058)

  Source: [SDL_system.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-502) · [LMX adapter: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7614) · [SDL_system.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-522) · [LMX adapter: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16df6890f201f682).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAndroidCachePath](https://wiki.libsdl.org/SDL3/SDL_GetAndroidCachePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidExternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7630)

  Get the path used for external storage for this Android application.

  **Result:** the path used for external storage for this application on success
  or NULL on failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetAndroidExternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7630):**

  ```lm2
  os\sdl\GetAndroidExternalStoragePath()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This path is unique to your application, but is public and can be written
  to by other applications.

  Your external storage path is typically:
  `/storage/sdcard0/Android/data/your.app.package/files`.

  This is a C wrapper over `android.content.Context.getExternalFilesDir()`:

  https://developer.android.com/reference/android/content/Context#getExternalFilesDir()

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAndroidExternalStorageState
  sa: SDL_GetAndroidInternalStoragePath
  sa: SDL_GetAndroidCachePath

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-118) · [SDL_android.c:3013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-3013)

  Source: [SDL_system.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-478) · [LMX adapter: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7614) · [SDL_system.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-500) · [LMX adapter: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56a1ce6be78b67ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAndroidExternalStoragePath](https://wiki.libsdl.org/SDL3/SDL_GetAndroidExternalStoragePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidExternalStorageState`](../../docs/core_catalog/bindings/os.lm2#L7611)

  Get the current state of external storage for this Android application.

  **Result:** the current state of external storage, or 0 if external storage is
  currently unavailable.

  **Call shape [`SDL_GetAndroidExternalStorageState`](../../docs/core_catalog/bindings/os.lm2#L7611):**

  ```lm2
  os\sdl\GetAndroidExternalStorageState()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The current state of external storage, a bitmask of these values:
  `SDL_ANDROID_EXTERNAL_STORAGE_READ`, `SDL_ANDROID_EXTERNAL_STORAGE_WRITE`.

  If external storage is currently unavailable, this will return 0.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAndroidExternalStoragePath

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-124) · [SDL_android.c:2973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-2973)

  Source: [SDL_system.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-461) · [LMX adapter: os.lm2:7604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7604) · [SDL_system.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-476) · [LMX adapter: os.lm2:7604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f94d0851df334f41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAndroidExternalStorageState](https://wiki.libsdl.org/SDL3/SDL_GetAndroidExternalStorageState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidInternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7637)

  Get the path used for internal storage for this Android application.

  **Result:** the path used for internal storage or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetAndroidInternalStoragePath`](../../docs/core_catalog/bindings/os.lm2#L7637):**

  ```lm2
  os\sdl\GetAndroidInternalStoragePath()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This path is unique to your application and cannot be written to by other
  applications.

  Your internal storage path is typically:
  `/data/data/your.app.package/files`.

  This is a C wrapper over `android.content.Context.getFilesDir()`:

  https://developer.android.com/reference/android/content/Context#getFilesDir()

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAndroidExternalStoragePath
  sa: SDL_GetAndroidCachePath

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-129) · [SDL_android.c:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-2919)

  Source: [SDL_system.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-438) · [LMX adapter: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7614) · [SDL_system.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-459) · [LMX adapter: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d605b5595ddb91a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAndroidInternalStoragePath](https://wiki.libsdl.org/SDL3/SDL_GetAndroidInternalStoragePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetAndroidSDKVersion`](../../docs/core_catalog/bindings/os.lm2#L7662)

  Query Android API level of the current device.

  **Result:** the Android API level.

  **Call shape [`SDL_GetAndroidSDKVersion`](../../docs/core_catalog/bindings/os.lm2#L7662):**

  ```lm2
  os\sdl\GetAndroidSDKVersion()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  - API level 35: Android 15 (VANILLA_ICE_CREAM)
  - API level 34: Android 14 (UPSIDE_DOWN_CAKE)
  - API level 33: Android 13 (TIRAMISU)
  - API level 32: Android 12L (S_V2)
  - API level 31: Android 12 (S)
  - API level 30: Android 11 (R)
  - API level 29: Android 10 (Q)
  - API level 28: Android 9 (P)
  - API level 27: Android 8.1 (O_MR1)
  - API level 26: Android 8.0 (O)
  - API level 25: Android 7.1 (N_MR1)
  - API level 24: Android 7.0 (N)
  - API level 23: Android 6.0 (M)
  - API level 22: Android 5.1 (LOLLIPOP_MR1)
  - API level 21: Android 5.0 (LOLLIPOP, L)
  - API level 20: Android 4.4W (KITKAT_WATCH)
  - API level 19: Android 4.4 (KITKAT)
  - API level 18: Android 4.3 (JELLY_BEAN_MR2)
  - API level 17: Android 4.2 (JELLY_BEAN_MR1)
  - API level 16: Android 4.1 (JELLY_BEAN)
  - API level 15: Android 4.0.3 (ICE_CREAM_SANDWICH_MR1)
  - API level 14: Android 4.0 (ICE_CREAM_SANDWICH)
  - API level 13: Android 3.2 (HONEYCOMB_MR2)
  - API level 12: Android 3.1 (HONEYCOMB_MR1)
  - API level 11: Android 3.0 (HONEYCOMB)
  - API level 10: Android 2.3.3 (GINGERBREAD_MR1)

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-166) · [SDL_android.c:2840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-2840)

  Source: [SDL_system.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-353) · [LMX adapter: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7655) · [SDL_system.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-389) · [LMX adapter: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e21c7bd64425c08b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAndroidSDKVersion](https://wiki.libsdl.org/SDL3/SDL_GetAndroidSDKVersion) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetCPUCacheLineSize`](../../docs/core_catalog/bindings/os.lm2#L7669)

  Determine the L1 cache line size of the CPU.

  **Result:** the L1 cache line size of the CPU, in bytes.

  **Call shape [`SDL_GetCPUCacheLineSize`](../../docs/core_catalog/bindings/os.lm2#L7669):**

  ```lm2
  os\sdl\GetCPUCacheLineSize()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is useful for determining multi-threaded structure padding or SIMD
  prefetch sizes.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_cpuinfo.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-862)

  Source: [SDL_cpuinfo.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-75) · [LMX adapter: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7655) · [SDL_cpuinfo.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-87) · [LMX adapter: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13df3323a48f3c3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCPUCacheLineSize](https://wiki.libsdl.org/SDL3/SDL_GetCPUCacheLineSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetDXGIOutputInfo`](../../docs/core_catalog/bindings/os.lm2#L7139)

  Get the DXGI Adapter and Output indices for the specified display.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetDXGIOutputInfo`](../../docs/core_catalog/bindings/os.lm2#L7139):**

  ```lm2
  os\sdl\GetDXGIOutputInfo(input_displayID input_adapterIndex input_outputIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The DXGI Adapter and Output indices can be passed to `EnumAdapters` and
  `EnumOutputs` respectively to get the objects required to create a DX10 or
  DX11 device and swap chain.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_video_unsupported.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=en#line-47) · [SDL_windowsvideo.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsvideo.c&lang=en#line-806)

  Source: [SDL_system.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-116) · [LMX adapter: os.lm2:7128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7128) · [SDL_system.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-131) · [LMX adapter: os.lm2:7128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_766ba448b566e769).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDXGIOutputInfo](https://wiki.libsdl.org/SDL3/SDL_GetDXGIOutputInfo) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetDirect3D9AdapterIndex`](../../docs/core_catalog/bindings/os.lm2#L6728)

  Get the D3D9 adapter index that matches the specified display.

  **Result:** the D3D9 adapter index on success or -1 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetDirect3D9AdapterIndex`](../../docs/core_catalog/bindings/os.lm2#L6728):**

  ```lm2
  os\sdl\GetDirect3D9AdapterIndex(input_displayID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned adapter index can be passed to `IDirect3D9::CreateDevice` and
  controls on which monitor a full screen application will appear.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_video_unsupported.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=en#line-55) · [SDL_video_unsupported.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=en#line-64) · [SDL_windowsvideo.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsvideo.c&lang=en#line-767)

  Source: [SDL_system.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-102) · [LMX adapter: os.lm2:6721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6721) · [SDL_system.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-114) · [LMX adapter: os.lm2:6721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6721)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7fee4d8f55ef52d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDirect3D9AdapterIndex](https://wiki.libsdl.org/SDL3/SDL_GetDirect3D9AdapterIndex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetGDKDefaultUser`](../../docs/core_catalog/bindings/os.lm2#L8031)

  Gets a reference to the default user handle for GDK.

  **Result:** true if success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetGDKDefaultUser`](../../docs/core_catalog/bindings/os.lm2#L8031):**

  ```lm2
  os\sdl\GetGDKDefaultUser(input_outUserHandle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is effectively a synchronous version of XUserAddAsync, which always
  prefers the default user and allows a sign-in UI.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_core_unsupported.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-59)

  Source: [SDL_system.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-817) · [LMX adapter: os.lm2:8024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8024) · [SDL_system.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-830) · [LMX adapter: os.lm2:8024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8024)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b3390127801f7d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGDKDefaultUser](https://wiki.libsdl.org/SDL3/SDL_GetGDKDefaultUser) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetGDKTaskQueue`](../../docs/core_catalog/bindings/os.lm2#L8019)

  Gets a reference to the global async task queue handle for GDK, initializing if needed.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetGDKTaskQueue`](../../docs/core_catalog/bindings/os.lm2#L8019):**

  ```lm2
  os\sdl\GetGDKTaskQueue(input_outTaskQueue)
  ```

  <a id="worked-capi_872e7e2f3583dcaf"></a>
  **LMX example · `SDL_GetGDKTaskQueue`**

  Record the answer from `GetGDKTaskQueue` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\GetGDKTaskQueue(outTaskQueue)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  Once you are done with the task queue, you should call
  XTaskQueueCloseHandle to reduce the reference count to avoid a resource
  leak.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video_unsupported.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=en#line-75)

  Source: [SDL_system.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-801) · [LMX adapter: os.lm2:8012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8012) · [SDL_system.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-815) · [LMX adapter: os.lm2:8012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8012)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_872e7e2f3583dcaf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGDKTaskQueue](https://wiki.libsdl.org/SDL3/SDL_GetGDKTaskQueue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetPowerInfo`](../../docs/core_catalog/bindings/os.lm2#L8048)

  Get the current power supply details.

  **Result:** the current battery state or `SDL_POWERSTATE_ERROR` on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GetPowerInfo`](../../docs/core_catalog/bindings/os.lm2#L8048):**

  ```lm2
  os\sdl\GetPowerInfo(input_seconds input_percent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You should never take a battery status as absolute truth. Batteries
  (especially failing batteries) are delicate hardware, and the values
  reported here are best estimates based on what that hardware reports. It's
  not uncommon for older batteries to lose stored power much faster than it
  reports, or completely drain when reporting it has 20 percent left, etc.

  Battery status can change at any time; if you are concerned with power
  state, you should call this function frequently, and perhaps ignore changes
  until they seem to be stable for a few seconds.

  It's possible a platform can only report battery percentage or time left
  but not both.

  On some platforms, retrieving power supply details might be expensive. If
  you want to display continuous status you could call this function every
  minute or so.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_power.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fpower%2FSDL_power.c&lang=en#line-84)

  Source: [SDL_power.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_power.h&lang=en#line-66) · [LMX adapter: os.lm2:8036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8036) · [SDL_power.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_power.h&lang=en#line-100) · [LMX adapter: os.lm2:8036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-8036)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4664260aa60f8771).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPowerInfo](https://wiki.libsdl.org/SDL3/SDL_GetPowerInfo) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetRevision`](../../docs/core_catalog/bindings/os.lm2#L7652)

  Get the code revision of the SDL library that is linked against your program.

  **Result:** an arbitrary string, uniquely identifying the exact revision of
  the SDL library in use.

  **Call shape [`SDL_GetRevision`](../../docs/core_catalog/bindings/os.lm2#L7652):**

  ```lm2
  os\sdl\GetRevision()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This value is the revision of the code you are linking against and may be
  different from the code you are compiling with, which is found in the
  constant SDL_REVISION if you explicitly include SDL_revision.h

  The revision is an arbitrary string (a hash value) uniquely identifying the
  exact revision of the SDL library in use, and is only useful in comparing
  against other revisions. It is NOT an incrementing number.

  If SDL wasn't built from a git repository with the appropriate tools, this
  will return an empty string.

  You shouldn't use this function for anything but logging it for debugging
  purposes. The string is not intended to be reliable in any way.

  Get the library source revision

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetVersion

  </details>

  **C implementation:** [SDL.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-755)

  Source: [SDL.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-754) · [SDL_version.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_version.h&lang=en#line-162) · [LMX adapter: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6a0b123543054c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRevision](https://wiki.libsdl.org/SDL3/SDL_GetRevision) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetSIMDAlignment`](../../docs/core_catalog/bindings/os.lm2#L7888)

  Report the alignment this system needs for SIMD allocations.

  **Result:** the alignment in bytes needed for available, known SIMD
  instructions.

  **Call shape [`SDL_GetSIMDAlignment`](../../docs/core_catalog/bindings/os.lm2#L7888):**

  ```lm2
  os\sdl\GetSIMDAlignment()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will return the minimum number of bytes to which a pointer must be
  aligned to be compatible with SIMD instructions on the current machine. For
  example, if the machine supports SSE only, it will return 16, but if it
  supports AVX-512F, it'll return 64 (etc). This only reports values for
  instruction sets SDL knows about, so if your SDL build doesn't have
  SDL_HasAVX512F(), then it might return 16 for the SSE support it sees and
  not 64 for the AVX-512 instructions that exist but SDL doesn't know about.
  Plan accordingly.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_aligned_alloc
  sa: SDL_aligned_free

  </details>

  **C implementation:** [SDL_cpuinfo.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1268)

  Source: [SDL_cpuinfo.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-323) · [LMX adapter: os.lm2:7881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7881) · [SDL_cpuinfo.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-345) · [LMX adapter: os.lm2:7881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7881)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_748e7ae9415dcbdb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSIMDAlignment](https://wiki.libsdl.org/SDL3/SDL_GetSIMDAlignment) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetSystemPageSize`](../../docs/core_catalog/bindings/os.lm2#L7684)

  Report the size of a page of memory.

  **Result:** the size of a single page of memory, in bytes, or 0 if SDL can't
  determine this information.

  **Call shape [`SDL_GetSystemPageSize`](../../docs/core_catalog/bindings/os.lm2#L7684):**

  ```lm2
  os\sdl\GetSystemPageSize()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Different platforms might have different memory page sizes. In current
  times, 4 kilobytes is not unusual, but newer systems are moving to larger
  page sizes, and esoteric platforms might have any unexpected size.

  Note that this function can return 0, which means SDL can't determine the
  page size on this platform. It will _not_ set an error string to be
  retrieved with SDL_GetError() in this case! In this case, defaulting to
  4096 is often a reasonable option.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_cpuinfo.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1212)

  Source: [SDL_cpuinfo.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-347) · [LMX adapter: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7655) · [SDL_cpuinfo.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-366) · [LMX adapter: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da41d10165d3f622).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSystemPageSize](https://wiki.libsdl.org/SDL3/SDL_GetSystemPageSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetSystemRAM`](../../docs/core_catalog/bindings/os.lm2#L7691)

  Get the amount of RAM configured in the system.

  **Result:** the amount of RAM configured in the system in MiB.

  **Call shape [`SDL_GetSystemRAM`](../../docs/core_catalog/bindings/os.lm2#L7691):**

  ```lm2
  os\sdl\GetSystemRAM()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_cpuinfo.c:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1127)

  Source: [SDL_cpuinfo.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-312) · [LMX adapter: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7655) · [SDL_cpuinfo.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-321) · [LMX adapter: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_622efd5d67b10966).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSystemRAM](https://wiki.libsdl.org/SDL3/SDL_GetSystemRAM) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetVersion`](../../docs/core_catalog/bindings/os.lm2#L7698)

  Get the version of SDL that is linked against your program.

  **Result:** the version of the linked library.

  **Call shape [`SDL_GetVersion`](../../docs/core_catalog/bindings/os.lm2#L7698):**

  ```lm2
  os\sdl\GetVersion()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you are linking to SDL dynamically, then it is possible that the current
  version will be different than the version you compiled against. This
  function returns the current version, while SDL_VERSION is the version you
  compiled with.

  This function may be called safely at any time, even before SDL_Init().

  Get the library version number

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRevision

  </details>

  **C implementation:** [SDL.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-749)

  Source: [SDL.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-748) · [SDL_version.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_version.h&lang=en#line-142) · [LMX adapter: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a394e04aaf5c17f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetVersion](https://wiki.libsdl.org/SDL3/SDL_GetVersion) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasARMSIMD`](../../docs/core_catalog/bindings/os.lm2#L7715)

  Determine whether the CPU has ARM SIMD (ARMv6) features.

  **Result:** true if the CPU has ARM SIMD features or false if not.

  **Call shape [`SDL_HasARMSIMD`](../../docs/core_catalog/bindings/os.lm2#L7715):**

  ```lm2
  os\sdl\HasARMSIMD()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is different from ARM NEON, which is a different instruction set.

  This always returns false on CPUs that aren't using ARM instruction sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasNEON

  </details>

  **C implementation:** [SDL_cpuinfo.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1105)

  Source: [SDL_cpuinfo.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-254) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-269) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8288bd332e40020).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasARMSIMD](https://wiki.libsdl.org/SDL3/SDL_HasARMSIMD) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasAVX`](../../docs/core_catalog/bindings/os.lm2#L7722)

  Determine whether the CPU has AVX features.

  **Result:** true if the CPU has AVX features or false if not.

  **Call shape [`SDL_HasAVX`](../../docs/core_catalog/bindings/os.lm2#L7722):**

  ```lm2
  os\sdl\HasAVX()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using Intel instruction sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasAVX2
  sa: SDL_HasAVX512F

  </details>

  **C implementation:** [SDL_cpuinfo.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1090)

  Source: [SDL_cpuinfo.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-206) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-220) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ce97b6961d18ee4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasAVX](https://wiki.libsdl.org/SDL3/SDL_HasAVX) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasAVX2`](../../docs/core_catalog/bindings/os.lm2#L7729)

  Determine whether the CPU has AVX2 features.

  **Result:** true if the CPU has AVX2 features or false if not.

  **Call shape [`SDL_HasAVX2`](../../docs/core_catalog/bindings/os.lm2#L7729):**

  ```lm2
  os\sdl\HasAVX2()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using Intel instruction sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasAVX
  sa: SDL_HasAVX512F

  </details>

  **C implementation:** [SDL_cpuinfo.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1095)

  Source: [SDL_cpuinfo.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-222) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-236) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4cd3c9c99491684).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasAVX2](https://wiki.libsdl.org/SDL3/SDL_HasAVX2) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasAVX512F`](../../docs/core_catalog/bindings/os.lm2#L7736)

  Determine whether the CPU has AVX-512F (foundation) features.

  **Result:** true if the CPU has AVX-512F features or false if not.

  **Call shape [`SDL_HasAVX512F`](../../docs/core_catalog/bindings/os.lm2#L7736):**

  ```lm2
  os\sdl\HasAVX512F()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using Intel instruction sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasAVX
  sa: SDL_HasAVX2

  </details>

  **C implementation:** [SDL_cpuinfo.c:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1100)

  Source: [SDL_cpuinfo.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-238) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-252) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f31c629140eaff62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasAVX512F](https://wiki.libsdl.org/SDL3/SDL_HasAVX512F) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasAltiVec`](../../docs/core_catalog/bindings/os.lm2#L7743)

  Determine whether the CPU has AltiVec features.

  **Result:** true if the CPU has AltiVec features or false if not.

  **Call shape [`SDL_HasAltiVec`](../../docs/core_catalog/bindings/os.lm2#L7743):**

  ```lm2
  os\sdl\HasAltiVec()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using PowerPC instruction
  sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_cpuinfo.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1055)

  Source: [SDL_cpuinfo.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-89) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-101) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06308db5aacdc075).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasAltiVec](https://wiki.libsdl.org/SDL3/SDL_HasAltiVec) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasLASX`](../../docs/core_catalog/bindings/os.lm2#L7750)

  Determine whether the CPU has LASX (LOONGARCH SIMD) features.

  **Result:** true if the CPU has LOONGARCH LASX features or false if not.

  **Call shape [`SDL_HasLASX`](../../docs/core_catalog/bindings/os.lm2#L7750):**

  ```lm2
  os\sdl\HasLASX()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using LOONGARCH instruction
  sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_cpuinfo.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1120)

  Source: [SDL_cpuinfo.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-298) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-310) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81b9c5c9f3911665).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasLASX](https://wiki.libsdl.org/SDL3/SDL_HasLASX) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasLSX`](../../docs/core_catalog/bindings/os.lm2#L7757)

  Determine whether the CPU has LSX (LOONGARCH SIMD) features.

  **Result:** true if the CPU has LOONGARCH LSX features or false if not.

  **Call shape [`SDL_HasLSX`](../../docs/core_catalog/bindings/os.lm2#L7757):**

  ```lm2
  os\sdl\HasLSX()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using LOONGARCH instruction
  sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_cpuinfo.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1115)

  Source: [SDL_cpuinfo.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-284) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-296) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f52d67ce6ce55f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasLSX](https://wiki.libsdl.org/SDL3/SDL_HasLSX) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasMMX`](../../docs/core_catalog/bindings/os.lm2#L7764)

  Determine whether the CPU has MMX features.

  **Result:** true if the CPU has MMX features or false if not.

  **Call shape [`SDL_HasMMX`](../../docs/core_catalog/bindings/os.lm2#L7764):**

  ```lm2
  os\sdl\HasMMX()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using Intel instruction sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_cpuinfo.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1060)

  Source: [SDL_cpuinfo.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-103) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-114) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af61232b51f75aec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasMMX](https://wiki.libsdl.org/SDL3/SDL_HasMMX) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasNEON`](../../docs/core_catalog/bindings/os.lm2#L7771)

  Determine whether the CPU has NEON (ARM SIMD) features.

  **Result:** true if the CPU has ARM NEON features or false if not.

  **Call shape [`SDL_HasNEON`](../../docs/core_catalog/bindings/os.lm2#L7771):**

  ```lm2
  os\sdl\HasNEON()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using ARM instruction sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_cpuinfo.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1110)

  Source: [SDL_cpuinfo.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-271) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-282) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7a434ef3ee9b3a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasNEON](https://wiki.libsdl.org/SDL3/SDL_HasNEON) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasSSE`](../../docs/core_catalog/bindings/os.lm2#L7778)

  Determine whether the CPU has SSE features.

  **Result:** true if the CPU has SSE features or false if not.

  **Call shape [`SDL_HasSSE`](../../docs/core_catalog/bindings/os.lm2#L7778):**

  ```lm2
  os\sdl\HasSSE()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using Intel instruction sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasSSE2
  sa: SDL_HasSSE3
  sa: SDL_HasSSE41
  sa: SDL_HasSSE42

  </details>

  **C implementation:** [SDL_cpuinfo.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1065)

  Source: [SDL_cpuinfo.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-116) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-132) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_849460993c8712d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasSSE](https://wiki.libsdl.org/SDL3/SDL_HasSSE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasSSE2`](../../docs/core_catalog/bindings/os.lm2#L7785)

  Determine whether the CPU has SSE2 features.

  **Result:** true if the CPU has SSE2 features or false if not.

  **Call shape [`SDL_HasSSE2`](../../docs/core_catalog/bindings/os.lm2#L7785):**

  ```lm2
  os\sdl\HasSSE2()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using Intel instruction sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasSSE
  sa: SDL_HasSSE3
  sa: SDL_HasSSE41
  sa: SDL_HasSSE42

  </details>

  **C implementation:** [SDL_cpuinfo.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1070)

  Source: [SDL_cpuinfo.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-134) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-150) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8dd9654c9a5ba5c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasSSE2](https://wiki.libsdl.org/SDL3/SDL_HasSSE2) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasSSE3`](../../docs/core_catalog/bindings/os.lm2#L7792)

  Determine whether the CPU has SSE3 features.

  **Result:** true if the CPU has SSE3 features or false if not.

  **Call shape [`SDL_HasSSE3`](../../docs/core_catalog/bindings/os.lm2#L7792):**

  ```lm2
  os\sdl\HasSSE3()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using Intel instruction sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasSSE
  sa: SDL_HasSSE2
  sa: SDL_HasSSE41
  sa: SDL_HasSSE42

  </details>

  **C implementation:** [SDL_cpuinfo.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1075)

  Source: [SDL_cpuinfo.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-152) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-168) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e210b56211613350).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasSSE3](https://wiki.libsdl.org/SDL3/SDL_HasSSE3) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasSSE41`](../../docs/core_catalog/bindings/os.lm2#L7799)

  Determine whether the CPU has SSE4.1 features.

  **Result:** true if the CPU has SSE4.1 features or false if not.

  **Call shape [`SDL_HasSSE41`](../../docs/core_catalog/bindings/os.lm2#L7799):**

  ```lm2
  os\sdl\HasSSE41()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using Intel instruction sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasSSE
  sa: SDL_HasSSE2
  sa: SDL_HasSSE3
  sa: SDL_HasSSE42

  </details>

  **C implementation:** [SDL_cpuinfo.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1080)

  Source: [SDL_cpuinfo.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-170) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-186) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b36cb2a1ebb24604).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasSSE41](https://wiki.libsdl.org/SDL3/SDL_HasSSE41) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\HasSSE42`](../../docs/core_catalog/bindings/os.lm2#L7806)

  Determine whether the CPU has SSE4.2 features.

  **Result:** true if the CPU has SSE4.2 features or false if not.

  **Call shape [`SDL_HasSSE42`](../../docs/core_catalog/bindings/os.lm2#L7806):**

  ```lm2
  os\sdl\HasSSE42()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This always returns false on CPUs that aren't using Intel instruction sets.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasSSE
  sa: SDL_HasSSE2
  sa: SDL_HasSSE3
  sa: SDL_HasSSE41

  </details>

  **C implementation:** [SDL_cpuinfo.c:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-1085)

  Source: [SDL_cpuinfo.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-188) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_cpuinfo.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-204) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1c9112d034f75dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasSSE42](https://wiki.libsdl.org/SDL3/SDL_HasSSE42) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\RequestAndroidPermission`](../../docs/core_catalog/bindings/os.lm2#L7295)

  Request permissions at runtime, asynchronously.

  **Result:** true if the request was submitted, false if there was an error
  submitting. The result of the request is only ever reported
  through the callback, not this return value.

  **Call shape [`SDL_RequestAndroidPermission`](../../docs/core_catalog/bindings/os.lm2#L7295):**

  ```lm2
  os\sdl\RequestAndroidPermission(input_permission input_cb input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You do not need to call this for built-in functionality of SDL; recording
  from a microphone or reading images from a camera, using standard SDL APIs,
  will manage permission requests for you.

  This function never blocks. Instead, the app-supplied callback will be
  called when a decision has been made. This callback may happen on a
  different thread, and possibly much later, as it might wait on a user to
  respond to a system dialog. If permission has already been granted for a
  specific entitlement, the callback will still fire, probably on the current
  thread and before this function returns.

  If the request submission fails, this function returns -1 and the callback
  will NOT be called, but this should only happen in catastrophic conditions,
  like memory running out. Normally there will be a yes or no to the request
  through the callback.

  For the `permission` parameter, choose a value from here:

  https://developer.android.com/reference/android/Manifest.permission

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-141) · [SDL_android.c:3203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-3203)

  Source: [SDL_system.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-537) · [LMX adapter: os.lm2:7283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7283) · [SDL_system.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-571) · [LMX adapter: os.lm2:7283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1f257b8e07dad10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RequestAndroidPermission](https://wiki.libsdl.org/SDL3/SDL_RequestAndroidPermission) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SendAndroidBackButton`](../../docs/core_catalog/bindings/os.lm2#L7962)

  Trigger the Android system back button behavior.

  **Call shape [`SDL_SendAndroidBackButton`](../../docs/core_catalog/bindings/os.lm2#L7962):**

  ```lm2
  os\sdl\SendAndroidBackButton()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-100) · [SDL_android.c:2913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-2913)

  Source: [SDL_system.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-413) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_system.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-420) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3cf603e2f92d3ea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SendAndroidBackButton](https://wiki.libsdl.org/SDL3/SDL_SendAndroidBackButton) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SendAndroidMessage`](../../docs/core_catalog/bindings/os.lm2#L7249)

  Send a user command to SDLActivity.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SendAndroidMessage`](../../docs/core_catalog/bindings/os.lm2#L7249):**

  ```lm2
  os\sdl\SendAndroidMessage(input_command input_param)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Override "boolean onUnhandledMessage(Message msg)" to handle the message.

  See SDLActivity.java for constants.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-149) · [SDL_android.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-2684)

  Source: [SDL_android.c:2681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-2681) · [SDL_system.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-601) · [LMX adapter: os.lm2:7240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7240)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_415bdc74e890f9a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SendAndroidMessage](https://wiki.libsdl.org/SDL3/SDL_SendAndroidMessage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\ShowAndroidToast`](../../docs/core_catalog/bindings/os.lm2#L7366)

  Shows an Android toast notification.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ShowAndroidToast`](../../docs/core_catalog/bindings/os.lm2#L7366):**

  ```lm2
  os\sdl\ShowAndroidToast(input_message input_duration input_gravity input_xoffset input_yoffset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Toasts are a sort of lightweight notification that are unique to Android.

  https://developer.android.com/guide/topics/ui/notifiers/toasts

  Shows toast in UI thread.

  For the `gravity` parameter, choose a value from here, or -1 if you don't
  have a preference:

  https://developer.android.com/reference/android/view/Gravity

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-156) · [SDL_android.c:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-3104)

  Source: [SDL_system.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-573) · [LMX adapter: os.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7351) · [SDL_system.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-599) · [LMX adapter: os.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7fa76b7e944582bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowAndroidToast](https://wiki.libsdl.org/SDL3/SDL_ShowAndroidToast) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\platform_destroy`](../../docs/core_catalog/bindings/os.lm2#L2881)

  **Call shape [`gb_platform_destroy`](../../docs/core_catalog/bindings/os.lm2#L2881):**

  ```lm2
  os\gb\platform_destroy(input_p)
  ```

  **Implementation in header — source variants:** [gb.h:9805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9805) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877) · [gb.h:10624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10624) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  Source: [gb.h:2509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2509) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0d4a2f4786c8cdf0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2509 (gb: gb_platform_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2509) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

- [`os\platform_display`](../../docs/core_catalog/bindings/os.lm2#L2886)

  **Call shape [`gb_platform_display`](../../docs/core_catalog/bindings/os.lm2#L2886):**

  ```lm2
  os\gb\platform_display(input_p)
  ```

  **Implementation in header — source variants:** [gb.h:9782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9782) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877) · [gb.h:10605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10605) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  Source: [gb.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2508) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_5adbdc155d45539d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2508 (gb: gb_platform_display)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2508) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

- [`os\platform_get_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2685)

  Handle UTF-8

  **Call shape [`gb_platform_get_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2685):**

  ```lm2
  os\gb\platform_get_clipboard_text(input_p input_a)
  ```

  **Implementation in header — source variants:** [gb.h:10015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10015) · [LMX adapter: os.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2677) · [gb.h:10665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10665) · [LMX adapter: os.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2677)

  Source: [gb.h:10014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10014) · [LMX adapter: os.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2677) · [gb.h:2515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2515) · [LMX adapter: os.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2677)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0dcd4905f95fa95e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2515 (gb: gb_platform_get_clipboard_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2515) · [LMX adapter: os.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2677)

- [`os\platform_has_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2873)

  **Call shape [`gb_platform_has_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2873):**

  ```lm2
  os\gb\platform_has_clipboard_text(input_p)
  ```

  **Implementation in header — source variants:** [gb.h:9962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9962) · [LMX adapter: os.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2868) · [gb.h:10656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10656) · [LMX adapter: os.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2868)

  Source: [gb.h:2513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2513) · [LMX adapter: os.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2868)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ecee9bcf31fe155c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2513 (gb: gb_platform_has_clipboard_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2513) · [LMX adapter: os.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2868)

- [`os\platform_hide_window`](../../docs/core_catalog/bindings/os.lm2#L2891)

  **Call shape [`gb_platform_hide_window`](../../docs/core_catalog/bindings/os.lm2#L2891):**

  ```lm2
  os\gb\platform_hide_window(input_p)
  ```

  **Implementation in header — source variants:** [gb.h:9936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9936) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877) · [gb.h:10702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10702) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  Source: [gb.h:2522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2522) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_05c319c8dcc5b1b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2522 (gb: gb_platform_hide_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2522) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

- [`os\platform_init_with_opengl`](../../docs/core_catalog/bindings/os.lm2#L2672)

  OpenGL Rendering

  **Call shape [`gb_platform_init_with_opengl`](../../docs/core_catalog/bindings/os.lm2#L2672):**

  ```lm2
  os\gb\platform_init_with_opengl(input_p input_window_title input_width input_height input_window_flags input_major input_minor input_core input_compatible)
  ```

  **Implementation in header — source variants:** [gb.h:9547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9547) · [LMX adapter: os.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2650) · [gb.h:10283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10283) · [LMX adapter: os.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2650)

  Source: [gb.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2505) · [LMX adapter: os.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2650) · [gb.h:2506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2506) · [LMX adapter: os.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2650)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e1e5e145624e3aff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2506 (gb: gb_platform_init_with_opengl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2506) · [LMX adapter: os.lm2:2650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2650)

- [`os\platform_init_with_software`](../../docs/core_catalog/bindings/os.lm2#L2645)

  Software rendering

  **Call shape [`gb_platform_init_with_software`](../../docs/core_catalog/bindings/os.lm2#L2645):**

  ```lm2
  os\gb\platform_init_with_software(input_p input_window_title input_width input_height input_window_flags)
  ```

  **Implementation in header — source variants:** [gb.h:9538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9538) · [LMX adapter: os.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2631) · [gb.h:10278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10278) · [LMX adapter: os.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2631)

  Source: [gb.h:10277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10277) · [LMX adapter: os.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2631) · [gb.h:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2504) · [LMX adapter: os.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2631)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_299576d7081d5a85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2504 (gb: gb_platform_init_with_software)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2504) · [LMX adapter: os.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2631)

- [`os\platform_make_opengl_context_current`](../../docs/core_catalog/bindings/os.lm2#L2896)

  **Call shape [`gb_platform_make_opengl_context_current`](../../docs/core_catalog/bindings/os.lm2#L2896):**

  ```lm2
  os\gb\platform_make_opengl_context_current(input_p)
  ```

  **Implementation in header — source variants:** [gb.h:9925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9925) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877) · [gb.h:10694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10694) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  Source: [gb.h:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2520) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3b97dd718d6d266b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2520 (gb: gb_platform_make_opengl_context_current)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2520) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

- [`os\platform_set_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2626)

  Handle UTF-8

  **Call shape [`gb_platform_set_clipboard_text`](../../docs/core_catalog/bindings/os.lm2#L2626):**

  ```lm2
  os\gb\platform_set_clipboard_text(input_p input_str)
  ```

  **Implementation in header — source variants:** [gb.h:9985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9985) · [LMX adapter: os.lm2:2619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2619) · [gb.h:10661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10661) · [LMX adapter: os.lm2:2619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2619)

  Source: [gb.h:9984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9984) · [LMX adapter: os.lm2:2619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2619) · [gb.h:2514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2514) · [LMX adapter: os.lm2:2619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2619)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7b3588b522889912).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2514 (gb: gb_platform_set_clipboard_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2514) · [LMX adapter: os.lm2:2619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2619)

- [`os\platform_set_controller_vibration`](../../docs/core_catalog/bindings/os.lm2#L2720)

  **Call shape [`gb_platform_set_controller_vibration`](../../docs/core_catalog/bindings/os.lm2#L2720):**

  ```lm2
  os\gb\platform_set_controller_vibration(input_p input_index input_left_motor input_right_motor)
  ```

  **Implementation in header — source variants:** [gb.h:9833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9833) · [LMX adapter: os.lm2:2710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2710) · [gb.h:10652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10652) · [LMX adapter: os.lm2:2710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2710)

  Source: [gb.h:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2512) · [LMX adapter: os.lm2:2710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2710)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_833929bf47192154).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2512 (gb: gb_platform_set_controller_vibration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2512) · [LMX adapter: os.lm2:2710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2710)

- [`os\platform_set_mouse_position`](../../docs/core_catalog/bindings/os.lm2#L2698)

  **Call shape [`gb_platform_set_mouse_position`](../../docs/core_catalog/bindings/os.lm2#L2698):**

  ```lm2
  os\gb\platform_set_mouse_position(input_p input_x input_y)
  ```

  **Implementation in header — source variants:** [gb.h:9820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9820) · [LMX adapter: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2690) · [gb.h:10644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10644) · [LMX adapter: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2690)

  Source: [gb.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2511) · [LMX adapter: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2690)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_13336cf50bb88b40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2511 (gb: gb_platform_set_mouse_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2511) · [LMX adapter: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2690)

- [`os\platform_set_window_position`](../../docs/core_catalog/bindings/os.lm2#L2705)

  **Call shape [`gb_platform_set_window_position`](../../docs/core_catalog/bindings/os.lm2#L2705):**

  ```lm2
  os\gb\platform_set_window_position(input_p input_x input_y)
  ```

  **Implementation in header — source variants:** [gb.h:9846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9846) · [LMX adapter: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2690) · [gb.h:10670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10670) · [LMX adapter: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2690)

  Source: [gb.h:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2516) · [LMX adapter: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2690)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_007076a433fbd023).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2516 (gb: gb_platform_set_window_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2516) · [LMX adapter: os.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2690)

- [`os\platform_set_window_title`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_29a693d83677efb4)

  **Call form `gb_platform_set_window_title`:** variadic arguments require a finite typed specialization

  **Implementation in header — source variants:** [gb.h:9856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9856) · [LMX description: bundles_extra_gb.lmx:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-562) · [gb.h:10674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10674) · [LMX description: bundles_extra_gb.lmx:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-562)

  Source: [gb.h:2517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2517) · [LMX description: bundles_extra_gb.lmx:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-562)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_29a693d83677efb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2517 (gb: gb_platform_set_window_title)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2517) · [LMX description: bundles_extra_gb.lmx:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-562)

- [`os\platform_show_cursor`](../../docs/core_catalog/bindings/os.lm2#L2614)

  **Call shape [`gb_platform_show_cursor`](../../docs/core_catalog/bindings/os.lm2#L2614):**

  ```lm2
  os\gb\platform_show_cursor(input_p input_show)
  ```

  **Implementation in header — source variants:** [gb.h:9815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9815) · [LMX adapter: os.lm2:2608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2608) · [gb.h:10636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10636) · [LMX adapter: os.lm2:2608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2608)

  Source: [gb.h:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2510) · [LMX adapter: os.lm2:2608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2608)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b67185914bb0e4df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2510 (gb: gb_platform_show_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2510) · [LMX adapter: os.lm2:2608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2608)

- [`os\platform_show_window`](../../docs/core_catalog/bindings/os.lm2#L2901)

  **Call shape [`gb_platform_show_window`](../../docs/core_catalog/bindings/os.lm2#L2901):**

  ```lm2
  os\gb\platform_show_window(input_p)
  ```

  **Implementation in header — source variants:** [gb.h:9931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9931) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877) · [gb.h:10698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10698) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  Source: [gb.h:2521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2521) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fc741f192c32e0be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2521 (gb: gb_platform_show_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2521) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

- [`os\platform_toggle_borderless`](../../docs/core_catalog/bindings/os.lm2#L2906)

  **Call shape [`gb_platform_toggle_borderless`](../../docs/core_catalog/bindings/os.lm2#L2906):**

  ```lm2
  os\gb\platform_toggle_borderless(input_p)
  ```

  **Implementation in header — source variants:** [gb.h:9910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9910) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877) · [gb.h:10690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10690) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  Source: [gb.h:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2519) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_bfb2f70c631f4e8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2519 (gb: gb_platform_toggle_borderless)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2519) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

- [`os\platform_toggle_fullscreen`](../../docs/core_catalog/bindings/os.lm2#L2604)

  **Call shape [`gb_platform_toggle_fullscreen`](../../docs/core_catalog/bindings/os.lm2#L2604):**

  ```lm2
  os\gb\platform_toggle_fullscreen(input_p input_fullscreen_desktop)
  ```

  **Implementation in header — source variants:** [gb.h:9869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9869) · [LMX adapter: os.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2598) · [gb.h:10686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10686) · [LMX adapter: os.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2598)

  Source: [gb.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2518) · [LMX adapter: os.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2598)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_de498578b9c924c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2518 (gb: gb_platform_toggle_fullscreen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2518) · [LMX adapter: os.lm2:2598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2598)

- [`os\platform_update`](../../docs/core_catalog/bindings/os.lm2#L2911)

  **Call shape [`gb_platform_update`](../../docs/core_catalog/bindings/os.lm2#L2911):**

  ```lm2
  os\gb\platform_update(input_p)
  ```

  **Implementation in header — source variants:** [gb.h:9604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9604) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877) · [gb.h:10488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10488) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  Source: [gb.h:2507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2507) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9c77a3832a86e40d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2507 (gb: gb_platform_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2507) · [LMX adapter: os.lm2:2877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2877)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

| Arguments | Purpose and use |
| --- | --- |
| `threadID`, `priority`, `sdlPriority`, `schedPolicy` | A Linux thread ID selects a thread; priority/policy configures the native scheduler, while sdlPriority supplies the SDL priority for the corresponding function. |
| `callback`, `userdata`, `window`, `interval`, `callbackParam`, `enabled` | Platform hooks take a callback and user data; an iOS animation callback is associated with a window and frame interval. Enabled controls the iOS event pump. |
| `pvsn`, `x` | APR version writes its version into pvsn; gb_is_power_of_two tests integer x. |

- [`os\GetSandbox`](../../docs/core_catalog/bindings/os.lm2#L7601)

  Get the application sandbox environment, if any.

  **Result:** the application sandbox environment or SDL_SANDBOX_NONE if the
  application is not running in a sandbox environment.

  **Call shape [`SDL_GetSandbox`](../../docs/core_catalog/bindings/os.lm2#L7601):**

  ```lm2
  os\sdl\GetSandbox()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-884)

  Source: [SDL_system.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-659) · [LMX adapter: os.lm2:7593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7593) · [SDL_system.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-667) · [LMX adapter: os.lm2:7593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9bbc068ab7ab25c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSandbox](https://wiki.libsdl.org/SDL3/SDL_GetSandbox) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\IsChromebook`](../../docs/core_catalog/bindings/os.lm2#L7813)

  Query if the application is running on a Chromebook.

  **Result:** true if this is a Chromebook, false otherwise.

  **Call shape [`SDL_IsChromebook`](../../docs/core_catalog/bindings/os.lm2#L7813):**

  ```lm2
  os\sdl\IsChromebook()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-171) · [SDL_android.c:2901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-2901)

  Source: [SDL_system.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-391) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_system.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-400) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f058ab29f4766e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IsChromebook](https://wiki.libsdl.org/SDL3/SDL_IsChromebook) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\IsDeXMode`](../../docs/core_catalog/bindings/os.lm2#L7820)

  Query if the application is running on a Samsung DeX docking station.

  **Result:** true if this is a DeX docking station, false otherwise.

  **Call shape [`SDL_IsDeXMode`](../../docs/core_catalog/bindings/os.lm2#L7820):**

  ```lm2
  os\sdl\IsDeXMode()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-177) · [SDL_android.c:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Fandroid%2FSDL_android.c&lang=en#line-2907)

  Source: [SDL_system.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-402) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_system.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-411) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76784b9def00f934).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IsDeXMode](https://wiki.libsdl.org/SDL3/SDL_IsDeXMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\IsTV`](../../docs/core_catalog/bindings/os.lm2#L7834)

  Query if the current device is a TV.

  **Result:** true if the device is a TV, false otherwise.

  **Call shape [`SDL_IsTV`](../../docs/core_catalog/bindings/os.lm2#L7834):**

  ```lm2
  os\sdl\IsTV()
  ```

  <a id="worked-capi_c68521cf3f51f5a1"></a>
  **LMX example · `SDL_IsTV`**

  Record the answer from `IsTV` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\IsTV()
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  If SDL can't determine this, it will return false.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-846)

  Source: [SDL_system.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-632) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_system.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-643) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c68521cf3f51f5a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IsTV](https://wiki.libsdl.org/SDL3/SDL_IsTV) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\IsTablet`](../../docs/core_catalog/bindings/os.lm2#L7841)

  Query if the current device is a tablet.

  **Result:** true if the device is a tablet, false otherwise.

  **Call shape [`SDL_IsTablet`](../../docs/core_catalog/bindings/os.lm2#L7841):**

  ```lm2
  os\sdl\IsTablet()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If SDL can't determine this, it will return false.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-834)

  Source: [SDL_system.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-619) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_system.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-630) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcee8ef3fee32b93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IsTablet](https://wiki.libsdl.org/SDL3/SDL_IsTablet) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLinuxThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L7219)

  Sets the UNIX nice value for a thread.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetLinuxThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L7219):**

  ```lm2
  os\sdl\SetLinuxThreadPriority(input_threadID input_priority)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This uses setpriority() if possible, and RealtimeKit if available.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-35) · [SDL_threadprio.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Flinux%2FSDL_threadprio.c&lang=en#line-252)

  Source: [SDL_system.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-183) · [LMX adapter: os.lm2:7210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7210) · [SDL_system.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-197) · [LMX adapter: os.lm2:7210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7210)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9938693bf1dfef49).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetLinuxThreadPriority](https://wiki.libsdl.org/SDL3/SDL_SetLinuxThreadPriority) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/bindings/os.lm2#L7235)

  Sets the priority (not nice level) and scheduling policy for a thread.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetLinuxThreadPriorityAndPolicy`](../../docs/core_catalog/bindings/os.lm2#L7235):**

  ```lm2
  os\sdl\SetLinuxThreadPriorityAndPolicy(input_threadID input_sdlPriority input_schedPolicy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This uses setpriority() if possible, and RealtimeKit if available.

  this is a public symbol, so it has to exist even if threads are disabled.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-42) · [SDL_threadprio.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Flinux%2FSDL_threadprio.c&lang=en#line-284)

  Source: [SDL_threadprio.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2Flinux%2FSDL_threadprio.c&lang=en#line-283) · [SDL_system.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-199) · [LMX adapter: os.lm2:7224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7224)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1cbfd36e1d121c19).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetLinuxThreadPriorityAndPolicy](https://wiki.libsdl.org/SDL3/SDL_SetLinuxThreadPriorityAndPolicy) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetWindowsMessageHook`](../../docs/core_catalog/bindings/os.lm2#L7193)

  Set a callback for every Windows message, run before TranslateMessage().

  **Call shape [`SDL_SetWindowsMessageHook`](../../docs/core_catalog/bindings/os.lm2#L7193):**

  ```lm2
  os\sdl\SetWindowsMessageHook(input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback may modify the message, and should return true if the message
  should continue to be processed, or false to prevent further processing.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_WindowsMessageHook
  sa: SDL_HINT_WINDOWS_ENABLE_MESSAGELOOP

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-84) · [SDL_video_unsupported.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=en#line-41) · [SDL_windowsevents.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fwindows%2FSDL_windowsevents.c&lang=en#line-193)

  Source: [SDL_system.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-80) · [LMX adapter: os.lm2:7186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7186) · [SDL_system.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-96) · [LMX adapter: os.lm2:7186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7186)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83f66e1603a9542d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowsMessageHook](https://wiki.libsdl.org/SDL3/SDL_SetWindowsMessageHook) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetX11EventHook`](../../docs/core_catalog/bindings/os.lm2#L7205)

  Set a callback for every X11 event.

  **Call shape [`SDL_SetX11EventHook`](../../docs/core_catalog/bindings/os.lm2#L7205):**

  ```lm2
  os\sdl\SetX11EventHook(input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback may modify the event, and should return true if the event
  should continue to be processed, or false to prevent further processing.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-27) · [SDL_x11events.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2Fx11%2FSDL_x11events.c&lang=en#line-236)

  Source: [SDL_system.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-165) · [LMX adapter: os.lm2:7198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7198) · [SDL_system.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-178) · [LMX adapter: os.lm2:7198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7198)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65fc7bb5ef3d0535).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetX11EventHook](https://wiki.libsdl.org/SDL3/SDL_SetX11EventHook) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetiOSAnimationCallback`](../../docs/core_catalog/bindings/os.lm2#L7558)

  Use this function to set the animation callback on Apple iOS.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetiOSAnimationCallback`](../../docs/core_catalog/bindings/os.lm2#L7558):**

  ```lm2
  os\sdl\SetiOSAnimationCallback(input_window input_interval input_callback input_callbackParam)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function prototype for `callback` is:

  ```c
  void callback(void *callbackParam);
  ```

  Where its parameter, `callbackParam`, is what was passed as `callbackParam`
  to SDL_SetiOSAnimationCallback().

  This function is only available on Apple iOS.

  For more information see:

  https://wiki.libsdl.org/SDL3/README-ios

  Note that if you use the "main callbacks" instead of a standard C `main`
  function, you don't have to use this API, as SDL will manage this for you.

  Details on main callbacks are here:

  https://wiki.libsdl.org/SDL3/README-main-functions

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetiOSEventPump

  </details>

  **C implementation:** [SDL_video_unsupported.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=en#line-94)

  Source: [SDL_system.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-242) · [LMX adapter: os.lm2:7545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7545) · [SDL_system.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-281) · [LMX adapter: os.lm2:7545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7545)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1cc519a8f1a1150).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetiOSAnimationCallback](https://wiki.libsdl.org/SDL3/SDL_SetiOSAnimationCallback) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetiOSEventPump`](../../docs/core_catalog/bindings/os.lm2#L7568)

  Use this function to enable or disable the SDL event pump on Apple iOS.

  **Call shape [`SDL_SetiOSEventPump`](../../docs/core_catalog/bindings/os.lm2#L7568):**

  ```lm2
  os\sdl\SetiOSEventPump(input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is only available on Apple iOS.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetiOSAnimationCallback

  </details>

  **C implementation:** [SDL_video_unsupported.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=en#line-103)

  Source: [SDL_system.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-283) · [LMX adapter: os.lm2:7563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7563) · [SDL_system.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-296) · [LMX adapter: os.lm2:7563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7563)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3fc968127ce5882a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetiOSEventPump](https://wiki.libsdl.org/SDL3/SDL_SetiOSEventPump) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\version`](../../docs/core_catalog/bindings/os.lm2#L1530)

  Return APR's version information information in a numeric form.

  **Call shape [`apr_version`](../../docs/core_catalog/bindings/os.lm2#L1530):**

  ```lm2
  os\apr\version(input_pvsn)
  ```

  **C implementation:** [version.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fversion.c&lang=en#line-20)

  Source: [apr_version.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_version.h&lang=en#line-146) · [LMX adapter: os.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1525) · [apr_version.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_version.h&lang=en#line-152) · [LMX adapter: os.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4bfc5ebc665dab20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\apu_version`](../../docs/core_catalog/bindings/os.lm2#L1976)

  Return APR-util's version information information in a numeric form.

  **Call shape [`apu_version`](../../docs/core_catalog/bindings/os.lm2#L1976):**

  ```lm2
  os\apr_util\apu_version(input_pvsn)
  ```

  **C implementation:** [apu_version.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=en#line-22)

  Source: [apu_version.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=en#line-121) · [LMX adapter: os.lm2:1971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1971) · [apu_version.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=en#line-127) · [LMX adapter: os.lm2:1971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1971)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e32c57226c3109ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\is_power_of_two`](../../docs/core_catalog/bindings/os.lm2#L2351)

  /////////////////////////////////////////////////////////////

  **Call shape [`gb_is_power_of_two`](../../docs/core_catalog/bindings/os.lm2#L2351):**

  ```lm2
  os\gb\is_power_of_two(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Memory

  </details>

  **Implementation in header:** [gb.h:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3632) · [LMX adapter: os.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2345)

  Source: [gb.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-792) · [LMX adapter: os.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2345) · [gb.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-799) · [LMX adapter: os.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2345)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9969bf89bc7a0aef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:799 (gb: gb_is_power_of_two)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-799) · [LMX adapter: os.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2345)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`flags` is an SDL_INIT_* bitmask; the selected subsystems are initialized or shut down.

- [`os\InitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L6819)

  Compatibility function to initialize the SDL library.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_InitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L6819):**

  ```lm2
  os\sdl\InitSubSystem(input_flags)
  ```

  <a id="worked-capi_409294002a7c55de"></a>
  **LMX example · `SDL_InitSubSystem`**

  Record the answer from `InitSubSystem` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\InitSubSystem(flags)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function and SDL_Init() are interchangeable.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Init
  sa: SDL_Quit
  sa: SDL_QuitSubSystem

  </details>

  **C implementation:** [SDL.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-329)

  Source: [SDL_init.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-240) · [LMX adapter: os.lm2:6805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6805) · [SDL_init.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-257) · [LMX adapter: os.lm2:6805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_409294002a7c55de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_InitSubSystem](https://wiki.libsdl.org/SDL3/SDL_InitSubSystem) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\QuitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L6828)

  Shut down specific SDL subsystems.

  **Call shape [`SDL_QuitSubSystem`](../../docs/core_catalog/bindings/os.lm2#L6828):**

  ```lm2
  os\sdl\QuitSubSystem(input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You still need to call SDL_Quit() even if you close all open subsystems
  with SDL_QuitSubSystem().

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_InitSubSystem
  sa: SDL_Quit

  </details>

  **C implementation:** [SDL.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-589)

  Source: [SDL_init.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-259) · [LMX adapter: os.lm2:6823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6823) · [SDL_init.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-274) · [LMX adapter: os.lm2:6823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6823)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6031578eaa41546).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_QuitSubSystem](https://wiki.libsdl.org/SDL3/SDL_QuitSubSystem) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Application lifecycle

Entry points and notifications connect application startup, event handling and shutdown.

There are no arguments; each function notifies SDL of the application-lifecycle event named by that function.

- [`os\OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/bindings/os.lm2#L7902)

  Let iOS apps with external event handling report onApplicationDidChangeStatusBarOrientation.

  **Call shape [`SDL_OnApplicationDidChangeStatusBarOrientation`](../../docs/core_catalog/bindings/os.lm2#L7902):**

  ```lm2
  os\sdl\OnApplicationDidChangeStatusBarOrientation()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This functions allows iOS apps that have their own event handling to hook
  into SDL to generate SDL events. This maps directly to an iOS-specific
  event, but since it doesn't do anything iOS-specific internally, it is
  available on all platforms, in case it might be useful for some specific
  paradigm. Most apps do not need to use this directly; SDL's internal event
  code will handle all this for windows created by SDL_CreateWindow!

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video_unsupported.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video_unsupported.c&lang=en#line-85)

  Source: [SDL_system.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-776) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_system.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-791) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_487aa4fa878cacea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OnApplicationDidChangeStatusBarOrientation](https://wiki.libsdl.org/SDL3/SDL_OnApplicationDidChangeStatusBarOrientation) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationDidEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L7908)

  Let iOS apps with external event handling report onApplicationDidEnterBackground.

  **Call shape [`SDL_OnApplicationDidEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L7908):**

  ```lm2
  os\sdl\OnApplicationDidEnterBackground()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This functions allows iOS apps that have their own event handling to hook
  into SDL to generate SDL events. This maps directly to an iOS-specific
  event, but since it doesn't do anything iOS-specific internally, it is
  available on all platforms, in case it might be useful for some specific
  paradigm. Most apps do not need to use this directly; SDL's internal event
  code will handle all this for windows created by SDL_CreateWindow!

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:6241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6241)

  Source: [SDL_system.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-723) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_system.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-738) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b05faf77ff165a92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OnApplicationDidEnterBackground](https://wiki.libsdl.org/SDL3/SDL_OnApplicationDidEnterBackground) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationDidEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L7914)

  Let iOS apps with external event handling report onApplicationDidBecomeActive.

  **Call shape [`SDL_OnApplicationDidEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L7914):**

  ```lm2
  os\sdl\OnApplicationDidEnterForeground()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This functions allows iOS apps that have their own event handling to hook
  into SDL to generate SDL events. This maps directly to an iOS-specific
  event, but since it doesn't do anything iOS-specific internally, it is
  available on all platforms, in case it might be useful for some specific
  paradigm. Most apps do not need to use this directly; SDL's internal event
  code will handle all this for windows created by SDL_CreateWindow!

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:6251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6251)

  Source: [SDL_system.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-757) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_system.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-772) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57ce2af1b08dd481).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OnApplicationDidEnterForeground](https://wiki.libsdl.org/SDL3/SDL_OnApplicationDidEnterForeground) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/bindings/os.lm2#L7920)

  Let iOS apps with external event handling report onApplicationDidReceiveMemoryWarning.

  **Call shape [`SDL_OnApplicationDidReceiveMemoryWarning`](../../docs/core_catalog/bindings/os.lm2#L7920):**

  ```lm2
  os\sdl\OnApplicationDidReceiveMemoryWarning()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This functions allows iOS apps that have their own event handling to hook
  into SDL to generate SDL events. This maps directly to an iOS-specific
  event, but since it doesn't do anything iOS-specific internally, it is
  available on all platforms, in case it might be useful for some specific
  paradigm. Most apps do not need to use this directly; SDL's internal event
  code will handle all this for windows created by SDL_CreateWindow!

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:6218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6218)

  Source: [SDL_system.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-689) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_system.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-704) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d4df74aee44a6ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OnApplicationDidReceiveMemoryWarning](https://wiki.libsdl.org/SDL3/SDL_OnApplicationDidReceiveMemoryWarning) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationWillEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L7926)

  Let iOS apps with external event handling report onApplicationWillResignActive.

  **Call shape [`SDL_OnApplicationWillEnterBackground`](../../docs/core_catalog/bindings/os.lm2#L7926):**

  ```lm2
  os\sdl\OnApplicationWillEnterBackground()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This functions allows iOS apps that have their own event handling to hook
  into SDL to generate SDL events. This maps directly to an iOS-specific
  event, but since it doesn't do anything iOS-specific internally, it is
  available on all platforms, in case it might be useful for some specific
  paradigm. Most apps do not need to use this directly; SDL's internal event
  code will handle all this for windows created by SDL_CreateWindow!

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6223)

  Source: [SDL_system.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-706) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_system.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-721) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff0e31513d1acad6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OnApplicationWillEnterBackground](https://wiki.libsdl.org/SDL3/SDL_OnApplicationWillEnterBackground) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationWillEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L7932)

  Let iOS apps with external event handling report onApplicationWillEnterForeground.

  **Call shape [`SDL_OnApplicationWillEnterForeground`](../../docs/core_catalog/bindings/os.lm2#L7932):**

  ```lm2
  os\sdl\OnApplicationWillEnterForeground()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This functions allows iOS apps that have their own event handling to hook
  into SDL to generate SDL events. This maps directly to an iOS-specific
  event, but since it doesn't do anything iOS-specific internally, it is
  available on all platforms, in case it might be useful for some specific
  paradigm. Most apps do not need to use this directly; SDL's internal event
  code will handle all this for windows created by SDL_CreateWindow!

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:6246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6246)

  Source: [SDL_system.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-740) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_system.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-755) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c2415525a8f0f03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OnApplicationWillEnterForeground](https://wiki.libsdl.org/SDL3/SDL_OnApplicationWillEnterForeground) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OnApplicationWillTerminate`](../../docs/core_catalog/bindings/os.lm2#L7938)

  Let iOS apps with external event handling report onApplicationWillTerminate.

  **Call shape [`SDL_OnApplicationWillTerminate`](../../docs/core_catalog/bindings/os.lm2#L7938):**

  ```lm2
  os\sdl\OnApplicationWillTerminate()
  ```

  <a id="worked-capi_a167feae4a3dd4e2"></a>
  **LMX example · `SDL_OnApplicationWillTerminate`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      os\sdl\OnApplicationWillTerminate()
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `OnApplicationWillTerminate`.

  <details>
  <summary>Details from the library documentation</summary>

  This functions allows iOS apps that have their own event handling to hook
  into SDL to generate SDL events. This maps directly to an iOS-specific
  event, but since it doesn't do anything iOS-specific internally, it is
  available on all platforms, in case it might be useful for some specific
  paradigm. Most apps do not need to use this directly; SDL's internal event
  code will handle all this for windows created by SDL_CreateWindow!

  Functions used by iOS application delegates

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:6213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6213)

  Source: [SDL_video.c:6210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6210) · [SDL_system.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_system.h&lang=en#line-672) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a167feae4a3dd4e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OnApplicationWillTerminate](https://wiki.libsdl.org/SDL3/SDL_OnApplicationWillTerminate) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Characters, strings and conversions

Supporting functions compare and convert textual values.

There are no arguments; the result is the APR or APR-util version string.

- [`os\version_string`](../../docs/core_catalog/bindings/os.lm2#L1426)

  Return APR's version information as a string.

  **Call shape [`apr_version_string`](../../docs/core_catalog/bindings/os.lm2#L1426):**

  ```lm2
  os\apr\version_string()
  ```

  <a id="worked-capi_593dc0c95709b738"></a>
  **LMX example · `apr_version_string`**

  Save the address returned by `version_string` and check it before accessing the data.

  ```lm2
  const: @char: address := os\apr\version_string()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [version.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fversion.c&lang=en#line-32)

  Source: [apr_version.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_version.h&lang=en#line-154) · [LMX adapter: os.lm2:1420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1420) · [apr_version.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_version.h&lang=en#line-155) · [LMX adapter: os.lm2:1420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1420)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_593dc0c95709b738).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\apu_version_string`](../../docs/core_catalog/bindings/os.lm2#L1952)

  Return APU's version information as a string.

  **Call shape [`apu_version_string`](../../docs/core_catalog/bindings/os.lm2#L1952):**

  ```lm2
  os\apr_util\apu_version_string()
  ```

  **C implementation:** [apu_version.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=en#line-34)

  Source: [apu_version.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=en#line-129) · [LMX adapter: os.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1946) · [apu_version.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=en#line-130) · [LMX adapter: os.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1946)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ba740464e3b6fd1d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

<a id="purpose-timing"></a>
## Time, delays and scheduling

These functions handle time and waiting; units and clock kinds are defined by each method contract.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `value`, `priority` | An SDL hint takes a name, value and replacement priority. |
| `ostime`, `aprtime`, `cont` | APR native-time get/put converts between native and APR time; cont owns a created representation. |
| `ms` | Gb_sleep_ms takes a delay in milliseconds; yield and utc_time_now take no arguments. |

- [`os\SetHintWithPriority`](../../docs/core_catalog/bindings/os.lm2#L7329)

  Set a hint with a specific priority.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetHintWithPriority`](../../docs/core_catalog/bindings/os.lm2#L7329):**

  ```lm2
  os\sdl\SetHintWithPriority(input_name input_value input_priority)
  ```

  <a id="worked-capi_c56436fd822f9f31"></a>
  **LMX example · `SDL_SetHintWithPriority`**

  Record the answer from `SetHintWithPriority` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\SetHintWithPriority(name givenValue priority)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  The priority controls the behavior when setting a hint that already has a
  value. Hints will replace existing hints of their priority and lower.
  Environment variables are considered to have override priority.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetHint
  sa: SDL_ResetHint
  sa: SDL_SetHint

  </details>

  **C implementation:** [SDL_hints.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=en#line-105)

  Source: [SDL_hints.h:4862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4862) · [LMX adapter: os.lm2:7318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7318) · [SDL_hints.h:4883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4883) · [LMX adapter: os.lm2:7318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7318)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c56436fd822f9f31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetHintWithPriority](https://wiki.libsdl.org/SDL3/SDL_SetHintWithPriority) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\os_exp_time_get`](../../docs/core_catalog/bindings/os.lm2#L1166)

  Get the exploded time in the platforms native format.

  **Call shape [`apr_os_exp_time_get`](../../docs/core_catalog/bindings/os.lm2#L1166):**

  ```lm2
  os\apr\os_exp_time_get(input_ostime input_aprtime)
  ```

  **C implementation — source variants:** [unix/time.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-184) · [win32/time.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-274)

  Source: [apr_portable.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-271) · [LMX adapter: os.lm2:1158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1158) · [apr_portable.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-276) · [LMX adapter: os.lm2:1158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1158)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2e1c40dc84105770).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_exp_time_put`](../../docs/core_catalog/bindings/os.lm2#L977)

  Put the exploded time in the APR format.

  **Call shape [`apr_os_exp_time_put`](../../docs/core_catalog/bindings/os.lm2#L977):**

  ```lm2
  os\apr\os_exp_time_put(input_aprtime input_ostime input_cont)
  ```

  **C implementation — source variants:** [unix/time.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-214) · [win32/time.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-298)

  Source: [apr_portable.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-469) · [LMX adapter: os.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-967) · [apr_portable.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-475) · [LMX adapter: os.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-967)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2646947f72102820).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_imp_time_get`](../../docs/core_catalog/bindings/os.lm2#L1179)

  Get the imploded time in the platforms native format.

  **Call shape [`apr_os_imp_time_get`](../../docs/core_catalog/bindings/os.lm2#L1179):**

  ```lm2
  os\apr\os_imp_time_get(input_ostime input_aprtime)
  ```

  **C implementation — source variants:** [unix/time.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-176) · [win32/time.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-266)

  Source: [apr_portable.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-279) · [LMX adapter: os.lm2:1171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1171) · [apr_portable.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-284) · [LMX adapter: os.lm2:1171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1171)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a016da5902164ea8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_imp_time_put`](../../docs/core_catalog/bindings/os.lm2#L992)

  Put the imploded time in the APR format.

  **Call shape [`apr_os_imp_time_put`](../../docs/core_catalog/bindings/os.lm2#L992):**

  ```lm2
  os\apr\os_imp_time_put(input_aprtime input_ostime input_cont)
  ```

  **C implementation — source variants:** [unix/time.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-206) · [win32/time.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-288)

  Source: [apr_portable.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-459) · [LMX adapter: os.lm2:982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-982) · [apr_portable.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-465) · [LMX adapter: os.lm2:982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-982)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1069d2a0e99e7c16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\sleep_ms`](../../docs/core_catalog/bindings/os.lm2#L2989)

  **Call shape [`gb_sleep_ms`](../../docs/core_catalog/bindings/os.lm2#L2989):**

  ```lm2
  os\gb\sleep_ms(input_ms)
  ```

  **Implementation in header — source variants:** [gb.h:8745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8745) · [LMX adapter: os.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2985) · [gb.h:8795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8795) · [LMX adapter: os.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2985)

  Source: [gb.h:2121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2121) · [LMX adapter: os.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2985)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8e3e40488a5ab0b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2121 (gb: gb_sleep_ms)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2121) · [LMX adapter: os.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2985)

- [`os\utc_time_now`](../../docs/core_catalog/bindings/os.lm2#L2809)

  **Call shape [`gb_utc_time_now`](../../docs/core_catalog/bindings/os.lm2#L2809):**

  ```lm2
  os\gb\utc_time_now()
  ```

  **Implementation in header — source variants:** [gb.h:8734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8734) · [LMX adapter: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2798) · [gb.h:8778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8778) · [LMX adapter: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2798)

  Source: [gb.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2120) · [LMX adapter: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2798)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_21eb697661654123).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2120 (gb: gb_utc_time_now)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2120) · [LMX adapter: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2798)

- [`os\yield`](../../docs/core_catalog/bindings/os.lm2#L2831)

  **Call shape [`gb_yield`](../../docs/core_catalog/bindings/os.lm2#L2831):**

  ```lm2
  os\gb\yield()
  ```

  **Implementation in header:** [gb.h:8976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8976) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

  Source: [gb.h:2149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2149) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_477df23ada38cdb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2149 (gb: gb_yield)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2149) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

- [`os\yield_thread`](../../docs/core_catalog/bindings/os.lm2#L2837)

  Fences

  **Call shape [`gb_yield_thread`](../../docs/core_catalog/bindings/os.lm2#L2837):**

  ```lm2
  os\gb\yield_thread()
  ```

  **Implementation in header:** [gb.h:4539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4539) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

  Source: [gb.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-913) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812) · [gb.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-914) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b8d5d5bcb3d52dc2).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:914 (gb: gb_yield_thread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-914) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

<a id="purpose-hooks"></a>
## Signals, events and callbacks

Register a handler for an event or parameter change and remove the registration before its data becomes unavailable.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `value`, `default_value`, `callback`, `userdata` | An SDL hint is selected by name; a callback receives changes with user data, and default_value is used for boolean lookup. |
| `fmt`, `varargs`, `ap`, `statcode`, `buf`, `bufsize` | SetError formats error text; apr_strerror converts statcode to a string with explicit byte capacity. |
| `szName`, `szHookName`, `pfn`, `nOrder`, `aszPre`, `aszSucc`, `aHooks` | APR hooks are registered by name with a function, order and before/after dependencies; aHooks selects the collection to sort. |

- [`os\AddHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7265)

  Add a function to watch a particular hint.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_AddHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7265):**

  ```lm2
  os\sdl\AddHintCallback(input_name input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback function is called _during_ this function, to provide it an
  initial value, and again each time the hint's value changes.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RemoveHintCallback

  </details>

  **C implementation:** [SDL_hints.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=en#line-317)

  Source: [SDL_hints.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4996) · [LMX adapter: os.lm2:7254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7254) · [SDL_hints.h:5015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-5015) · [LMX adapter: os.lm2:7254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22cae20e06e2905e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AddHintCallback](https://wiki.libsdl.org/SDL3/SDL_AddHintCallback) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetHint`](../../docs/core_catalog/bindings/os.lm2#L7045)

  Get the value of a hint.

  **Result:** the string value of a hint or NULL if the hint isn't set.

  **Call shape [`SDL_GetHint`](../../docs/core_catalog/bindings/os.lm2#L7045):**

  ```lm2
  os\sdl\GetHint(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetHint
  sa: SDL_SetHintWithPriority

  </details>

  **C implementation:** [SDL_hints.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=en#line-258)

  Source: [SDL_hints.h:4942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4942) · [LMX adapter: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7030) · [SDL_hints.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4955) · [LMX adapter: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94be8a349b936058).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetHint](https://wiki.libsdl.org/SDL3/SDL_GetHint) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetHintBoolean`](../../docs/core_catalog/bindings/os.lm2#L7380)

  Get the boolean value of a hint variable.

  **Result:** the boolean value of a hint or the provided default value if the
  hint does not exist.

  **Call shape [`SDL_GetHintBoolean`](../../docs/core_catalog/bindings/os.lm2#L7380):**

  ```lm2
  os\sdl\GetHintBoolean(input_name input_default_value)
  ```

  <a id="worked-capi_a023738841552e12"></a>
  **LMX example · `SDL_GetHintBoolean`**

  Record the answer from `GetHintBoolean` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\GetHintBoolean(name default_value)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetHint
  sa: SDL_SetHint

  </details>

  **C implementation:** [SDL_hints.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=en#line-311)

  Source: [SDL_hints.h:4957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4957) · [LMX adapter: os.lm2:7371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7371) · [SDL_hints.h:4972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4972) · [LMX adapter: os.lm2:7371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a023738841552e12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetHintBoolean](https://wiki.libsdl.org/SDL3/SDL_GetHintBoolean) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\RemoveHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7278)

  Remove a function watching a particular hint.

  **Call shape [`SDL_RemoveHintCallback`](../../docs/core_catalog/bindings/os.lm2#L7278):**

  ```lm2
  os\sdl\RemoveHintCallback(input_name input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddHintCallback

  </details>

  **C implementation:** [SDL_hints.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=en#line-374)

  Source: [SDL_hints.h:5017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-5017) · [LMX adapter: os.lm2:7269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7269) · [SDL_hints.h:5031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-5031) · [LMX adapter: os.lm2:7269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10db4ea264fc1277).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RemoveHintCallback](https://wiki.libsdl.org/SDL3/SDL_RemoveHintCallback) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\ResetHint`](../../docs/core_catalog/bindings/os.lm2#L7081)

  Reset a hint to the default value.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ResetHint`](../../docs/core_catalog/bindings/os.lm2#L7081):**

  ```lm2
  os\sdl\ResetHint(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will reset a hint to the value of the environment variable, or NULL if
  the environment isn't set. Callbacks will be called normally with this
  change.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetHint
  sa: SDL_ResetHints

  </details>

  **C implementation:** [SDL_hints.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=en#line-166)

  Source: [SDL_hints.h:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4907) · [LMX adapter: os.lm2:7074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7074) · [SDL_hints.h:4925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4925) · [LMX adapter: os.lm2:7074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7074)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32657fa205e68ea7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ResetHint](https://wiki.libsdl.org/SDL3/SDL_ResetHint) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\ResetHints`](../../docs/core_catalog/bindings/os.lm2#L7950)

  Reset all hints to the default values.

  **Call shape [`SDL_ResetHints`](../../docs/core_catalog/bindings/os.lm2#L7950):**

  ```lm2
  os\sdl\ResetHints()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will reset all hints to the value of the associated environment
  variable, or NULL if the environment isn't set. Callbacks will be called
  normally with this change.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ResetHint

  </details>

  **C implementation:** [SDL_hints.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=en#line-248)

  Source: [SDL_hints.h:4927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4927) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_hints.h:4940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4940) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d02cc445f8f2bc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ResetHints](https://wiki.libsdl.org/SDL3/SDL_ResetHints) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4eb1dada236a9155)

  Set the SDL error message for the current thread.

  **Result:** false.

  **Call form `SDL_SetError`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  Calling this function will replace any previous error message that was set.

  This function always returns false, since SDL frequently uses false to
  signify a failing result, leading to this idiom:

  ```c
  if (error_code) {
  return SDL_SetError("This operation has failed: %d", error_code);
  }
  ```

  ... additional parameters matching % tokens in the `fmt` string, if
  any.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ClearError
  sa: SDL_GetError
  sa: SDL_SetErrorV

  </details>

  **C implementation:** [SDL_error.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_error.c&lang=en#line-29)

  Source: [SDL_error.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=en#line-62) · [LMX description: platform_extra_sdl3.lmx:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5905) · [SDL_error.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=en#line-89) · [LMX description: platform_extra_sdl3.lmx:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5905)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4eb1dada236a9155).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetError](https://wiki.libsdl.org/SDL3/SDL_SetError) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetErrorV`](../../docs/core_catalog/bindings/os.lm2#L7526)

  Set the SDL error message for the current thread.

  **Result:** false.

  **Call shape [`SDL_SetErrorV`](../../docs/core_catalog/bindings/os.lm2#L7526):**

  ```lm2
  os\sdl\SetErrorV(input_fmt input_ap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calling this function will replace any previous error message that was set.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ClearError
  sa: SDL_GetError
  sa: SDL_SetError

  </details>

  **C implementation:** [SDL_error.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_error.c&lang=en#line-40)

  Source: [SDL_error.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=en#line-91) · [LMX adapter: os.lm2:7517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7517) · [SDL_error.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=en#line-108) · [LMX adapter: os.lm2:7517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7517)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b7b6140197a0c24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetErrorV](https://wiki.libsdl.org/SDL3/SDL_SetErrorV) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetHint`](../../docs/core_catalog/bindings/os.lm2#L7100)

  Set a hint with normal priority.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetHint`](../../docs/core_catalog/bindings/os.lm2#L7100):**

  ```lm2
  os\sdl\SetHint(input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Hints will not be set if there is an existing override hint or environment
  variable that takes precedence. You can use SDL_SetHintWithPriority() to
  set the hint with override priority instead.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetHint
  sa: SDL_ResetHint
  sa: SDL_SetHintWithPriority

  </details>

  **C implementation:** [SDL_hints.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_hints.c&lang=en#line-253)

  Source: [SDL_hints.h:4885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4885) · [LMX adapter: os.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7085) · [SDL_hints.h:4905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hints.h&lang=en#line-4905) · [LMX adapter: os.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7085)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61d44efcce78c66a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetHint](https://wiki.libsdl.org/SDL3/SDL_SetHint) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\hook_debug_show`](../../docs/core_catalog/bindings/os.lm2#L1893)

  Print all of the information about the current hook. This is used for debugging purposes.

  **Call shape [`apr_hook_debug_show`](../../docs/core_catalog/bindings/os.lm2#L1893):**

  ```lm2
  os\apr_util\hook_debug_show(input_szName input_aszPre input_aszSucc)
  ```

  **C implementation:** [apr_hooks.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-286)

  Source: [apr_hooks.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-337) · [LMX adapter: os.lm2:1884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1884) · [apr_hooks.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-344) · [LMX adapter: os.lm2:1884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1884)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f2798b17fcef3bf4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\hook_deregister_all`](../../docs/core_catalog/bindings/os.lm2#L1960)

  Remove all currently registered functions.

  **Call shape [`apr_hook_deregister_all`](../../docs/core_catalog/bindings/os.lm2#L1960):**

  ```lm2
  os\apr_util\hook_deregister_all()
  ```

  **C implementation:** [apr_hooks.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-266)

  Source: [apr_hooks.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-348) · [LMX adapter: os.lm2:1955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1955) · [apr_hooks.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-351) · [LMX adapter: os.lm2:1955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1955)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bad3f18a02484903).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\hook_sort_all`](../../docs/core_catalog/bindings/os.lm2#L1966)

  Sort all of the registered functions for a given hook.

  **Call shape [`apr_hook_sort_all`](../../docs/core_catalog/bindings/os.lm2#L1966):**

  ```lm2
  os\apr_util\hook_sort_all()
  ```

  **C implementation:** [apr_hooks.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-244)

  Source: [apr_hooks.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-332) · [LMX adapter: os.lm2:1955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1955) · [apr_hooks.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-335) · [LMX adapter: os.lm2:1955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1955)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3f57e94f41348b69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\hook_sort_register`](../../docs/core_catalog/bindings/os.lm2#L1916)

  Register a hook function to be sorted.

  **Call shape [`apr_hook_sort_register`](../../docs/core_catalog/bindings/os.lm2#L1916):**

  ```lm2
  os\apr_util\hook_sort_register(input_szHookName input_aHooks)
  ```

  **C implementation:** [apr_hooks.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-229)

  Source: [apr_hooks.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-325) · [LMX adapter: os.lm2:1909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1909) · [apr_hooks.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-330) · [LMX adapter: os.lm2:1909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1909)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_140d5b89a8157590).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\optional_hook_add`](../../docs/core_catalog/bindings/os.lm2#L1879)

  Function to implement the APR_OPTIONAL_HOOK Macro

  **Call shape [`apr_optional_hook_add`](../../docs/core_catalog/bindings/os.lm2#L1879):**

  ```lm2
  os\apr_util\optional_hook_add(input_szName input_pfn input_aszPre input_aszSucc input_nOrder)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: APR_OPTIONAL_HOOK

  </details>

  **C implementation:** [apr_hooks.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-339)

  Source: [apr_optional_hooks.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=en#line-35) · [LMX adapter: os.lm2:1864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1864) · [apr_optional_hooks.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=en#line-48) · [LMX adapter: os.lm2:1864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1864)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9e37ab8e8043b221).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\optional_hook_get`](../../docs/core_catalog/bindings/os.lm2#L1827)

  **Result:** the hook structure for a given hook

  **Call shape [`apr_optional_hook_get`](../../docs/core_catalog/bindings/os.lm2#L1827):**

  ```lm2
  os\apr_util\optional_hook_get(input_szName)
  ```

  **C implementation:** [apr_hooks.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-324)

  Source: [apr_optional_hooks.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=en#line-69) · [LMX adapter: os.lm2:1821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1821) · [apr_optional_hooks.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=en#line-74) · [LMX adapter: os.lm2:1821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1821)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_46f0e26ed0b5aefd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\strerror`](../../docs/core_catalog/bindings/os.lm2#L444)

  Return a human readable string describing the specified error.

  **Call shape [`apr_strerror`](../../docs/core_catalog/bindings/os.lm2#L444):**

  ```lm2
  os\apr\strerror(input_statcode input_buf input_bufsize)
  ```

  **C implementation:** [errorcodes.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Ferrorcodes.c&lang=en#line-416)

  Source: [apr_errno.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_errno.h&lang=en#line-46) · [LMX adapter: os.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-434) · [apr_errno.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_errno.h&lang=en#line-52) · [LMX adapter: os.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fcd46e3fceb303d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="purpose-initialization"></a>
## Initialization and shutdown

Initialization creates shared application resources; shutdown releases them after dependent operations stop.

### Environment and application properties

Named parameters store environment values, settings and application properties.

`appname`, `appversion`, `appidentifier` supply basic application metadata. For an individual property, `name` selects the key and `value` supplies its value; the getter returns the stored string.

- [`os\GetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L7038)

  Get metadata about your app.

  **Result:** the current value of the metadata property, or the default if it
  is not set, NULL for properties with no default.

  **Call shape [`SDL_GetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L7038):**

  ```lm2
  os\sdl\GetAppMetadataProperty(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This returns metadata previously set using SDL_SetAppMetadata() or
  SDL_SetAppMetadataProperty(). See SDL_SetAppMetadataProperty() for the list
  of available properties and their meanings.

  threadsafety: It is safe to call this function from any thread, although
  the string returned is not protected and could potentially be
  freed if you call SDL_SetAppMetadataProperty() to set that
  property from another thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAppMetadata
  sa: SDL_SetAppMetadataProperty

  </details>

  **C implementation:** [SDL.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-158)

  Source: [SDL_init.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-479) · [LMX adapter: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7030) · [SDL_init.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-500) · [LMX adapter: os.lm2:7030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7dd0ba0b89583c9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAppMetadataProperty](https://wiki.libsdl.org/SDL3/SDL_GetAppMetadataProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetAppMetadata`](../../docs/core_catalog/bindings/os.lm2#L7026)

  Specify basic metadata about your app.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetAppMetadata`](../../docs/core_catalog/bindings/os.lm2#L7026):**

  ```lm2
  os\sdl\SetAppMetadata(input_appname input_appversion input_appidentifier)
  ```

  <a id="worked-capi_00cb291fde5be83f"></a>
  **LMX example · `SDL_SetAppMetadata`**

  Record the answer from `SetAppMetadata` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\SetAppMetadata(appname appversion appidentifier)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  You can optionally provide metadata about your app to SDL. This is not
  required, but strongly encouraged.

  There are several locations where SDL can make use of metadata (an "About"
  box in the macOS menu bar, the name of the app can be shown on some audio
  mixers, etc). Any piece of metadata can be left as NULL, if a specific
  detail doesn't make sense for the app.

  This function should be called as early as possible, before SDL_Init.
  Multiple calls to this function are allowed, but various state might not
  change once it has been set up with a previous call to this function.

  Passing a NULL removes any previous metadata.

  This is a simplified interface for the most important information. You can
  supply significantly more detailed metadata with
  SDL_SetAppMetadataProperty().

  App metadata

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAppMetadataProperty

  </details>

  **C implementation:** [SDL.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-123)

  Source: [SDL.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-121) · [SDL_init.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-369) · [LMX adapter: os.lm2:7013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7013)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00cb291fde5be83f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetAppMetadata](https://wiki.libsdl.org/SDL3/SDL_SetAppMetadata) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L7092)

  **Call shape [`SDL_SetAppMetadataProperty`](../../docs/core_catalog/bindings/os.lm2#L7092):**

  ```lm2
  os\sdl\SetAppMetadataProperty(input_name input_value)
  ```

  **C implementation:** [SDL.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-149)

  Source: [SDL_init.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-469) · [LMX adapter: os.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7085) · [SDL_init.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-457) · [LMX adapter: os.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7085)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_186b0da8a461c7ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetAppMetadataProperty](https://wiki.libsdl.org/SDL3/SDL_SetAppMetadataProperty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `flags`, `argc`, `argv`, `env` | SDL flags selects subsystems; APR app init takes argv/environment and updates parameters for platform startup. |
| `a`, `core`, `thread` | GB affinity a holds CPU topology; core/thread selects an available hardware thread for affinity. |

- [`os\Init`](../../docs/core_catalog/bindings/os.lm2#L6812)

  Initialize the SDL library.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_Init`](../../docs/core_catalog/bindings/os.lm2#L6812):**

  ```lm2
  os\sdl\Init(input_flags)
  ```

  <a id="worked-capi_2aa61475695e0c60"></a>
  **LMX example · `SDL_Init`**

  Record the answer from `Init` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := os\sdl\Init(flags)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  SDL_Init() simply forwards to calling SDL_InitSubSystem(). Therefore, the
  two may be used interchangeably. Though for readability of your code
  SDL_InitSubSystem() might be preferred.

  The file I/O (for example: SDL_IOFromFile) and threading (SDL_CreateThread)
  subsystems are initialized by default. Message boxes
  (SDL_ShowSimpleMessageBox) also attempt to work without initializing the
  video subsystem, in hopes of being useful in showing an error dialog when
  SDL_Init fails. You must specifically initialize other subsystems if you
  use them in your application.

  Logging (such as SDL_Log) works without initialization, too.

  `flags` may be any of the following OR'd together:

  - `SDL_INIT_AUDIO`: audio subsystem; automatically initializes the events
  subsystem
  - `SDL_INIT_VIDEO`: video subsystem; automatically initializes the events
  subsystem, should be initialized on the main thread.
  - `SDL_INIT_JOYSTICK`: joystick subsystem; automatically initializes the
  events subsystem
  - `SDL_INIT_HAPTIC`: haptic (force feedback) subsystem
  - `SDL_INIT_GAMEPAD`: gamepad subsystem; automatically initializes the
  joystick subsystem
  - `SDL_INIT_EVENTS`: events subsystem
  - `SDL_INIT_SENSOR`: sensor subsystem; automatically initializes the events
  subsystem
  - `SDL_INIT_CAMERA`: camera subsystem; automatically initializes the events
  subsystem

  Subsystem initialization is ref-counted, you must call SDL_QuitSubSystem()
  for each SDL_InitSubSystem() to correctly shutdown a subsystem manually (or
  call SDL_Quit() to force shutdown). If a subsystem is already loaded then
  this call will increase the ref-count and return.

  Consider reporting some basic metadata about your application before
  calling SDL_Init, using either SDL_SetAppMetadata() or
  SDL_SetAppMetadataProperty().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAppMetadata
  sa: SDL_SetAppMetadataProperty
  sa: SDL_InitSubSystem
  sa: SDL_Quit
  sa: SDL_SetMainReady
  sa: SDL_WasInit

  </details>

  **C implementation:** [SDL.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-584)

  Source: [SDL_init.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-181) · [LMX adapter: os.lm2:6805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6805) · [SDL_init.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-238) · [LMX adapter: os.lm2:6805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2aa61475695e0c60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Init](https://wiki.libsdl.org/SDL3/SDL_Init) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\Quit`](../../docs/core_catalog/bindings/os.lm2#L7944)

  Clean up all initialized subsystems.

  **Call shape [`SDL_Quit`](../../docs/core_catalog/bindings/os.lm2#L7944):**

  ```lm2
  os\sdl\Quit()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You should call this function even if you have already shutdown each
  initialized subsystem with SDL_QuitSubSystem(). It is safe to call this
  function even in the case of errors in initialization.

  You can use this function with atexit() to ensure that it is run when your
  application is shutdown, but it is not wise to do this from a library or
  other dynamically loaded code.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Init
  sa: SDL_QuitSubSystem

  </details>

  **C implementation:** [SDL.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-705)

  Source: [SDL_init.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-292) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_init.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-310) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67dc2ab451e17925).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Quit](https://wiki.libsdl.org/SDL3/SDL_Quit) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\WasInit`](../../docs/core_catalog/bindings/os.lm2#L6801)

  Get a mask of the specified subsystems which are currently initialized.

  **Result:** a mask of all initialized subsystems if `flags` is 0, otherwise it
  returns the initialization status of the specified subsystems.

  **Call shape [`SDL_WasInit`](../../docs/core_catalog/bindings/os.lm2#L6801):**

  ```lm2
  os\sdl\WasInit(input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Init
  sa: SDL_InitSubSystem

  </details>

  **C implementation:** [SDL.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-675)

  Source: [SDL_init.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-276) · [LMX adapter: os.lm2:6793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6793) · [SDL_init.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_init.h&lang=en#line-290) · [LMX adapter: os.lm2:6793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6793)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2714e745a6ad9e07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WasInit](https://wiki.libsdl.org/SDL3/SDL_WasInit) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\app_initialize`](../../docs/core_catalog/bindings/os.lm2#L1042)

  Set up an application with normalized argc, argv (and optionally env) in order to deal with platform-specific oddities, such as Win32 services, code pages and signals. This must be the first function called for any APR program. See apr_initialize() if this is a library consumer of apr. Otherwise, this call is identical to apr_initialize(), and must be closed with a call to apr_terminate() at the end of program execution.

  **Call shape [`apr_app_initialize`](../../docs/core_catalog/bindings/os.lm2#L1042):**

  ```lm2
  os\apr\app_initialize(input_argc input_argv input_env)
  ```

  Source: [apr_general.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-186) · [LMX adapter: os.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1030) · [apr_general.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-198) · [LMX adapter: os.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fce9271aefbeb732).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\initialize`](../../docs/core_catalog/bindings/os.lm2#L1417)

  Setup any APR internal data structures. This MUST be the first function called for any APR library. It is safe to call apr_initialize several times as long as apr_terminate() is called the same number of times. See apr_app_initialize() if this is an application, rather than a library consumer of apr.

  **Call shape [`apr_initialize`](../../docs/core_catalog/bindings/os.lm2#L1417):**

  ```lm2
  os\apr\initialize()
  ```

  **C implementation — source variants:** [netware/start.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Fstart.c&lang=en#line-135) · [unix/start.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fstart.c&lang=en#line-41) · [win32/start.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fstart.c&lang=en#line-170)

  Source: [apr_general.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-177) · [LMX adapter: os.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1409) · [apr_general.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-184) · [LMX adapter: os.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1409)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ec6699cedc87f849).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

  <a id="scenario-more_systems_apr_hash_pool"></a>
  **Store settings in an APR pool hash table**

  Create an APR pool and a hash table containing host and port settings. The pool groups the lifetime of the table’s internal allocations.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/seq.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/platform_extra_apr.lm2"

  MoreSystemsAprHashPool:
      return: int
      run:
          Standard\assert(os\apr\initialize() = AprNative\APR_SUCCESS())
          @os\memory\apr\apr_pool_t: pool := 0
          Standard\assert(os\memory\apr\pool_create_ex(@pool 0 0 0) = AprNative\APR_SUCCESS())
          @seq\apr\apr_hash_t: settings := seq\apr\hash_make(pool)
          Standard\assert(settings != 0)
          seq\apr\hash_set(settings "host" AprNative\APR_HASH_KEY_STRING() "localhost")
          seq\apr\hash_set(settings "port" AprNative\APR_HASH_KEY_STRING() "8080")
          Standard\assert(seq\apr\hash_count(settings) = 2)
          @char: port := seq\apr\hash_get(settings "port" AprNative\APR_HASH_KEY_STRING())
          Standard\assert(port != 0 && Standard\strcmp(port "8080") = 0)
          seq\apr\hash_set(settings "host" AprNative\APR_HASH_KEY_STRING() 0)
          Standard\assert(seq\apr\hash_count(settings) = 1 && seq\apr\hash_get(settings "host" AprNative\APR_HASH_KEY_STRING()) = 0)
          os\memory\apr\pool_destroy(pool)
          os\apr\terminate()
          Standard\puts("APR settings: port=8080; host removed")
          return: 0
  ```

  Lookup returns port=8080; setting host to NULL removes that key. Destroying the pool releases the table and its associated allocations.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apr_hash_pool.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apr_hash_pool.lm3&lang=en&ref=main#line-1)

- [`os\terminate`](../../docs/core_catalog/bindings/os.lm2#L1437)

  Tear down any APR internal data structures which aren't torn down automatically. apr_terminate must be called once for every call to apr_initialize() or apr_app_initialize(). An APR program must call this function at termination once it has stopped using APR services. The APR developers suggest using atexit(apr_terminate) to ensure this is called. When using APR from a language other than C that has problems with the calling convention, use apr_terminate2() instead.

  **Call shape [`apr_terminate`](../../docs/core_catalog/bindings/os.lm2#L1437):**

  ```lm2
  os\apr\terminate()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_terminate2

  </details>

  **C implementation — source variants:** [netware/start.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Fstart.c&lang=en#line-173) · [unix/start.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fstart.c&lang=en#line-76) · [win32/start.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fstart.c&lang=en#line-216)

  Source: [apr_general.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-202) · [LMX adapter: os.lm2:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1429) · [apr_general.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-213) · [LMX adapter: os.lm2:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1429)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e088ee009e819d70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\terminate2`](../../docs/core_catalog/bindings/os.lm2#L1446)

  Tear down any APR internal data structures which aren't torn down automatically, same as apr_terminate() An APR program must call either the apr_terminate() or apr_terminate2 function once it it has finished using APR services. The APR developers suggest using `atexit`(apr_terminate) to ensure this is done. apr_terminate2 exists to allow non-c language apps to tear down apr, while apr_terminate() is recommended from c language applications.

  **Call shape [`apr_terminate2`](../../docs/core_catalog/bindings/os.lm2#L1446):**

  ```lm2
  os\apr\terminate2()
  ```

  **C implementation — source variants:** [netware/start.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Fstart.c&lang=en#line-200) · [unix/start.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fstart.c&lang=en#line-86) · [win32/start.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fstart.c&lang=en#line-229)

  Source: [apr_general.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-215) · [LMX adapter: os.lm2:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1429) · [apr_general.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-224) · [LMX adapter: os.lm2:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1429)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0e010497c34f7c33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\affinity_init`](../../docs/core_catalog/bindings/os.lm2#L2853)

  IMPORTANT TODO(bill): This gbAffinity stuff for linux needs be improved a lot! NOTE(zangent): I have to read /proc/cpuinfo to get the number of threads per core.

  **Call shape [`gb_affinity_init`](../../docs/core_catalog/bindings/os.lm2#L2853):**

  ```lm2
  os\gb\affinity_init(input_a)
  ```

  **Implementation in header — source variants:** [gb.h:4951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4951) · [LMX adapter: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2842) · [gb.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5027) · [LMX adapter: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2842) · [gb.h:5085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5085) · [LMX adapter: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2842)

  Source: [gb.h:5081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5081) · [LMX adapter: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2842) · [gb.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1049) · [LMX adapter: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2842)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1322e1ba75833e44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1049 (gb: gb_affinity_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1049) · [LMX adapter: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2842)

- [`os\affinity_set`](../../docs/core_catalog/bindings/os.lm2#L2582)

  **Call shape [`gb_affinity_set`](../../docs/core_catalog/bindings/os.lm2#L2582):**

  ```lm2
  os\gb\affinity_set(input_a input_core input_thread)
  ```

  **Implementation in header — source variants:** [gb.h:5005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5005) · [LMX adapter: os.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2573) · [gb.h:5059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5059) · [LMX adapter: os.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2573) · [gb.h:5155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5155) · [LMX adapter: os.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2573)

  Source: [gb.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1051) · [LMX adapter: os.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2573)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d5eef3bb6c109d34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1051 (gb: gb_affinity_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1051) · [LMX adapter: os.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2573)

- [`os\affinity_thread_count_for_core`](../../docs/core_catalog/bindings/os.lm2#L2568)

  **Call shape [`gb_affinity_thread_count_for_core`](../../docs/core_catalog/bindings/os.lm2#L2568):**

  ```lm2
  os\gb\affinity_thread_count_for_core(input_a input_core)
  ```

  **Implementation in header — source variants:** [gb.h:5021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5021) · [LMX adapter: os.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2561) · [gb.h:5075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5075) · [LMX adapter: os.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2561) · [gb.h:5159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5159) · [LMX adapter: os.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2561)

  Source: [gb.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1052) · [LMX adapter: os.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2561)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3fc1e303bcbf1768).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1052 (gb: gb_affinity_thread_count_for_core)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1052) · [LMX adapter: os.lm2:2561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2561)

### LDAP directories

LDAP provides access to a directory such as an organisation’s address book. Prepare an APR memory pool and specify the host `hostname`, port `portno` and security mode `secure`. The `ldap_init` method writes the connection handle to the location given by `ldap`.

You can now read or change connection options. The `option` number determines the value type. When writing, `invalue` points to the new value. When reading, `outvalue` points to its destination. Details returned through `result_err` remain valid for the lifetime of `pool`.

- [`os\apr_util\ldap_get_option`](../../docs/core_catalog/bindings/typed/os.lm2#L68)

  Reads an LDAP session option into caller-provided storage.

  **Call shape [`ldap_get_option`](../../docs/core_catalog/bindings/typed/os.lm2#L68):**

  ```lm2
  os\apr_util\ldap_get_option(input_pool input_ldap input_option input_outvalue input_result_err)
  ```

  <a id="worked-capi_4aaa1548f62a4f22"></a>
  **LMX example · `ldap_get_option`**

  Read the protocol version of an active OpenLDAP session. Option code 0x0011 denotes LDAP_OPT_PROTOCOL_VERSION.

  ```lm2
  int: version := 0
  @os\apr_util\apr_ldap_err_t: detail
  int: status := os\apr_util\ldap_get_option(pool ldap 0x0011, @version, @detail)
  int: usesV3 := status = 0 && version = 3
  ```

  A successful read on an LDAP version 3 session gives 1. On error inspect detail for diagnostics.

  **C implementation** [apr_ldap_option.c:51 (apr_ldap_get_option)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4aaa1548f62a4f22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_info`](../../docs/core_catalog/bindings/typed/os.lm2#L103)

  Reports the LDAP toolkit in the reason field of the returned record.

  **Call shape [`ldap_info`](../../docs/core_catalog/bindings/typed/os.lm2#L103):**

  ```lm2
  os\apr_util\ldap_info(input_pool input_result_err)
  ```

  <a id="worked-capi_4b413b6d75915493"></a>
  **LMX example · `ldap_info`**

  Find the LDAP toolkit used by this build. Supply an active APR memory pool and storage for the returned pointer.

  ```lm2
  @os\apr_util\apr_ldap_err_t: info
  int: status := os\apr_util\ldap_info(pool, @info)
  int: ready := status = 0 && info != 0
  ```

  On success the reason field names the toolkit. Read it before clearing the pool.

  **C implementation** [apr_ldap_init.c:203 (apr_ldap_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-203)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4b413b6d75915493).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_init`](../../docs/core_catalog/bindings/typed/os.lm2#L56)

  Initializes an LDAP connection handle for the given host, port and security mode.

  **Call shape [`ldap_init`](../../docs/core_catalog/bindings/typed/os.lm2#L56):**

  ```lm2
  os\apr_util\ldap_init(input_pool input_ldap input_hostname input_portno input_secure input_result_err)
  ```

  <a id="worked-capi_48c47bb17372a2ab"></a>
  **LMX example · `ldap_init`**

  Prepare a connection to the server named by the C string host. For LDAP over TLS select port 636 and mode APR_LDAP_SSL, code 1.

  ```lm2
  @os\apr_util\LDAP: connection
  @os\apr_util\apr_ldap_err_t: detail
  int: status := os\apr_util\ldap_init(pool, @connection, host 636 1, @detail)
  ```

  Status 0 means the handle is ready. Authentication with the directory is a separate step.

  **C implementation** [apr_ldap_init.c:147 (apr_ldap_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_48c47bb17372a2ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_rebind_init`](../../docs/core_catalog/bindings/typed/os.lm2#L76)

  Initializes the lock that protects the table of credentials for following LDAP referrals.

  **Call shape [`ldap_rebind_init`](../../docs/core_catalog/bindings/typed/os.lm2#L76):**

  ```lm2
  os\apr_util\ldap_rebind_init(input_pool)
  ```

  <a id="worked-capi_4d00e96a31030c5e"></a>
  **LMX example · `ldap_rebind_init`**

  A directory may refer a client to a different server. Prepare the reauthentication table before starting worker threads.

  ```lm2
  os\apr_util\apr_status_t: status := os\apr_util\ldap_rebind_init(servicePool)
  int: ready := status = 0
  ```

  Zero means success. Keep servicePool alive for as long as workers use the table.

  **C implementation** [apr_ldap_rebind.c:76 (apr_ldap_rebind_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4d00e96a31030c5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_set_option`](../../docs/core_catalog/bindings/typed/os.lm2#L115)

  Sets the selected LDAP session option.

  **Call shape [`ldap_set_option`](../../docs/core_catalog/bindings/typed/os.lm2#L115):**

  ```lm2
  os\apr_util\ldap_set_option(input_pool input_ldap input_option input_invalue input_result_err)
  ```

  <a id="worked-capi_2d6016c025484b8a"></a>
  **LMX example · `ldap_set_option`**

  Select protocol version 3 for an existing OpenLDAP session. Pass the address of 3 for option LDAP_OPT_PROTOCOL_VERSION.

  ```lm2
  int: version := 3
  @os\apr_util\apr_ldap_err_t: detail
  int: status := os\apr_util\ldap_set_option(pool ldap 0x0011, @version, @detail)
  ```

  Status 0 means the session accepted the selected version. On failure check the reason reported through detail.

  **C implementation** [apr_ldap_option.c:89 (apr_ldap_set_option)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=en#line-89)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2d6016c025484b8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_ssl_deinit`](../../docs/core_catalog/bindings/typed/os.lm2#L83)

  Releases resources allocated by the secure LDAP initializer.

  **Call shape [`ldap_ssl_deinit`](../../docs/core_catalog/bindings/typed/os.lm2#L83):**

  ```lm2
  os\apr_util\ldap_ssl_deinit()
  ```

  <a id="worked-capi_91fcfa5753909a00"></a>
  **LMX example · `ldap_ssl_deinit`**

  Close all LDAP connections before restarting the service, then finish using its TLS subsystem.

  ```lm2
  int: status := os\apr_util\ldap_ssl_deinit()
  int: finished := status = 0
  ```

  On success finished is 1. Platforms that need no separate cleanup also return status 0.

  **C implementation** [apr_ldap_init.c:116 (apr_ldap_ssl_deinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_91fcfa5753909a00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\apr_util\ldap_ssl_init`](../../docs/core_catalog/bindings/typed/os.lm2#L94)

  Initializes secure LDAP connections using the specified certificate settings.

  **Call shape [`ldap_ssl_init`](../../docs/core_catalog/bindings/typed/os.lm2#L94):**

  ```lm2
  os\apr_util\ldap_ssl_init(input_pool input_cert_auth_file input_cert_file_type input_result_err)
  ```

  <a id="worked-capi_7a3cacdf1c29c9b0"></a>
  **LMX example · `ldap_ssl_init`**

  Initialize LDAP support for TLS without supplying a certificate file at this stage. File type 0 leaves the format unspecified.

  ```lm2
  @os\apr_util\apr_ldap_err_t: detail
  int: status := os\apr_util\ldap_ssl_init(pool 0 0, @detail)
  int: initialized := status = 0
  ```

  Status 0 confirms initialization. Server certificate verification also requires trusted certificate authorities.

  **C implementation** [apr_ldap_init.c:59 (apr_ldap_ssl_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-59)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7a3cacdf1c29c9b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Ordered storage and lookup

A skip list retains elements under a comparison order and supports lookup, insertion and deletion.

| Arguments | Purpose and use |
| --- | --- |
| `sl`, `p`, `to` | Sl is the skiplist; init creates it in pool p, and preheight takes integer to. |
| `XXX1`, `XXX2`, `myfree` | XXX1/XXX2 are APR comparator functions for element order and lookup; myfree is called for a released element. |

- [`os\skiplist_destroy`](../../docs/core_catalog/bindings/os.lm2#L703)

  Remove each element from the skip list.

  **Call shape [`apr_skiplist_destroy`](../../docs/core_catalog/bindings/os.lm2#L703):**

  ```lm2
  os\apr\skiplist_destroy(input_sl input_myfree)
  ```

  **C implementation:** [apr_skiplist.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-825)

  Source: [apr_skiplist.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-312) · [LMX adapter: os.lm2:696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-696) · [apr_skiplist.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-317) · [LMX adapter: os.lm2:696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-696)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a05e3436021b76ad).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_init`](../../docs/core_catalog/bindings/os.lm2#L1259)

  Allocate a new skip list Unlike most APR functions, a pool is optional. If no pool is provided, the C standard library heap functions will be used instead.

  **Call shape [`apr_skiplist_init`](../../docs/core_catalog/bindings/os.lm2#L1259):**

  ```lm2
  os\apr\skiplist_init(input_sl input_p)
  ```

  **C implementation:** [apr_skiplist.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-239)

  Source: [apr_skiplist.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-90) · [LMX adapter: os.lm2:1250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1250) · [apr_skiplist.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-97) · [LMX adapter: os.lm2:1250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1250)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_21ca28a32df250ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_set_compare`](../../docs/core_catalog/bindings/os.lm2#L678)

  Set the comparison functions to be used for searching the skip list. If existing comparison functions are being replaced, the index will be replaced during this call. That is a potentially expensive operation.

  **Call shape [`apr_skiplist_set_compare`](../../docs/core_catalog/bindings/os.lm2#L678):**

  ```lm2
  os\apr\skiplist_set_compare(input_sl input_XXX1 input_XXX2)
  ```

  **C implementation:** [apr_skiplist.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-258)

  Source: [apr_skiplist.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-99) · [LMX adapter: os.lm2:659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-659) · [apr_skiplist.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-109) · [LMX adapter: os.lm2:659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-659)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d4d62e9ce62635d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_set_preheight`](../../docs/core_catalog/bindings/os.lm2#L724)

  Set a predefined maximum height for the skip list.

  **Call shape [`apr_skiplist_set_preheight`](../../docs/core_catalog/bindings/os.lm2#L724):**

  ```lm2
  os\apr\skiplist_set_preheight(input_sl input_to)
  ```

  <a id="worked-capi_b22f932a198d4d51"></a>
  **LMX example · `apr_skiplist_set_preheight`**

  Call `skiplist_set_preheight` only after a settings change.

  ```lm2
  if: settingsChanged
      os\apr\skiplist_set_preheight(sl to)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  Set a predefined maximum height for the skip list. When a preheight is used, the height of each inserted element is computed randomly up to this preheight instead of the current skip list's height plus one used by the default implementation. Using a preheight can probably ensure more fairness with long living elements (since with an adaptative height, former elements may have been created with a low height, hence a longest path to reach them while the skip list grows). On the other hand, the default behaviour (preheight <= 0) with a growing and decreasing maximum height is more adaptative/suitable for short living values.

  note: Should be called before any insertion/add.

  </details>

  **C implementation:** [apr_skiplist.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-815)

  Source: [apr_skiplist.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-352) · [LMX adapter: os.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-715) · [apr_skiplist.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-366) · [LMX adapter: os.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b22f932a198d4d51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Characters, strings and conversions

Supporting functions compare and convert textual values.

`a` is the gbAffinity whose resources are released by gb_affinity_destroy.

- [`os\affinity_destroy`](../../docs/core_catalog/bindings/os.lm2#L2846)

  **Call shape [`gb_affinity_destroy`](../../docs/core_catalog/bindings/os.lm2#L2846):**

  ```lm2
  os\gb\affinity_destroy(input_a)
  ```

  <a id="worked-capi_2f9649307cb2c4d9"></a>
  **LMX example · `gb_affinity_destroy`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      os\gb\affinity_destroy(a)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `affinity_destroy`.

  **Implementation in header — source variants:** [gb.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5000) · [LMX adapter: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2842) · [gb.h:5055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5055) · [LMX adapter: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2842) · [gb.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5151) · [LMX adapter: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2842)

  Source: [gb.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1050) · [LMX adapter: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2842)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2f9649307cb2c4d9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1050 (gb: gb_affinity_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1050) · [LMX adapter: os.lm2:2842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2842)

### Byte and low-level operations

Methods transform values, addresses and memory ranges used by system services.

`mask` is a 64-bit integer; the result is its number of set bits.

- [`os\count_set_bits`](../../docs/core_catalog/bindings/os.lm2#L3018)

  **Call shape [`gb_count_set_bits`](../../docs/core_catalog/bindings/os.lm2#L3018):**

  ```lm2
  os\gb\count_set_bits(input_mask)
  ```

  <a id="worked-capi_4d253ce1e719ffe9"></a>
  **LMX example · `gb_count_set_bits`**

  Collect the inputs of `count_set_bits` in one method description.

  ```lm2
  ReadCountSetBits:
      os\gb\u64: mask
      return: os\gb\isize
      run:
          return: os\gb\count_set_bits(mask)
  ```

  Calling `run` yields a `isize` value that another method of the same input type can receive.

  **Implementation in header:** [gb.h:9020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9020) · [LMX adapter: os.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3013)

  Source: [gb.h:2157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2157) · [LMX adapter: os.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3013)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_4d253ce1e719ffe9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2157 (gb: gb_count_set_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2157) · [LMX adapter: os.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3013)

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

`s` is a gbScratchMemory; `start` and `size` supply an external memory region and its byte length for the scratch allocator.

- [`os\scratch_memory_init`](../../docs/core_catalog/bindings/os.lm2#L2747)

  **Call shape [`gb_scratch_memory_init`](../../docs/core_catalog/bindings/os.lm2#L2747):**

  ```lm2
  os\gb\scratch_memory_init(input_s input_start input_size)
  ```

  <a id="worked-capi_383a53f98977704b"></a>
  **LMX example · `gb_scratch_memory_init`**

  Call `scratch_memory_init` only after a settings change.

  ```lm2
  if: settingsChanged
      os\gb\scratch_memory_init(s start size)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [gb.h:5699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5699) · [LMX adapter: os.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2738)

  Source: [gb.h:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1283) · [LMX adapter: os.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2738)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_383a53f98977704b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1283 (gb: gb_scratch_memory_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1283) · [LMX adapter: os.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2738)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

`modes` is an output gbVideoMode array, and `max_mode_count` is its element capacity. Get_fullscreen_modes returns the number of written modes; get_desktop takes no arguments and returns the desktop mode.

- [`os\video_mode_get_desktop`](../../docs/core_catalog/bindings/os.lm2#L2795)

  **Call shape [`gb_video_mode_get_desktop`](../../docs/core_catalog/bindings/os.lm2#L2795):**

  ```lm2
  os\gb\video_mode_get_desktop()
  ```

  <a id="worked-capi_8279e7a9a52a15c4"></a>
  **LMX example · `gb_video_mode_get_desktop`**

  Collect the inputs of `video_mode_get_desktop` in one method description.

  ```lm2
  ReadVideoModeGetDesktop:
      return: os\gb\gbVideoMode
      run:
          return: os\gb\video_mode_get_desktop()
  ```

  Calling `run` yields a `gbVideoMode` value that another method of the same input type can receive.

  **Implementation in header — source variants:** [gb.h:9941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9941) · [LMX adapter: os.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2790) · [gb.h:10728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10728) · [LMX adapter: os.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2790)

  Source: [gb.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2497) · [LMX adapter: os.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2790)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8279e7a9a52a15c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2497 (gb: gb_video_mode_get_desktop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2497) · [LMX adapter: os.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2790)

- [`os\video_mode_get_fullscreen_modes`](../../docs/core_catalog/bindings/os.lm2#L2759)

  **Call shape [`gb_video_mode_get_fullscreen_modes`](../../docs/core_catalog/bindings/os.lm2#L2759):**

  ```lm2
  os\gb\video_mode_get_fullscreen_modes(input_modes input_max_mode_count)
  ```

  **Implementation in header — source variants:** [gb.h:9947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9947) · [LMX adapter: os.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2752) · [gb.h:10736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10736) · [LMX adapter: os.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2752)

  Source: [gb.h:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2498) · [LMX adapter: os.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2752)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_977c0a6eaee9a684).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2498 (gb: gb_video_mode_get_fullscreen_modes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2498) · [LMX adapter: os.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2752)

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

  **Call form `SDL_Log`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  ... additional parameters matching % tokens in the `fmt` string, if
  any.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LogCritical
  sa: SDL_LogDebug
  sa: SDL_LogError
  sa: SDL_LogInfo
  sa: SDL_LogMessage
  sa: SDL_LogMessageV
  sa: SDL_LogTrace
  sa: SDL_LogVerbose
  sa: SDL_LogWarn

  </details>

  **C implementation:** [SDL_log.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-493)

  Source: [SDL_log.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-227) · [LMX description: platform_extra_sdl3.lmx:5585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5585) · [SDL_log.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-248) · [LMX description: platform_extra_sdl3.lmx:5585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5585)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03319629d92a113e).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Log](https://wiki.libsdl.org/SDL3/SDL_Log) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogCritical`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbe0efbfd7bde1a3)

  Log a message with SDL_LOG_PRIORITY_CRITICAL.

  **Call form `SDL_LogCritical`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  ... additional parameters matching % tokens in the **fmt** string,
  if any.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Log
  sa: SDL_LogDebug
  sa: SDL_LogError
  sa: SDL_LogInfo
  sa: SDL_LogMessage
  sa: SDL_LogMessageV
  sa: SDL_LogTrace
  sa: SDL_LogVerbose
  sa: SDL_LogWarn

  </details>

  **C implementation:** [SDL_log.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-556)

  Source: [SDL_log.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-393) · [LMX description: platform_extra_sdl3.lmx:5586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5586) · [SDL_log.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-415) · [LMX description: platform_extra_sdl3.lmx:5586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5586)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbe0efbfd7bde1a3).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LogCritical](https://wiki.libsdl.org/SDL3/SDL_LogCritical) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogDebug`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7c83708eee6fea1)

  Log a message with SDL_LOG_PRIORITY_DEBUG.

  **Call form `SDL_LogDebug`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  ... additional parameters matching % tokens in the **fmt** string,
  if any.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Log
  sa: SDL_LogCritical
  sa: SDL_LogError
  sa: SDL_LogInfo
  sa: SDL_LogMessage
  sa: SDL_LogMessageV
  sa: SDL_LogTrace
  sa: SDL_LogVerbose
  sa: SDL_LogWarn

  </details>

  **C implementation:** [SDL_log.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-520)

  Source: [SDL_log.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-297) · [LMX description: platform_extra_sdl3.lmx:5587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5587) · [SDL_log.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-319) · [LMX description: platform_extra_sdl3.lmx:5587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7c83708eee6fea1).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LogDebug](https://wiki.libsdl.org/SDL3/SDL_LogDebug) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogInfo`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b17672d9fdc60ce9)

  Log a message with SDL_LOG_PRIORITY_INFO.

  **Call form `SDL_LogInfo`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  ... additional parameters matching % tokens in the **fmt** string,
  if any.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Log
  sa: SDL_LogCritical
  sa: SDL_LogDebug
  sa: SDL_LogError
  sa: SDL_LogMessage
  sa: SDL_LogMessageV
  sa: SDL_LogTrace
  sa: SDL_LogVerbose
  sa: SDL_LogWarn

  </details>

  **C implementation:** [SDL_log.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-529)

  Source: [SDL_log.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-321) · [LMX description: platform_extra_sdl3.lmx:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5591) · [SDL_log.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-343) · [LMX description: platform_extra_sdl3.lmx:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5591)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b17672d9fdc60ce9).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LogInfo](https://wiki.libsdl.org/SDL3/SDL_LogInfo) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogMessage`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a2aaec18f6532e8)

  Log a message with the specified category and priority.

  **Call form `SDL_LogMessage`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  ... additional parameters matching % tokens in the **fmt** string,
  if any.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Log
  sa: SDL_LogCritical
  sa: SDL_LogDebug
  sa: SDL_LogError
  sa: SDL_LogInfo
  sa: SDL_LogMessageV
  sa: SDL_LogTrace
  sa: SDL_LogVerbose
  sa: SDL_LogWarn

  </details>

  **C implementation:** [SDL_log.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-565)

  Source: [SDL_log.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-417) · [LMX description: platform_extra_sdl3.lmx:5592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5592) · [SDL_log.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-440) · [LMX description: platform_extra_sdl3.lmx:5592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5592)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a2aaec18f6532e8).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LogMessage](https://wiki.libsdl.org/SDL3/SDL_LogMessage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogMessageV`](../../docs/core_catalog/bindings/os.lm2#L7408)

  Log a message with the specified category and priority.

  **Call shape [`SDL_LogMessageV`](../../docs/core_catalog/bindings/os.lm2#L7408):**

  ```lm2
  os\sdl\LogMessageV(input_category input_priority input_fmt input_ap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Log
  sa: SDL_LogCritical
  sa: SDL_LogDebug
  sa: SDL_LogError
  sa: SDL_LogInfo
  sa: SDL_LogMessage
  sa: SDL_LogTrace
  sa: SDL_LogVerbose
  sa: SDL_LogWarn

  </details>

  **C implementation:** [SDL_log.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-587)

  Source: [SDL_log.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-444) · [LMX adapter: os.lm2:7397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7397) · [SDL_log.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-466) · [LMX adapter: os.lm2:7397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7397)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07e152253befec32).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LogMessageV](https://wiki.libsdl.org/SDL3/SDL_LogMessageV) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogTrace`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acd777fbb0962b24)

  Log a message with SDL_LOG_PRIORITY_TRACE.

  **Call form `SDL_LogTrace`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  ... additional parameters matching % tokens in the **fmt** string,
  if any.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Log
  sa: SDL_LogCritical
  sa: SDL_LogDebug
  sa: SDL_LogError
  sa: SDL_LogInfo
  sa: SDL_LogMessage
  sa: SDL_LogMessageV
  sa: SDL_LogVerbose
  sa: SDL_LogWarn

  </details>

  **C implementation:** [SDL_log.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-502)

  Source: [SDL_log.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-250) · [LMX description: platform_extra_sdl3.lmx:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5599) · [SDL_log.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-272) · [LMX description: platform_extra_sdl3.lmx:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5599)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acd777fbb0962b24).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LogTrace](https://wiki.libsdl.org/SDL3/SDL_LogTrace) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogVerbose`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93c5a19e10c5e37e)

  Log a message with SDL_LOG_PRIORITY_VERBOSE.

  **Call form `SDL_LogVerbose`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  ... additional parameters matching % tokens in the **fmt** string,
  if any.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Log
  sa: SDL_LogCritical
  sa: SDL_LogDebug
  sa: SDL_LogError
  sa: SDL_LogInfo
  sa: SDL_LogMessage
  sa: SDL_LogMessageV
  sa: SDL_LogWarn

  </details>

  **C implementation:** [SDL_log.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-511)

  Source: [SDL_log.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-274) · [LMX description: platform_extra_sdl3.lmx:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5600) · [SDL_log.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-295) · [LMX description: platform_extra_sdl3.lmx:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5600)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93c5a19e10c5e37e).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LogVerbose](https://wiki.libsdl.org/SDL3/SDL_LogVerbose) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogWarn`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79b174b0ec5c4b5b)

  Log a message with SDL_LOG_PRIORITY_WARN.

  **Call form `SDL_LogWarn`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  ... additional parameters matching % tokens in the **fmt** string,
  if any.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Log
  sa: SDL_LogCritical
  sa: SDL_LogDebug
  sa: SDL_LogError
  sa: SDL_LogInfo
  sa: SDL_LogMessage
  sa: SDL_LogMessageV
  sa: SDL_LogTrace
  sa: SDL_LogVerbose

  </details>

  **C implementation:** [SDL_log.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-538)

  Source: [SDL_log.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-345) · [LMX description: platform_extra_sdl3.lmx:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5601) · [SDL_log.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-367) · [LMX description: platform_extra_sdl3.lmx:5601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5601)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79b174b0ec5c4b5b).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LogWarn](https://wiki.libsdl.org/SDL3/SDL_LogWarn) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetNumLogicalCPUCores`](../../docs/core_catalog/bindings/os.lm2#L7677)

  Get the number of logical CPU cores available.

  **Result:** the total number of logical CPU cores. On CPUs that include
  technologies such as hyperthreading, the number of logical cores
  may be more than the number of physical cores.

  **Call shape [`SDL_GetNumLogicalCPUCores`](../../docs/core_catalog/bindings/os.lm2#L7677):**

  ```lm2
  os\sdl\GetNumLogicalCPUCores()
  ```

  <a id="worked-capi_9d9cdddf02e8d36c"></a>
  **LMX example · `SDL_GetNumLogicalCPUCores`**

  Compare the result of `GetNumLogicalCPUCores` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := os\sdl\GetNumLogicalCPUCores()
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_cpuinfo.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcpuinfo%2FSDL_cpuinfo.c&lang=en#line-633)

  Source: [SDL_cpuinfo.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-62) · [LMX adapter: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7655) · [SDL_cpuinfo.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_cpuinfo.h&lang=en#line-73) · [LMX adapter: os.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d9cdddf02e8d36c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumLogicalCPUCores](https://wiki.libsdl.org/SDL3/SDL_GetNumLogicalCPUCores) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7123)

  Get the priority of a particular log category.

  **Result:** the SDL_LogPriority for the requested category.

  **Call shape [`SDL_GetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7123):**

  ```lm2
  os\sdl\GetLogPriority(input_category)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetLogPriority

  </details>

  **C implementation:** [SDL_log.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-238)

  Source: [SDL_log.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-174) · [LMX adapter: os.lm2:7116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7116) · [SDL_log.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-186) · [LMX adapter: os.lm2:7116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ab35f1945c1cf10).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetLogPriority](https://wiki.libsdl.org/SDL3/SDL_GetLogPriority) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7392)

  Set the priority of a particular log category.

  **Call shape [`SDL_SetLogPriority`](../../docs/core_catalog/bindings/os.lm2#L7392):**

  ```lm2
  os\sdl\SetLogPriority(input_category input_priority)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetLogPriority
  sa: SDL_ResetLogPriorities
  sa: SDL_SetLogPriorities

  </details>

  **C implementation:** [SDL_log.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-206)

  Source: [SDL_log.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-158) · [LMX adapter: os.lm2:7385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7385) · [SDL_log.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-172) · [LMX adapter: os.lm2:7385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7385)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c9a339abddbdc0d).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetLogPriority](https://wiki.libsdl.org/SDL3/SDL_SetLogPriority) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLogPriorityPrefix`](../../docs/core_catalog/bindings/os.lm2#L7165)

  Set the text prepended to log messages of a given priority.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetLogPriorityPrefix`](../../docs/core_catalog/bindings/os.lm2#L7165):**

  ```lm2
  os\sdl\SetLogPriorityPrefix(input_priority input_prefix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  By default SDL_LOG_PRIORITY_INFO and below have no prefix, and
  SDL_LOG_PRIORITY_WARN and higher have a prefix showing their priority, e.g.
  "WARNING: ".

  This function makes a copy of its string argument, **prefix**, so it is not
  necessary to keep the value of **prefix** alive after the call returns.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetLogPriorities
  sa: SDL_SetLogPriority

  </details>

  **C implementation:** [SDL_log.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-464)

  Source: [SDL_log.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-202) · [LMX adapter: os.lm2:7156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7156) · [SDL_log.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-225) · [LMX adapter: os.lm2:7156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7156)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae4227a432913277).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetLogPriorityPrefix](https://wiki.libsdl.org/SDL3/SDL_SetLogPriorityPrefix) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\ClearError`](../../docs/core_catalog/bindings/os.lm2#L7708)

  Clear any previous error message for this thread.

  **Result:** true.

  **Call shape [`SDL_ClearError`](../../docs/core_catalog/bindings/os.lm2#L7708):**

  ```lm2
  os\sdl\ClearError()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetError
  sa: SDL_SetError

  </details>

  **C implementation:** [SDL_error.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_error.c&lang=en#line-102)

  Source: [SDL_error.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=en#line-160) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_error.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=en#line-172) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee181ac0f24ca426).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ClearError](https://wiki.libsdl.org/SDL3/SDL_ClearError) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetError`](../../docs/core_catalog/bindings/os.lm2#L7645)

  Retrieve a message about the last error that occurred on the current thread.

  **Result:** a message with information about the specific error that occurred,
  or an empty string if there hasn't been an error message set since
  the last call to SDL_ClearError().

  **Call shape [`SDL_GetError`](../../docs/core_catalog/bindings/os.lm2#L7645):**

  ```lm2
  os\sdl\GetError()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is possible for multiple errors to occur before calling SDL_GetError().
  Only the last error is returned.

  The message is only applicable when an SDL function has signaled an error.
  You must check the return values of SDL function calls to determine when to
  appropriately call SDL_GetError(). You should *not* use the results of
  SDL_GetError() to decide if an error has occurred! Sometimes SDL will set
  an error string even when reporting success.

  SDL will *not* clear the error string for successful API calls. You *must*
  check return values for failure cases before you can assume the error
  string applies.

  Error strings are set per-thread, so an error set in a different thread
  will not interfere with the current thread's operation.

  The returned value is a thread-local string which will remain valid until
  the current thread's error string is changed. The caller should make a copy
  if the value is needed after the next SDL API call.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ClearError
  sa: SDL_SetError

  </details>

  **C implementation:** [SDL_error.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_error.c&lang=en#line-83)

  Source: [SDL_error.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=en#line-123) · [LMX adapter: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7614) · [SDL_error.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=en#line-158) · [LMX adapter: os.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58a362bedd3f6501).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetError](https://wiki.libsdl.org/SDL3/SDL_GetError) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\LogError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e03aba7bf5e45f79)

  Log a message with SDL_LOG_PRIORITY_ERROR.

  **Call form `SDL_LogError`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  ... additional parameters matching % tokens in the **fmt** string,
  if any.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Log
  sa: SDL_LogCritical
  sa: SDL_LogDebug
  sa: SDL_LogInfo
  sa: SDL_LogMessage
  sa: SDL_LogMessageV
  sa: SDL_LogTrace
  sa: SDL_LogVerbose
  sa: SDL_LogWarn

  </details>

  **C implementation:** [SDL_log.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-547)

  Source: [SDL_log.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-369) · [LMX description: platform_extra_sdl3.lmx:5588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5588) · [SDL_log.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-391) · [LMX description: platform_extra_sdl3.lmx:5588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5588)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e03aba7bf5e45f79).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LogError](https://wiki.libsdl.org/SDL3/SDL_LogError) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\OutOfMemory`](../../docs/core_catalog/bindings/os.lm2#L7848)

  Set an error indicating that memory allocation failed.

  **Result:** false.

  **Call shape [`SDL_OutOfMemory`](../../docs/core_catalog/bindings/os.lm2#L7848):**

  ```lm2
  os\sdl\OutOfMemory()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function does not do any memory allocation.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_error.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_error.c&lang=en#line-113)

  Source: [SDL_error.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=en#line-110) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701) · [SDL_error.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_error.h&lang=en#line-121) · [LMX adapter: os.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0751845f66631d7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OutOfMemory](https://wiki.libsdl.org/SDL3/SDL_OutOfMemory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetDefaultLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7590)

  Get the default log output function.

  **Result:** the default log output callback. It should be called with NULL for
  the userdata argument.

  **Call shape [`SDL_GetDefaultLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7590):**

  ```lm2
  os\sdl\GetDefaultLogOutputFunction()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetLogOutputFunction
  sa: SDL_GetLogOutputFunction

  </details>

  **C implementation:** [SDL_log.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-812)

  Source: [SDL_log.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-487) · [LMX adapter: os.lm2:7583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7583) · [SDL_log.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-500) · [LMX adapter: os.lm2:7583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7583)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98b82d2ba78262eb).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDefaultLogOutputFunction](https://wiki.libsdl.org/SDL3/SDL_GetDefaultLogOutputFunction) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\GetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7512)

  Get the current log output function.

  **Call shape [`SDL_GetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7512):**

  ```lm2
  os\sdl\GetLogOutputFunction(input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDefaultLogOutputFunction
  sa: SDL_SetLogOutputFunction

  </details>

  **C implementation:** [SDL_log.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-817)

  Source: [SDL_log.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-502) · [LMX adapter: os.lm2:7505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7505) · [SDL_log.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-517) · [LMX adapter: os.lm2:7505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7505)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c49dc98dcd21b67e).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetLogOutputFunction](https://wiki.libsdl.org/SDL3/SDL_GetLogOutputFunction) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\ResetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L7956)

  Reset all priorities to default.

  **Call shape [`SDL_ResetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L7956):**

  ```lm2
  os\sdl\ResetLogPriorities()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is called by SDL_Quit().

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetLogPriorities
  sa: SDL_SetLogPriority

  </details>

  **C implementation:** [SDL_log.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-376)

  Source: [SDL_log.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-188) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891) · [SDL_log.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-200) · [LMX adapter: os.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d24cc31ddcd3450).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ResetLogPriorities](https://wiki.libsdl.org/SDL3/SDL_ResetLogPriorities) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7151)

  Replace the default log output function with one of your own.

  **Call shape [`SDL_SetLogOutputFunction`](../../docs/core_catalog/bindings/os.lm2#L7151):**

  ```lm2
  os\sdl\SetLogOutputFunction(input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDefaultLogOutputFunction
  sa: SDL_GetLogOutputFunction

  </details>

  **C implementation:** [SDL_log.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-831)

  Source: [SDL_log.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-519) · [LMX adapter: os.lm2:7144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7144) · [SDL_log.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-532) · [LMX adapter: os.lm2:7144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-7144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b05f6f68c14bc14).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetLogOutputFunction](https://wiki.libsdl.org/SDL3/SDL_SetLogOutputFunction) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\SetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L6858)

  Set the priority of all log categories.

  **Call shape [`SDL_SetLogPriorities`](../../docs/core_catalog/bindings/os.lm2#L6858):**

  ```lm2
  os\sdl\SetLogPriorities(input_priority)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ResetLogPriorities
  sa: SDL_SetLogPriority

  </details>

  **C implementation:** [SDL_log.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_log.c&lang=en#line-190)

  Source: [SDL_log.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-144) · [LMX adapter: os.lm2:6853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6853) · [SDL_log.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_log.h&lang=en#line-156) · [LMX adapter: os.lm2:6853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6853)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e94b0f8a8ae2ac9).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetLogPriorities](https://wiki.libsdl.org/SDL3/SDL_SetLogPriorities) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`os\dynamic_fn_register`](../../docs/core_catalog/bindings/os.lm2#L1904)

  **Call shape [`apr_dynamic_fn_register`](../../docs/core_catalog/bindings/os.lm2#L1904):**

  ```lm2
  os\apr_util\dynamic_fn_register(input_szName input_pfn)
  ```

  **C implementation:** [apr_hooks.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-384)

  Source: [apr_optional.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=en#line-60) · [LMX adapter: os.lm2:1898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1898) · [apr_optional.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=en#line-61) · [LMX adapter: os.lm2:1898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f8d951be2bf15aaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\dynamic_fn_retrieve`](../../docs/core_catalog/bindings/os.lm2#L1837)

  Private function! DO NOT USE!

  **Call shape [`apr_dynamic_fn_retrieve`](../../docs/core_catalog/bindings/os.lm2#L1837):**

  ```lm2
  os\apr_util\dynamic_fn_retrieve(input_szName)
  ```

  **C implementation:** [apr_hooks.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-373)

  Source: [apr_optional.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=en#line-75) · [LMX adapter: os.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1831) · [apr_optional.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=en#line-78) · [LMX adapter: os.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1831)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_574657af30eabda2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\generate_random_bytes`](../../docs/core_catalog/bindings/os.lm2#L1396)

  Generate random bytes.

  **Call shape [`apr_generate_random_bytes`](../../docs/core_catalog/bindings/os.lm2#L1396):**

  ```lm2
  os\apr\generate_random_bytes(input_buf input_length)
  ```

  <a id="worked-capi_83f41cb3509e3af4"></a>
  **LMX example · `apr_generate_random_bytes`**

  Call `generate_random_bytes` once and compare the status with the one expected for this case.

  ```lm2
  os\apr\apr_status_t: observed := os\apr\generate_random_bytes(buf length)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation — source variants:** [netware/rand.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Frand.c&lang=en#line-59) · [unix/rand.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Frand.c&lang=en#line-112) · [win32/rand.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Frand.c&lang=en#line-26)

  Source: [apr_general.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-236) · [LMX adapter: os.lm2:1388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1388) · [apr_general.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-241) · [LMX adapter: os.lm2:1388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1388)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_83f41cb3509e3af4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\align_forward`](../../docs/core_catalog/bindings/os.lm2#L2509)

  **Call shape [`gb_align_forward`](../../docs/core_catalog/bindings/os.lm2#L2509):**

  ```lm2
  os\gb\align_forward(input_ptr input_alignment)
  ```

  **Implementation in header:** [gb.h:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3638) · [LMX adapter: os.lm2:2502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2502)

  Source: [gb.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-801) · [LMX adapter: os.lm2:2502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2502)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8d481e00ef323b37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:801 (gb: gb_align_forward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-801) · [LMX adapter: os.lm2:2502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2502)

- [`os\assert_handler`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a1413e0e84d174cd)

  **Call form `gb_assert_handler`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [gb.h:3619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3619) · [LMX description: bundles_extra_gb.lmx:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-391)

  Source: [gb.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-788) · [LMX description: bundles_extra_gb.lmx:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-391)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a1413e0e84d174cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:788 (gb: gb_assert_handler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-788) · [LMX description: bundles_extra_gb.lmx:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-391)

- [`os\binary_search`](../../docs/core_catalog/bindings/os.lm2#L2406)

  Returns index or -1 if not found

  **Call shape [`gb_binary_search`](../../docs/core_catalog/bindings/os.lm2#L2406):**

  ```lm2
  os\gb\binary_search(input_base input_count input_size input_key input_compare_proc)
  ```

  **Implementation in header:** [gb.h:5954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5954) · [LMX adapter: os.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2392)

  Source: [gb.h:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1336) · [LMX adapter: os.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2392) · [gb.h:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1338) · [LMX adapter: os.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2392)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b1663dc2275477d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1338 (gb: gb_binary_search)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1338) · [LMX adapter: os.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2392)

- [`os\default_resize_align`](../../docs/core_catalog/bindings/os.lm2#L2425)

  Use this if you don't need a "fancy" resize allocation

  **Call shape [`gb_default_resize_align`](../../docs/core_catalog/bindings/os.lm2#L2425):**

  ```lm2
  os\gb\default_resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
  ```

  **Implementation in header:** [gb.h:4057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4057) · [LMX adapter: os.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2411)

  Source: [gb.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1137) · [LMX adapter: os.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2411) · [gb.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1138) · [LMX adapter: os.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2411)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2c2bc6dfc6efea98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1138 (gb: gb_default_resize_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1138) · [LMX adapter: os.lm2:2411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2411)

- [`os\dll_load`](../../docs/core_catalog/bindings/os.lm2#L2083)

  /////////////////////////////////////////////////////////////

  **Call shape [`gb_dll_load`](../../docs/core_catalog/bindings/os.lm2#L2083):**

  ```lm2
  os\gb\dll_load(input_filepath)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DLL Handling

  </details>

  **Implementation in header — source variants:** [gb.h:8657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8657) · [LMX adapter: os.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2077) · [gb.h:8665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8665) · [LMX adapter: os.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2077)

  Source: [gb.h:8649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8649) · [LMX adapter: os.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2077) · [gb.h:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2107) · [LMX adapter: os.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2077)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d88fd549525bfec7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2107 (gb: gb_dll_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2107) · [LMX adapter: os.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2077)

- [`os\dll_unload`](../../docs/core_catalog/bindings/os.lm2#L2192)

  **Call shape [`gb_dll_unload`](../../docs/core_catalog/bindings/os.lm2#L2192):**

  ```lm2
  os\gb\dll_unload(input_dll)
  ```

  **Implementation in header — source variants:** [gb.h:8660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8660) · [LMX adapter: os.lm2:2188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2188) · [gb.h:8670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8670) · [LMX adapter: os.lm2:2188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2188)

  Source: [gb.h:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2108) · [LMX adapter: os.lm2:2188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2188)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_12a355d78bdb9ef9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2108 (gb: gb_dll_unload)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2108) · [LMX adapter: os.lm2:2188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2188)

- [`os\endian_swap16`](../../docs/core_catalog/bindings/os.lm2#L2953)

  **Call shape [`gb_endian_swap16`](../../docs/core_catalog/bindings/os.lm2#L2953):**

  ```lm2
  os\gb\endian_swap16(input_i)
  ```

  **Implementation in header:** [gb.h:9003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9003) · [LMX adapter: os.lm2:2948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2948)

  Source: [gb.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2153) · [LMX adapter: os.lm2:2948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2948)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8d61f29f29effb59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2153 (gb: gb_endian_swap16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2153) · [LMX adapter: os.lm2:2948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2948)

- [`os\endian_swap32`](../../docs/core_catalog/bindings/os.lm2#L2981)

  **Call shape [`gb_endian_swap32`](../../docs/core_catalog/bindings/os.lm2#L2981):**

  ```lm2
  os\gb\endian_swap32(input_i)
  ```

  **Implementation in header:** [gb.h:9007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9007) · [LMX adapter: os.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2976)

  Source: [gb.h:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2154) · [LMX adapter: os.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2976)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d8fdf168ab829d34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2154 (gb: gb_endian_swap32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2154) · [LMX adapter: os.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2976)

- [`os\endian_swap64`](../../docs/core_catalog/bindings/os.lm2#L3009)

  **Call shape [`gb_endian_swap64`](../../docs/core_catalog/bindings/os.lm2#L3009):**

  ```lm2
  os\gb\endian_swap64(input_i)
  ```

  **Implementation in header:** [gb.h:9012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9012) · [LMX adapter: os.lm2:3004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3004)

  Source: [gb.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2155) · [LMX adapter: os.lm2:3004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3004)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a8093d770ed9a73c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2155 (gb: gb_endian_swap64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2155) · [LMX adapter: os.lm2:3004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3004)

- [`os\key_state_update`](../../docs/core_catalog/bindings/os.lm2#L2593)

  **Call shape [`gb_key_state_update`](../../docs/core_catalog/bindings/os.lm2#L2593):**

  ```lm2
  os\gb\key_state_update(input_s input_is_down)
  ```

  **Implementation in header:** [gb.h:9042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9042) · [LMX adapter: os.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2587)

  Source: [gb.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2314) · [LMX adapter: os.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2587)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9b5564f03bb198ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2314 (gb: gb_key_state_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2314) · [LMX adapter: os.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2587)

- [`os\lfence`](../../docs/core_catalog/bindings/os.lm2#L2816)

  **Call shape [`gb_lfence`](../../docs/core_catalog/bindings/os.lm2#L2816):**

  ```lm2
  os\gb\lfence()
  ```

  **Implementation in header:** [gb.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4575) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

  Source: [gb.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-917) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_acc12f29d47aa774).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:917 (gb: gb_lfence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-917) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

- [`os\mfence`](../../docs/core_catalog/bindings/os.lm2#L2821)

  **Call shape [`gb_mfence`](../../docs/core_catalog/bindings/os.lm2#L2821):**

  ```lm2
  os\gb\mfence()
  ```

  **Implementation in header:** [gb.h:4551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4551) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

  Source: [gb.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-915) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_5efe38b7599bceb1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:915 (gb: gb_mfence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-915) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

- [`os\pointer_add`](../../docs/core_catalog/bindings/os.lm2#L2520)

  **Call shape [`gb_pointer_add`](../../docs/core_catalog/bindings/os.lm2#L2520):**

  ```lm2
  os\gb\pointer_add(input_ptr input_bytes)
  ```

  **Implementation in header:** [gb.h:3649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3649) · [LMX adapter: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2513)

  Source: [gb.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-803) · [LMX adapter: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2513)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7563bd2cbe8228e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:803 (gb: gb_pointer_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-803) · [LMX adapter: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2513)

- [`os\pointer_add_const`](../../docs/core_catalog/bindings/os.lm2#L2381)

  **Call shape [`gb_pointer_add_const`](../../docs/core_catalog/bindings/os.lm2#L2381):**

  ```lm2
  os\gb\pointer_add_const(input_ptr input_bytes)
  ```

  **Implementation in header:** [gb.h:3651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3651) · [LMX adapter: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2374)

  Source: [gb.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-805) · [LMX adapter: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2374)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b47bbfd09d3e424e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:805 (gb: gb_pointer_add_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-805) · [LMX adapter: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2374)

- [`os\pointer_diff`](../../docs/core_catalog/bindings/os.lm2#L2113)

  **Call shape [`gb_pointer_diff`](../../docs/core_catalog/bindings/os.lm2#L2113):**

  ```lm2
  os\gb\pointer_diff(input_begin input_end)
  ```

  **Implementation in header:** [gb.h:3653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3653) · [LMX adapter: os.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2106)

  Source: [gb.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-807) · [LMX adapter: os.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2106)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_af22a50486b74cda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:807 (gb: gb_pointer_diff)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-807) · [LMX adapter: os.lm2:2106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2106)

- [`os\pointer_sub`](../../docs/core_catalog/bindings/os.lm2#L2526)

  **Call shape [`gb_pointer_sub`](../../docs/core_catalog/bindings/os.lm2#L2526):**

  ```lm2
  os\gb\pointer_sub(input_ptr input_bytes)
  ```

  **Implementation in header:** [gb.h:3650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3650) · [LMX adapter: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2513)

  Source: [gb.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-804) · [LMX adapter: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2513)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ea1650053f0e0ef6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:804 (gb: gb_pointer_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-804) · [LMX adapter: os.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2513)

- [`os\pointer_sub_const`](../../docs/core_catalog/bindings/os.lm2#L2387)

  **Call shape [`gb_pointer_sub_const`](../../docs/core_catalog/bindings/os.lm2#L2387):**

  ```lm2
  os\gb\pointer_sub_const(input_ptr input_bytes)
  ```

  **Implementation in header:** [gb.h:3652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3652) · [LMX adapter: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2374)

  Source: [gb.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-806) · [LMX adapter: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2374)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_4fdb629e8e8feb63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:806 (gb: gb_pointer_sub_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-806) · [LMX adapter: os.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2374)

- [`os\rdtsc`](../../docs/core_catalog/bindings/os.lm2#L2804)

  /////////////////////////////////////////////////////////////

  **Call shape [`gb_rdtsc`](../../docs/core_catalog/bindings/os.lm2#L2804):**

  ```lm2
  os\gb\rdtsc()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Time

  </details>

  **Implementation in header — source variants:** [gb.h:8683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8683) · [LMX adapter: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2798) · [gb.h:8685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8685) · [LMX adapter: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2798) · [gb.h:8691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8691) · [LMX adapter: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2798) · [gb.h:8697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8697) · [LMX adapter: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2798)

  Source: [gb.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2112) · [LMX adapter: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2798) · [gb.h:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2118) · [LMX adapter: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2798)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7dd6c36530deb284).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2118 (gb: gb_rdtsc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2118) · [LMX adapter: os.lm2:2798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2798)

- [`os\reverse`](../../docs/core_catalog/bindings/os.lm2#L2549)

  **Call shape [`gb_reverse`](../../docs/core_catalog/bindings/os.lm2#L2549):**

  ```lm2
  os\gb\reverse(input_base input_count input_size)
  ```

  **Implementation in header:** [gb.h:5985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5985) · [LMX adapter: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2541)

  Source: [gb.h:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1344) · [LMX adapter: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2541)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9b13fd7ff7d20219).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1344 (gb: gb_reverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1344) · [LMX adapter: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2541)

- [`os\sfence`](../../docs/core_catalog/bindings/os.lm2#L2826)

  **Call shape [`gb_sfence`](../../docs/core_catalog/bindings/os.lm2#L2826):**

  ```lm2
  os\gb\sfence()
  ```

  **Implementation in header:** [gb.h:4563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4563) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

  Source: [gb.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-916) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_127fa273d07a6247).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:916 (gb: gb_sfence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-916) · [LMX adapter: os.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2812)

- [`os\shuffle`](../../docs/core_catalog/bindings/os.lm2#L2556)

  **Call shape [`gb_shuffle`](../../docs/core_catalog/bindings/os.lm2#L2556):**

  ```lm2
  os\gb\shuffle(input_base input_count input_size)
  ```

  **Implementation in header:** [gb.h:5972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5972) · [LMX adapter: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2541)

  Source: [gb.h:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1341) · [LMX adapter: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2541)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_faa3772da35ebc34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1341 (gb: gb_shuffle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1341) · [LMX adapter: os.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2541)

- [`os\vm_purge`](../../docs/core_catalog/bindings/os.lm2#L2296)

  **Call shape [`gb_vm_purge`](../../docs/core_catalog/bindings/os.lm2#L2296):**

  ```lm2
  os\gb\vm_purge(input_vm)
  ```

  **Implementation in header — source variants:** [gb.h:5232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5232) · [LMX adapter: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2286) · [gb.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5280) · [LMX adapter: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2286)

  Source: [gb.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1072) · [LMX adapter: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2286)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0fcf26c63f7e15d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1072 (gb: gb_vm_purge)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1072) · [LMX adapter: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2286)

- [`os\vm_trim`](../../docs/core_catalog/bindings/os.lm2#L2451)

  **Call shape [`gb_vm_trim`](../../docs/core_catalog/bindings/os.lm2#L2451):**

  ```lm2
  os\gb\vm_trim(input_vm input_lead_size input_size)
  ```

  **Implementation in header — source variants:** [gb.h:5216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5216) · [LMX adapter: os.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2442) · [gb.h:5264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5264) · [LMX adapter: os.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2442)

  Source: [gb.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1071) · [LMX adapter: os.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2442)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ac87d128fbbf118d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1071 (gb: gb_vm_trim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1071) · [LMX adapter: os.lm2:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2442)

- [`os\zero_size`](../../docs/core_catalog/bindings/os.lm2#L2536)

  **Call shape [`gb_zero_size`](../../docs/core_catalog/bindings/os.lm2#L2536):**

  ```lm2
  os\gb\zero_size(input_ptr input_size)
  ```

  **Implementation in header:** [gb.h:3655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3655) · [LMX adapter: os.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2530)

  Source: [gb.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-810) · [LMX adapter: os.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2530)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_6fdf7cd6b4b47109).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:810 (gb: gb_zero_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-810) · [LMX adapter: os.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2530)

- [`os\memchr`](../../docs/core_catalog/bindings/os.lm2#L501)

  Helper macro for APR_STRINGIFY

  **Call shape [`memchr`](../../docs/core_catalog/bindings/os.lm2#L501):**

  ```lm2
  os\apr\memchr(input_s input_c input_n)
  ```

  **C implementation:** [apr_strings.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-216)

  Source: [apr_general.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-158) · [LMX adapter: os.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-491) · [apr_general.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-167) · [LMX adapter: os.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-491)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2d197b9d1cdc1d36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Users and groups

User or group identifiers and names are converted using operating-system information.

| Arguments | Meaning and use |
| --- | --- |
| `userid`, `groupid`, `username`, `groupname` | User/group identifiers and names. `*_get` finds an ID by name, `*_name_get` returns a name by ID, and `uid_current` outputs the current user/group IDs. |
| `dirname`, `p` | `dirname` receives the named user’s home directory; output strings are allocated from APR pool `p`. |
| `left`, `right` | Two identifiers of the same kind to compare. |

- [`os\gid_compare`](../../docs/core_catalog/bindings/os.lm2#L77)

  Compare two group identifiers for equality. This function is available only if APR_HAS_USER is defined.

  **Result:** APR_SUCCESS if the apr_gid_t structures identify the same group,
  APR_EMISMATCH if not, APR_BADARG if an apr_gid_t is invalid.

  **Call shape [`apr_gid_compare`](../../docs/core_catalog/bindings/os.lm2#L77):**

  ```lm2
  os\apr\gid_compare(input_left input_right)
  ```

  <a id="worked-capi_af828884b3263df4"></a>
  **LMX example · `apr_gid_compare`**

  Call `gid_compare` once and compare the status with the one expected for this case.

  ```lm2
  os\apr\apr_status_t: observed := os\apr\gid_compare(left right)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [groupinfo.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fgroupinfo.c&lang=en#line-89)

  Source: [apr_user.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-136) · [LMX adapter: os.lm2:67](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-67) · [apr_user.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-145) · [LMX adapter: os.lm2:67](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_af828884b3263df4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\gid_get`](../../docs/core_catalog/bindings/os.lm2#L546)

  Get the groupid for a specified group name This function is available only if APR_HAS_USER is defined.

  **Call shape [`apr_gid_get`](../../docs/core_catalog/bindings/os.lm2#L546):**

  ```lm2
  os\apr\gid_get(input_groupid input_groupname input_p)
  ```

  **C implementation — source variants:** [netware/groupinfo.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fgroupinfo.c&lang=en#line-37) · [unix/groupinfo.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fgroupinfo.c&lang=en#line-61) · [win32/groupinfo.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fgroupinfo.c&lang=en#line-25)

  Source: [apr_user.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-126) · [LMX adapter: os.lm2:536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-536) · [apr_user.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-133) · [LMX adapter: os.lm2:536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4bed8b3e6db7ab4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\gid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1339)

  Get the group name for a specified groupid This function is available only if APR_HAS_USER is defined.

  **Call shape [`apr_gid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1339):**

  ```lm2
  os\apr\gid_name_get(input_groupname input_groupid input_p)
  ```

  **C implementation — source variants:** [netware/groupinfo.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fgroupinfo.c&lang=en#line-31) · [unix/groupinfo.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fgroupinfo.c&lang=en#line-33) · [win32/groupinfo.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fgroupinfo.c&lang=en#line-69)

  Source: [apr_user.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-116) · [LMX adapter: os.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1329) · [apr_user.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-123) · [LMX adapter: os.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1329)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dac79a01a564236f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\uid_compare`](../../docs/core_catalog/bindings/os.lm2#L406)

  Compare two user identifiers for equality. This function is available only if APR_HAS_USER is defined.

  **Result:** APR_SUCCESS if the apr_uid_t structures identify the same user,
  APR_EMISMATCH if not, APR_BADARG if an apr_uid_t is invalid.

  **Call shape [`apr_uid_compare`](../../docs/core_catalog/bindings/os.lm2#L406):**

  ```lm2
  os\apr\uid_compare(input_left input_right)
  ```

  **C implementation:** [userinfo.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fuserinfo.c&lang=en#line-279)

  Source: [apr_user.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-102) · [LMX adapter: os.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-396) · [apr_user.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-111) · [LMX adapter: os.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-396)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_54bf12fa39f833ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\uid_current`](../../docs/core_catalog/bindings/os.lm2#L1025)

  Get the userid (and groupid) of the calling process This function is available only if APR_HAS_USER is defined.

  **Call shape [`apr_uid_current`](../../docs/core_catalog/bindings/os.lm2#L1025):**

  ```lm2
  os\apr\uid_current(input_userid input_groupid input_p)
  ```

  **C implementation — source variants:** [netware/userinfo.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fuserinfo.c&lang=en#line-49) · [unix/userinfo.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fuserinfo.c&lang=en#line-91) · [win32/userinfo.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fuserinfo.c&lang=en#line-163)

  Source: [apr_user.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-59) · [LMX adapter: os.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1015) · [apr_user.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-66) · [LMX adapter: os.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1015)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9c32122c6786e730).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\uid_get`](../../docs/core_catalog/bindings/os.lm2#L1010)

  Get the userid (and groupid) for the specified username This function is available only if APR_HAS_USER is defined.

  **Call shape [`apr_uid_get`](../../docs/core_catalog/bindings/os.lm2#L1010):**

  ```lm2
  os\apr\uid_get(input_userid input_groupid input_username input_p)
  ```

  **C implementation — source variants:** [netware/userinfo.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fuserinfo.c&lang=en#line-59) · [unix/userinfo.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fuserinfo.c&lang=en#line-104) · [win32/userinfo.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fuserinfo.c&lang=en#line-211)

  Source: [apr_user.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-80) · [LMX adapter: os.lm2:997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-997) · [apr_user.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-88) · [LMX adapter: os.lm2:997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-997)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_16bfe2587ea0333e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\uid_homepath_get`](../../docs/core_catalog/bindings/os.lm2#L1369)

  Get the home directory for the named user This function is available only if APR_HAS_USER is defined.

  **Call shape [`apr_uid_homepath_get`](../../docs/core_catalog/bindings/os.lm2#L1369):**

  ```lm2
  os\apr\uid_homepath_get(input_dirname input_username input_p)
  ```

  **C implementation — source variants:** [netware/userinfo.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fuserinfo.c&lang=en#line-40) · [unix/userinfo.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fuserinfo.c&lang=en#line-69) · [win32/userinfo.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fuserinfo.c&lang=en#line-67)

  Source: [apr_user.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-91) · [LMX adapter: os.lm2:1359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1359) · [apr_user.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-98) · [LMX adapter: os.lm2:1359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1359)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_66f78dd68d01cb06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\uid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1354)

  Get the user name for a specified userid This function is available only if APR_HAS_USER is defined.

  **Call shape [`apr_uid_name_get`](../../docs/core_catalog/bindings/os.lm2#L1354):**

  ```lm2
  os\apr\uid_name_get(input_username input_userid input_p)
  ```

  **C implementation — source variants:** [netware/userinfo.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fnetware%2Fuserinfo.c&lang=en#line-65) · [unix/userinfo.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Funix%2Fuserinfo.c&lang=en#line-120) · [win32/userinfo.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fuser%2Fwin32%2Fuserinfo.c&lang=en#line-258)

  Source: [apr_user.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-70) · [LMX adapter: os.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1344) · [apr_user.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_user.h&lang=en#line-77) · [LMX adapter: os.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1344)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3dca7d36c50bc847).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

### LDAP directories

LDAP context and options prepare a connection and parse directory-service addresses.

| Arguments | Meaning and use |
| --- | --- |
| `url`, `url_in`, `ludpp` | Input LDAP URL; parse functions write its parsed descriptor through `ludpp`. |
| `ld`, `bindDN`, `bindPW` | LDAP connection and bind name/password for rebinding when following a referral. |
| `pool`, `result_err` | APR pool for created data and output result/error details. |

- [`os\ldap_is_ldap_url`](../../docs/core_catalog/bindings/os.lm2#L1847)

  Is this URL an ldap url? ldap://

  **Call shape [`apr_ldap_is_ldap_url`](../../docs/core_catalog/bindings/os.lm2#L1847):**

  ```lm2
  os\apr_util\ldap_is_ldap_url(input_url)
  ```

  <a id="worked-capi_efbec99ade192405"></a>
  **LMX example · `apr_ldap_is_ldap_url`**

  Record the answer from `ldap_is_ldap_url` and count true results.

  ```lm2
  int: matches := 0
  int: flag := os\apr_util\ldap_is_ldap_url(url)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [apr_ldap_url.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-117)

  Source: [apr_ldap_url.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-70) · [LMX adapter: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841) · [apr_ldap_url.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-74) · [LMX adapter: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_efbec99ade192405).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_is_ldapi_url`](../../docs/core_catalog/bindings/os.lm2#L1853)

  Is this URL an ldap socket url? ldapi://

  **Call shape [`apr_ldap_is_ldapi_url`](../../docs/core_catalog/bindings/os.lm2#L1853):**

  ```lm2
  os\apr_util\ldap_is_ldapi_url(input_url)
  ```

  **C implementation:** [apr_ldap_url.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-157)

  Source: [apr_ldap_url.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-82) · [LMX adapter: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841) · [apr_ldap_url.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-86) · [LMX adapter: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3ed1f46050fa5750).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_is_ldaps_url`](../../docs/core_catalog/bindings/os.lm2#L1859)

  Is this URL an SSL ldap url? ldaps://

  **Call shape [`apr_ldap_is_ldaps_url`](../../docs/core_catalog/bindings/os.lm2#L1859):**

  ```lm2
  os\apr_util\ldap_is_ldaps_url(input_url)
  ```

  **C implementation:** [apr_ldap_url.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-137)

  Source: [apr_ldap_url.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-76) · [LMX adapter: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841) · [apr_ldap_url.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-80) · [LMX adapter: os.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_02b19af014b32af1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_rebind_add`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2024a8a47aa497c8)

  APR LDAP rebind_add function

  **Call form `apr_ldap_rebind_add`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  <details>
  <summary>Details from the library documentation</summary>

  This function creates a cross reference entry for the specified ldap
  connection. The rebind callback function will look up this ldap
  connection so it can retrieve the bindDN and bindPW for use in any
  binds while referrals are being chased.

  This function will add the callback to the LDAP handle passed in.

  A cleanup is registered within the pool provided to remove this
  entry when the pool is removed. Alternatively apr_ldap_rebind_remove()
  can be called to explicitly remove the entry at will.

  </details>

  **C implementation — source variants:** [apr_ldap_rebind.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=en#line-98) · [apr_ldap_stub.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-126)

  Source: [apr_ldap_rebind.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=en#line-54) · [LMX description: platform_extra_apr_util.lmx:299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-299) · [apr_ldap_rebind.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=en#line-75) · [LMX description: platform_extra_apr_util.lmx:299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-299)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2024a8a47aa497c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_rebind_remove`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e1f4fa297c19e7b4)

  APR LDAP rebind_remove function

  **Call form `apr_ldap_rebind_remove`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  <details>
  <summary>Details from the library documentation</summary>

  This function removes the rebind cross reference entry for the
  specified ldap connection.

  If not explicitly removed, this function will be called automatically
  when the pool is cleaned up.

  </details>

  **C implementation — source variants:** [apr_ldap_rebind.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=en#line-156) · [apr_ldap_stub.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-135)

  Source: [apr_ldap_rebind.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=en#line-80) · [LMX description: platform_extra_apr_util.lmx:301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-301) · [apr_ldap_rebind.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=en#line-91) · [LMX description: platform_extra_apr_util.lmx:301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-301)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e1f4fa297c19e7b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_url_parse`](../../docs/core_catalog/bindings/os.lm2#L1933)

  Parse an LDAP URL.

  **Call shape [`apr_ldap_url_parse`](../../docs/core_catalog/bindings/os.lm2#L1933):**

  ```lm2
  os\apr_util\ldap_url_parse(input_pool input_url_in input_ludpp input_result_err)
  ```

  **C implementation:** [apr_ldap_url.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-582)

  Source: [apr_ldap_url.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-100) · [LMX adapter: os.lm2:1921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1921) · [apr_ldap_url.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-107) · [LMX adapter: os.lm2:1921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1921)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f9a39d891d8398ac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\ldap_url_parse_ext`](../../docs/core_catalog/bindings/os.lm2#L1942)

  Parse an LDAP URL.

  **Call shape [`apr_ldap_url_parse_ext`](../../docs/core_catalog/bindings/os.lm2#L1942):**

  ```lm2
  os\apr_util\ldap_url_parse_ext(input_pool input_url_in input_ludpp input_result_err)
  ```

  **C implementation:** [apr_ldap_url.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-259)

  Source: [apr_ldap_url.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-88) · [LMX adapter: os.lm2:1921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1921) · [apr_ldap_url.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-95) · [LMX adapter: os.lm2:1921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1921)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bec7663d376d29b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Platform handles

Conversions associate a portable resource representation with its platform handle.

| Arguments | Purpose and use |
| --- | --- |
| `thedir`, `dir`, `thefile`, `file`, `thesock`, `sock`, `apr_sock`, `os_sock_info` | APR get/put converts file/directory/socket handles between APR and the native OS. Make takes a native-socket description. |
| `ospmutex`, `pmutex`, `osshm`, `shm`, `thethd`, `thd`, `thekey`, `key` | Corresponding pairs represent a process mutex, shared memory, thread and thread-local key. |
| `pool`, `cont`, `flags`, `register_cleanup` | A pool owns the wrapper; flags select file behavior, and register_cleanup selects cleanup when the pool ends. |
| `tid1`, `tid2`, `uuid_data` | Thread_equal compares two native thread IDs; uuid_data receives a 16-byte UUID. |

- [`os\os_default_encoding`](../../docs/core_catalog/bindings/os.lm2#L1468)

  Get the name of the system default character set.

  **Call shape [`apr_os_default_encoding`](../../docs/core_catalog/bindings/os.lm2#L1468):**

  ```lm2
  os\apr\os_default_encoding(input_pool)
  ```

  **C implementation — source variants:** [netware/charset.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Fcharset.c&lang=en#line-25) · [unix/charset.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fcharset.c&lang=en#line-36) · [win32/charset.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fcharset.c&lang=en#line-22)

  Source: [apr_portable.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-528) · [LMX adapter: os.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1462) · [apr_portable.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-532) · [LMX adapter: os.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1462)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4bcb529e3576d5b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_dir_get`](../../docs/core_catalog/bindings/os.lm2#L1153)

  convert the dir from apr type to os specific type.

  **Call shape [`apr_os_dir_get`](../../docs/core_catalog/bindings/os.lm2#L1153):**

  ```lm2
  os\apr\os_dir_get(input_thedir input_dir)
  ```

  **C implementation — source variants:** [os2/dir.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-147) · [unix/dir.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-353) · [win32/dir.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-407)

  Source: [apr_portable.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-234) · [LMX adapter: os.lm2:1145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1145) · [apr_portable.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-239) · [LMX adapter: os.lm2:1145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_da2abbbe615049f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_dir_put`](../../docs/core_catalog/bindings/os.lm2#L1057)

  convert the dir from os specific type to apr type.

  **Call shape [`apr_os_dir_put`](../../docs/core_catalog/bindings/os.lm2#L1057):**

  ```lm2
  os\apr\os_dir_put(input_dir input_thedir input_cont)
  ```

  **C implementation — source variants:** [os2/dir.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-158) · [unix/dir.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-362) · [win32/dir.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-417)

  Source: [apr_portable.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-392) · [LMX adapter: os.lm2:1047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1047) · [apr_portable.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-398) · [LMX adapter: os.lm2:1047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1047)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_21b2a10c25aad6b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_file_get`](../../docs/core_catalog/bindings/os.lm2#L573)

  convert the file from apr type to os specific type. On Unix, it is only possible to get a file descriptor from an apr file type.

  **Call shape [`apr_os_file_get`](../../docs/core_catalog/bindings/os.lm2#L573):**

  ```lm2
  os\apr\os_file_get(input_thefile input_file)
  ```

  **C implementation — source variants:** [os2/open.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-180) · [unix/open.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-278) · [win32/open.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-621)

  Source: [apr_portable.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-224) · [LMX adapter: os.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-564) · [apr_portable.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-231) · [LMX adapter: os.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-564)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_63495d02455c9e5a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_file_put`](../../docs/core_catalog/bindings/os.lm2#L1106)

  convert the file from os specific type to apr type. On Unix, it is only possible to put a file descriptor into an apr file type.

  **Call shape [`apr_os_file_put`](../../docs/core_catalog/bindings/os.lm2#L1106):**

  ```lm2
  os\apr\os_file_put(input_file input_thefile input_flags input_cont)
  ```

  **C implementation — source variants:** [os2/open.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-188) · [unix/open.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-285) · [win32/open.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-628)

  Source: [apr_portable.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-352) · [LMX adapter: os.lm2:1093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1093) · [apr_portable.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-361) · [LMX adapter: os.lm2:1093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1093)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7dc2d0b9efe37212).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_global_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L586)

  **Call shape [`apr_os_global_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L586):**

  ```lm2
  os\apr\os_global_mutex_get(input_ospmutex input_pmutex)
  ```

  **C implementation:** [global_mutex.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Flocks%2Funix%2Fglobal_mutex.c&lang=en#line-204)

  Source: [apr_portable.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-219) · [LMX adapter: os.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-578)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ca489cd225ebd756).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_locale_encoding`](../../docs/core_catalog/bindings/os.lm2#L1475)

  Get the name of the current locale character set. Defers to apr_os_default_encoding() if the current locale's data can't be retrieved on this system.

  **Call shape [`apr_os_locale_encoding`](../../docs/core_catalog/bindings/os.lm2#L1475):**

  ```lm2
  os\apr\os_locale_encoding(input_pool)
  ```

  **C implementation — source variants:** [netware/charset.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fnetware%2Fcharset.c&lang=en#line-31) · [unix/charset.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fcharset.c&lang=en#line-66) · [win32/charset.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Fcharset.c&lang=en#line-28)

  Source: [apr_portable.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-535) · [LMX adapter: os.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1462) · [apr_portable.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-541) · [LMX adapter: os.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1462)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a3844acb91487cb2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_pipe_put`](../../docs/core_catalog/bindings/os.lm2#L1140)

  convert the file from os specific type to apr type. On Unix, it is only possible to put a file descriptor into an apr file type.

  **Call shape [`apr_os_pipe_put`](../../docs/core_catalog/bindings/os.lm2#L1140):**

  ```lm2
  os\apr\os_pipe_put(input_file input_thefile input_cont)
  ```

  **C implementation — source variants:** [netware/pipe.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-129) · [os2/pipe.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-231) · [unix/pipe.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-172) · [win32/pipe.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-269)

  Source: [apr_portable.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-365) · [LMX adapter: os.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1129) · [apr_portable.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-373) · [LMX adapter: os.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_70414c2b6a6f2fd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_pipe_put_ex`](../../docs/core_catalog/bindings/os.lm2#L1124)

  convert the file from os specific type to apr type. On Unix, it is only possible to put a file descriptor into an apr file type.

  **Call shape [`apr_os_pipe_put_ex`](../../docs/core_catalog/bindings/os.lm2#L1124):**

  ```lm2
  os\apr\os_pipe_put_ex(input_file input_thefile input_register_cleanup input_cont)
  ```

  **C implementation — source variants:** [netware/pipe.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-99) · [os2/pipe.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-208) · [unix/pipe.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-136) · [win32/pipe.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-246)

  Source: [apr_portable.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-377) · [LMX adapter: os.lm2:1111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1111) · [apr_portable.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-387) · [LMX adapter: os.lm2:1111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1ce656e6b232e2fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_shm_get`](../../docs/core_catalog/bindings/os.lm2#L628)

  convert the shm from apr type to os specific type.

  **Call shape [`apr_os_shm_get`](../../docs/core_catalog/bindings/os.lm2#L628):**

  ```lm2
  os\apr\os_shm_get(input_osshm input_shm)
  ```

  **C implementation — source variants:** [beos/shm.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-183) · [os2/shm.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-142) · [unix/shm.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-758) · [win32/shm.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-421)

  Source: [apr_portable.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-287) · [LMX adapter: os.lm2:620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-620) · [apr_portable.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-292) · [LMX adapter: os.lm2:620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-620)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_79b6ac03ba25b738).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_shm_put`](../../docs/core_catalog/bindings/os.lm2#L1245)

  convert the shared memory from os specific type to apr type. On fork()ed architectures, this is typically nothing more than the memory block mapped. On non-fork architectures, this is typically some internal handle to pass the mapping from process to process.

  **Call shape [`apr_os_shm_put`](../../docs/core_catalog/bindings/os.lm2#L1245):**

  ```lm2
  os\apr\os_shm_put(input_shm input_osshm input_cont)
  ```

  **C implementation — source variants:** [beos/shm.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-189) · [os2/shm.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-149) · [unix/shm.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-764) · [win32/shm.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-428)

  Source: [apr_portable.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-479) · [LMX adapter: os.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1233) · [apr_portable.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-488) · [LMX adapter: os.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1233)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b3088b1c0338e653).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_sock_get`](../../docs/core_catalog/bindings/os.lm2#L641)

  Convert the socket from an apr type to an OS specific socket

  **Call shape [`apr_os_sock_get`](../../docs/core_catalog/bindings/os.lm2#L641):**

  ```lm2
  os\apr\os_sock_get(input_thesock input_sock)
  ```

  **C implementation — source variants:** [os2/sockets.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-254) · [unix/sockets.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-506) · [win32/sockets.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-485)

  Source: [apr_portable.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-242) · [LMX adapter: os.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-633) · [apr_portable.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-247) · [LMX adapter: os.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-633)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2d6b9c56693173de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_sock_make`](../../docs/core_catalog/bindings/os.lm2#L1276)

  Create a socket from an existing descriptor and local and remote socket addresses. If you only know the descriptor/handle or if it isn't really a true socket, use apr_os_sock_put() instead.

  **Call shape [`apr_os_sock_make`](../../docs/core_catalog/bindings/os.lm2#L1276):**

  ```lm2
  os\apr\os_sock_make(input_apr_sock input_os_sock_info input_cont)
  ```

  **C implementation — source variants:** [os2/sockets.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-260) · [unix/sockets.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-512) · [win32/sockets.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-492)

  Source: [apr_portable.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-417) · [LMX adapter: os.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1264) · [apr_portable.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-427) · [LMX adapter: os.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1264)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0f878120e3651d19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_sock_put`](../../docs/core_catalog/bindings/os.lm2#L1294)

  Convert a socket from the os specific type to the APR type. If sock points to NULL, a socket will be created from the pool provided. If **sock does not point to NULL, the structure pointed to by sock will be reused and updated with the given socket. If it is a true socket, it is best to call apr_os_sock_make() and provide APR with more information about the socket.

  **Call shape [`apr_os_sock_put`](../../docs/core_catalog/bindings/os.lm2#L1294):**

  ```lm2
  os\apr\os_sock_put(input_sock input_thesock input_cont)
  ```

  **C implementation — source variants:** [os2/sockets.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-295) · [unix/sockets.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-550) · [win32/sockets.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-528)

  Source: [apr_portable.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-402) · [LMX adapter: os.lm2:1281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1281) · [apr_portable.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-413) · [LMX adapter: os.lm2:1281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1281)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_addce4698f2509eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_thread_current`](../../docs/core_catalog/bindings/os.lm2#L1406)

  Get the thread ID

  **Call shape [`apr_os_thread_current`](../../docs/core_catalog/bindings/os.lm2#L1406):**

  ```lm2
  os\apr\os_thread_current()
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-112)
  - [netware/thread.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-142)
  - [os2/thread.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-122)
  - [unix/thread.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-191)
  - [win32/thread.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-210)

  </details>

  Source: [apr_portable.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-335) · [LMX adapter: os.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1400) · [apr_portable.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-338) · [LMX adapter: os.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c986fd177943dca4).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_thread_equal`](../../docs/core_catalog/bindings/os.lm2#L231)

  Compare two thread id's

  **Result:** non-zero if the two threads are equal, zero otherwise

  **Call shape [`apr_os_thread_equal`](../../docs/core_catalog/bindings/os.lm2#L231):**

  ```lm2
  os\apr\os_thread_equal(input_tid1 input_tid2)
  ```

  <a id="worked-capi_fe3003a3f58e26b1"></a>
  **LMX example · `apr_os_thread_equal`**

  Compare the result of `os_thread_equal` with a reference value `expected` of the same type.

  ```lm2
  int: observed := os\apr\os_thread_equal(tid1 tid2)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-117)
  - [netware/thread.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-147)
  - [os2/thread.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-196)
  - [unix/thread.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-196)
  - [win32/thread.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-271)

  </details>

  Source: [apr_portable.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-340) · [LMX adapter: os.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-222) · [apr_portable.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-346) · [LMX adapter: os.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fe3003a3f58e26b1).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_thread_get`](../../docs/core_catalog/bindings/os.lm2#L1192)

  convert the thread to os specific type from apr type.

  **Call shape [`apr_os_thread_get`](../../docs/core_catalog/bindings/os.lm2#L1192):**

  ```lm2
  os\apr\os_thread_get(input_thethd input_thd)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-177)
  - [netware/thread.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-211)
  - [os2/thread.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-175)
  - [unix/thread.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-279)
  - [win32/thread.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-230)

  </details>

  Source: [apr_portable.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-300) · [LMX adapter: os.lm2:1184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1184) · [apr_portable.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-305) · [LMX adapter: os.lm2:1184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_56457c4e03d0c586).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_thread_put`](../../docs/core_catalog/bindings/os.lm2#L1309)

  convert the thread from os specific type to apr type.

  **Call shape [`apr_os_thread_put`](../../docs/core_catalog/bindings/os.lm2#L1309):**

  ```lm2
  os\apr\os_thread_put(input_thd input_thethd input_cont)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/thread.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthread.c&lang=en#line-183)
  - [netware/thread.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthread.c&lang=en#line-221)
  - [os2/thread.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthread.c&lang=en#line-183)
  - [unix/thread.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthread.c&lang=en#line-286)
  - [win32/thread.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthread.c&lang=en#line-240)

  </details>

  Source: [apr_portable.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-316) · [LMX adapter: os.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1299) · [apr_portable.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-322) · [LMX adapter: os.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1299)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7e833a27ba316837).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_threadkey_get`](../../docs/core_catalog/bindings/os.lm2#L654)

  convert the thread private memory key to os specific type from an apr type.

  **Call shape [`apr_os_threadkey_get`](../../docs/core_catalog/bindings/os.lm2#L654):**

  ```lm2
  os\apr\os_threadkey_get(input_thekey input_key)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/threadpriv.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-162)
  - [netware/threadpriv.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-82)
  - [os2/threadpriv.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-69)
  - [unix/threadpriv.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-93)
  - [win32/threadpriv.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-80)

  </details>

  Source: [apr_portable.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-308) · [LMX adapter: os.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-646) · [apr_portable.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-313) · [LMX adapter: os.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-646)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3aebe013c1f5ae7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_threadkey_put`](../../docs/core_catalog/bindings/os.lm2#L1324)

  convert the thread private memory key from os specific type to apr type.

  **Call shape [`apr_os_threadkey_put`](../../docs/core_catalog/bindings/os.lm2#L1324):**

  ```lm2
  os\apr\os_threadkey_put(input_key input_thekey input_cont)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [beos/threadpriv.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fbeos%2Fthreadpriv.c&lang=en#line-168)
  - [netware/threadpriv.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fnetware%2Fthreadpriv.c&lang=en#line-89)
  - [os2/threadpriv.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fos2%2Fthreadpriv.c&lang=en#line-75)
  - [unix/threadpriv.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Funix%2Fthreadpriv.c&lang=en#line-100)
  - [win32/threadpriv.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fthreadproc%2Fwin32%2Fthreadpriv.c&lang=en#line-87)

  </details>

  Source: [apr_portable.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-326) · [LMX adapter: os.lm2:1314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1314) · [apr_portable.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-332) · [LMX adapter: os.lm2:1314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_49cdbfa2a44f2147).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\os_uuid_get`](../../docs/core_catalog/bindings/os.lm2#L1568)

  Private: apr-util's apr_uuid module when supported by the platform

  **Call shape [`apr_os_uuid_get`](../../docs/core_catalog/bindings/os.lm2#L1568):**

  ```lm2
  os\apr\os_uuid_get(input_uuid_data)
  ```

  **C implementation — source variants:** [unix/rand.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Frand.c&lang=en#line-79) · [unix/rand.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Frand.c&lang=en#line-96) · [win32/rand.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Fwin32%2Frand.c&lang=en#line-53)

  Source: [apr_portable.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-521) · [LMX adapter: os.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1562) · [apr_portable.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_portable.h&lang=en#line-524) · [LMX adapter: os.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_07485b534ce4c6c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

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

- [`os\skiplist_add`](../../docs/core_catalog/bindings/os.lm2#L738)

  Add an element into the skip list using the existing comparison function allowing for duplicates. If no comparison function has been set for the skip list, the element will not be inserted and NULL will be returned.

  **Call shape [`apr_skiplist_add`](../../docs/core_catalog/bindings/os.lm2#L738):**

  ```lm2
  os\apr\skiplist_add(input_sl input_data)
  ```

  **C implementation:** [apr_skiplist.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-615)

  Source: [apr_skiplist.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-233) · [LMX adapter: os.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-729) · [apr_skiplist.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-241) · [LMX adapter: os.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-729)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fc2536677cfcbb5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_add_compare`](../../docs/core_catalog/bindings/os.lm2#L775)

  Add an element into the skip list using the specified comparison function allowing for duplicates.

  **Call shape [`apr_skiplist_add_compare`](../../docs/core_catalog/bindings/os.lm2#L775):**

  ```lm2
  os\apr\skiplist_add_compare(input_sl input_data input_comp)
  ```

  **C implementation:** [apr_skiplist.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-606)

  Source: [apr_skiplist.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-223) · [LMX adapter: os.lm2:765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-765) · [apr_skiplist.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-230) · [LMX adapter: os.lm2:765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-765)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_df2b4e2888d2fcb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_add_index`](../../docs/core_catalog/bindings/os.lm2#L669)

  Set the indexing functions to the specified comparison functions and rebuild the index. If an index already exists, it will not be replaced and the comparison functions will not be changed.

  **Call shape [`apr_skiplist_add_index`](../../docs/core_catalog/bindings/os.lm2#L669):**

  ```lm2
  os\apr\skiplist_add_index(input_sl input_XXX1 input_XXX2)
  ```

  **C implementation:** [apr_skiplist.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-271)

  Source: [apr_skiplist.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-112) · [LMX adapter: os.lm2:659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-659) · [apr_skiplist.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-122) · [LMX adapter: os.lm2:659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-659)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0bac282c926a8a72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_alloc`](../../docs/core_catalog/bindings/os.lm2#L962)

  Allocate memory using the same mechanism as the skip list. If a pool was provided to apr_skiplist_init(), memory will be allocated from the pool or from a free list maintained with the skip list. Otherwise, memory will be allocated using the C standard library heap functions.

  **Call shape [`apr_skiplist_alloc`](../../docs/core_catalog/bindings/os.lm2#L962):**

  ```lm2
  os\apr\skiplist_alloc(input_sl input_size)
  ```

  **C implementation:** [apr_skiplist.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-84)

  Source: [apr_skiplist.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-67) · [LMX adapter: os.lm2:952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-952) · [apr_skiplist.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-76) · [LMX adapter: os.lm2:952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-952)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_24e99b44c16298b5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_element`](../../docs/core_catalog/bindings/os.lm2#L1520)

  Return the element of the skip list node

  **Call shape [`apr_skiplist_element`](../../docs/core_catalog/bindings/os.lm2#L1520):**

  ```lm2
  os\apr\skiplist_element(input_iter)
  ```

  **C implementation:** [apr_skiplist.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-433)

  Source: [apr_skiplist.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-197) · [LMX adapter: os.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1514) · [apr_skiplist.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-201) · [LMX adapter: os.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1514)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ee80e28f8c4b5c15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_find`](../../docs/core_catalog/bindings/os.lm2#L869)

  Return the next matching element in the skip list using the current comparison function.

  **Call shape [`apr_skiplist_find`](../../docs/core_catalog/bindings/os.lm2#L869):**

  ```lm2
  os\apr\skiplist_find(input_sl input_data input_iter)
  ```

  **C implementation:** [apr_skiplist.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-388)

  Source: [apr_skiplist.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-145) · [LMX adapter: os.lm2:859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-859) · [apr_skiplist.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-153) · [LMX adapter: os.lm2:859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f869fdb583a2d3b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_find_compare`](../../docs/core_catalog/bindings/os.lm2#L910)

  Return the next matching element in the skip list using the specified comparison function.

  **Call shape [`apr_skiplist_find_compare`](../../docs/core_catalog/bindings/os.lm2#L910):**

  ```lm2
  os\apr\skiplist_find_compare(input_sl input_data input_iter input_func)
  ```

  **C implementation:** [apr_skiplist.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-381)

  Source: [apr_skiplist.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-131) · [LMX adapter: os.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-898) · [apr_skiplist.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-140) · [LMX adapter: os.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_817768bcb84df6eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_free`](../../docs/core_catalog/bindings/os.lm2#L760)

  Free memory using the same mechanism as the skip list. If a pool was provided to apr_skiplist_init(), memory will be added to a free list maintained with the skip list and be available to operations on the skip list or to other calls to apr_skiplist_alloc(). Otherwise, memory will be freed using the C standard library heap functions.

  **Call shape [`apr_skiplist_free`](../../docs/core_catalog/bindings/os.lm2#L760):**

  ```lm2
  os\apr\skiplist_free(input_sl input_mem)
  ```

  **C implementation:** [apr_skiplist.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-132)

  Source: [apr_skiplist.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-78) · [LMX adapter: os.lm2:750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-750) · [apr_skiplist.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-88) · [LMX adapter: os.lm2:750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-750)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cb8814c0e4c1d123).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_getlist`](../../docs/core_catalog/bindings/os.lm2#L1509)

  Return the list maintained by the skip list abstraction.

  **Call shape [`apr_skiplist_getlist`](../../docs/core_catalog/bindings/os.lm2#L1509):**

  ```lm2
  os\apr\skiplist_getlist(input_sl)
  ```

  **C implementation:** [apr_skiplist.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-407)

  Source: [apr_skiplist.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-125) · [LMX adapter: os.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1503) · [apr_skiplist.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-129) · [LMX adapter: os.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1503)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5e3d2b0d4304015e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_height`](../../docs/core_catalog/bindings/os.lm2#L1541)

  Return the height of the list (number of skip paths), in O(1).

  **Call shape [`apr_skiplist_height`](../../docs/core_catalog/bindings/os.lm2#L1541):**

  ```lm2
  os\apr\skiplist_height(input_sl)
  ```

  **C implementation:** [apr_skiplist.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-805)

  Source: [apr_skiplist.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-340) · [LMX adapter: os.lm2:1535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1535) · [apr_skiplist.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-344) · [LMX adapter: os.lm2:1535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1535)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5c8b710c41614701).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_insert`](../../docs/core_catalog/bindings/os.lm2#L746)

  Insert an element into the skip list using the existing comparison function if it does not already exist. If no comparison function has been set for the skip list, the element will not be inserted and NULL will be returned.

  **Call shape [`apr_skiplist_insert`](../../docs/core_catalog/bindings/os.lm2#L746):**

  ```lm2
  os\apr\skiplist_insert(input_sl input_data)
  ```

  **C implementation:** [apr_skiplist.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-601)

  Source: [apr_skiplist.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-213) · [LMX adapter: os.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-729) · [apr_skiplist.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-221) · [LMX adapter: os.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-729)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6a9b950114caf5c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_insert_compare`](../../docs/core_catalog/bindings/os.lm2#L783)

  Insert an element into the skip list using the specified comparison function if it does not already exist.

  **Call shape [`apr_skiplist_insert_compare`](../../docs/core_catalog/bindings/os.lm2#L783):**

  ```lm2
  os\apr\skiplist_insert_compare(input_sl input_data input_comp)
  ```

  **C implementation:** [apr_skiplist.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-592)

  Source: [apr_skiplist.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-203) · [LMX adapter: os.lm2:765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-765) · [apr_skiplist.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-210) · [LMX adapter: os.lm2:765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-765)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_620e1ef06441c747).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_last`](../../docs/core_catalog/bindings/os.lm2#L877)

  Return the last matching element in the skip list using the current comparison function.

  **Call shape [`apr_skiplist_last`](../../docs/core_catalog/bindings/os.lm2#L877):**

  ```lm2
  os\apr\skiplist_last(input_sl input_data input_iter)
  ```

  **C implementation:** [apr_skiplist.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-400)

  Source: [apr_skiplist.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-168) · [LMX adapter: os.lm2:859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-859) · [apr_skiplist.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-176) · [LMX adapter: os.lm2:859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_92d72ea72b5439b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_last_compare`](../../docs/core_catalog/bindings/os.lm2#L894)

  Return the last matching element in the skip list using the specified comparison function.

  **Call shape [`apr_skiplist_last_compare`](../../docs/core_catalog/bindings/os.lm2#L894):**

  ```lm2
  os\apr\skiplist_last_compare(input_sl input_data input_iter input_comp)
  ```

  **C implementation:** [apr_skiplist.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-393)

  Source: [apr_skiplist.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-155) · [LMX adapter: os.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-882) · [apr_skiplist.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-164) · [LMX adapter: os.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-882)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_80a7b3bf158061a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_merge`](../../docs/core_catalog/bindings/os.lm2#L1488)

  Merge two skip lists. XXX SEMANTICS

  **Call shape [`apr_skiplist_merge`](../../docs/core_catalog/bindings/os.lm2#L1488):**

  ```lm2
  os\apr\skiplist_merge(input_sl1 input_sl2)
  ```

  **C implementation:** [apr_skiplist.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-839)

  Source: [apr_skiplist.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-368) · [LMX adapter: os.lm2:1480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1480) · [apr_skiplist.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-373) · [LMX adapter: os.lm2:1480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1480)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_64102e55fd811d81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_next`](../../docs/core_catalog/bindings/os.lm2#L939)

  Return the next element in the skip list. If iter points to a NULL value on entry, NULL will be returned.

  **Call shape [`apr_skiplist_next`](../../docs/core_catalog/bindings/os.lm2#L939):**

  ```lm2
  os\apr\skiplist_next(input_sl input_iter)
  ```

  **C implementation:** [apr_skiplist.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-415)

  Source: [apr_skiplist.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-179) · [LMX adapter: os.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-930) · [apr_skiplist.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-186) · [LMX adapter: os.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-930)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f648c139ab3a4f71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_peek`](../../docs/core_catalog/bindings/os.lm2#L1499)

  Return the first element in the skip list, leaving the element in the skip list. NULL will be returned if there are no elements

  **Call shape [`apr_skiplist_peek`](../../docs/core_catalog/bindings/os.lm2#L1499):**

  ```lm2
  os\apr\skiplist_peek(input_sl)
  ```

  **C implementation:** [apr_skiplist.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-790)

  Source: [apr_skiplist.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-327) · [LMX adapter: os.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1492) · [apr_skiplist.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-332) · [LMX adapter: os.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1492)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_51fba7ba690bfc8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_pop`](../../docs/core_catalog/bindings/os.lm2#L692)

  Return the first element in the skip list, removing the element from the skip list. NULL will be returned if there are no elements

  **Call shape [`apr_skiplist_pop`](../../docs/core_catalog/bindings/os.lm2#L692):**

  ```lm2
  os\apr\skiplist_pop(input_sl input_myfree)
  ```

  **C implementation:** [apr_skiplist.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-778)

  Source: [apr_skiplist.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-319) · [LMX adapter: os.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-683) · [apr_skiplist.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-325) · [LMX adapter: os.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-683)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_043797c40684c978).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_preheight`](../../docs/core_catalog/bindings/os.lm2#L1547)

  Return the predefined maximum height of the skip list.

  **Call shape [`apr_skiplist_preheight`](../../docs/core_catalog/bindings/os.lm2#L1547):**

  ```lm2
  os\apr\skiplist_preheight(input_sl)
  ```

  **C implementation:** [apr_skiplist.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-810)

  Source: [apr_skiplist.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-346) · [LMX adapter: os.lm2:1535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1535) · [apr_skiplist.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-350) · [LMX adapter: os.lm2:1535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1535)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2c93d4ebb5b045b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_previous`](../../docs/core_catalog/bindings/os.lm2#L947)

  Return the previous element in the skip list. If iter points to a NULL value on entry, NULL will be returned.

  **Call shape [`apr_skiplist_previous`](../../docs/core_catalog/bindings/os.lm2#L947):**

  ```lm2
  os\apr\skiplist_previous(input_sl input_iter)
  ```

  **C implementation:** [apr_skiplist.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-424)

  Source: [apr_skiplist.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-188) · [LMX adapter: os.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-930) · [apr_skiplist.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-195) · [LMX adapter: os.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-930)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fe42934ba09fcd6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_remove`](../../docs/core_catalog/bindings/os.lm2#L801)

  Remove an element from the skip list using the existing comparison function for locating the element. In the case of duplicates, the 1st entry will be removed. If the element is not found, 0 will be returned. Otherwise, the heightXXX will be returned. If no comparison function has been set for the skip list, the element will not be removed and 0 will be returned.

  **Call shape [`apr_skiplist_remove`](../../docs/core_catalog/bindings/os.lm2#L801):**

  ```lm2
  os\apr\skiplist_remove(input_sl input_data input_myfree)
  ```

  **C implementation:** [apr_skiplist.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-746)

  Source: [apr_skiplist.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-292) · [LMX adapter: os.lm2:788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-788) · [apr_skiplist.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-303) · [LMX adapter: os.lm2:788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-788)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2c834201de754cbc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_remove_all`](../../docs/core_catalog/bindings/os.lm2#L710)

  Remove all elements from the skip list.

  **Call shape [`apr_skiplist_remove_all`](../../docs/core_catalog/bindings/os.lm2#L710):**

  ```lm2
  os\apr\skiplist_remove_all(input_sl input_myfree)
  ```

  **C implementation:** [apr_skiplist.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-751)

  Source: [apr_skiplist.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-305) · [LMX adapter: os.lm2:696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-696) · [apr_skiplist.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-310) · [LMX adapter: os.lm2:696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-696)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c00c04170f05d87a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_remove_compare`](../../docs/core_catalog/bindings/os.lm2#L836)

  Remove an element from the skip list using the specified comparison function for locating the element. In the case of duplicates, the 1st entry will be removed. If the element is not found, 0 will be returned. Otherwise, the heightXXX will be returned.

  **Call shape [`apr_skiplist_remove_compare`](../../docs/core_catalog/bindings/os.lm2#L836):**

  ```lm2
  os\apr\skiplist_remove_compare(input_sl input_data input_myfree input_comp)
  ```

  **C implementation:** [apr_skiplist.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-717)

  Source: [apr_skiplist.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-279) · [LMX adapter: os.lm2:822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-822) · [apr_skiplist.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-289) · [LMX adapter: os.lm2:822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-822)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_50c47cb3e95e2f9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_remove_node`](../../docs/core_catalog/bindings/os.lm2#L925)

  Remove a node from the skip list.

  **Call shape [`apr_skiplist_remove_node`](../../docs/core_catalog/bindings/os.lm2#L925):**

  ```lm2
  os\apr\skiplist_remove_node(input_sl input_iter input_myfree)
  ```

  **C implementation:** [apr_skiplist.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-700)

  Source: [apr_skiplist.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-269) · [LMX adapter: os.lm2:915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-915) · [apr_skiplist.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-275) · [LMX adapter: os.lm2:915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-915)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_801e2b4b717d26fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_replace`](../../docs/core_catalog/bindings/os.lm2#L817)

  Add an element into the skip list using the existing comparison function removing the existing duplicates. If no comparison function has been set for the skip list, the element will not be inserted, none will be replaced, and NULL will be returned.

  **Call shape [`apr_skiplist_replace`](../../docs/core_catalog/bindings/os.lm2#L817):**

  ```lm2
  os\apr\skiplist_replace(input_sl input_data input_myfree)
  ```

  **C implementation:** [apr_skiplist.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-630)

  Source: [apr_skiplist.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-257) · [LMX adapter: os.lm2:805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-805) · [apr_skiplist.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-266) · [LMX adapter: os.lm2:805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7ffec6ccde8ab614).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_replace_compare`](../../docs/core_catalog/bindings/os.lm2#L854)

  Add an element into the skip list using the specified comparison function removing the existing duplicates. If no comparison function has been set for the skip list, the element will not be inserted, none will be replaced, and NULL will be returned.

  **Call shape [`apr_skiplist_replace_compare`](../../docs/core_catalog/bindings/os.lm2#L854):**

  ```lm2
  os\apr\skiplist_replace_compare(input_sl input_data input_myfree input_comp)
  ```

  **C implementation:** [apr_skiplist.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-620)

  Source: [apr_skiplist.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-243) · [LMX adapter: os.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-840) · [apr_skiplist.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-253) · [LMX adapter: os.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-840)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b18dff08a1e78bca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\skiplist_size`](../../docs/core_catalog/bindings/os.lm2#L1557)

  Return the size of the list (number of elements), in O(1).

  **Call shape [`apr_skiplist_size`](../../docs/core_catalog/bindings/os.lm2#L1557):**

  ```lm2
  os\apr\skiplist_size(input_sl)
  ```

  <a id="worked-capi_22aaadfb0d4800eb"></a>
  **LMX example · `apr_skiplist_size`**

  Compare the result of `skiplist_size` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := os\apr\skiplist_size(sl)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [apr_skiplist.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftables%2Fapr_skiplist.c&lang=en#line-800)

  Source: [apr_skiplist.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-334) · [LMX adapter: os.lm2:1551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1551) · [apr_skiplist.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_skiplist.h&lang=en#line-338) · [LMX adapter: os.lm2:1551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1551)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_22aaadfb0d4800eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Characters, strings and conversions

Supporting functions compare and convert textual values.

| Arguments | Purpose and use |
| --- | --- |
| `str`, `string`, `c`, `value`, `base` | Character helpers take a character code; first/last occurrence searches for c in str. Integer-to-string takes a number and radix base. |
| `buffer`, `len` | UCS-2 → UTF-8 writes buffer with byte capacity len. |
| `a`, `b`, `n` | Case-insensitive comparison takes two strings; n limits comparison to their first n bytes. |

- [`os\char_first_occurence`](../../docs/core_catalog/bindings/os.lm2#L2363)

  **Call shape [`gb_char_first_occurence`](../../docs/core_catalog/bindings/os.lm2#L2363):**

  ```lm2
  os\gb\char_first_occurence(input_str input_c)
  ```

  **Implementation in header:** [gb.h:6260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6260) · [LMX adapter: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2356)

  Source: [gb.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1381) · [LMX adapter: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2356)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0a3ec27a5f0de4c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1381 (gb: gb_char_first_occurence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1381) · [LMX adapter: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2356)

- [`os\char_is_alpha`](../../docs/core_catalog/bindings/os.lm2#L2038)

  **Call shape [`gb_char_is_alpha`](../../docs/core_catalog/bindings/os.lm2#L2038):**

  ```lm2
  os\gb\char_is_alpha(input_c)
  ```

  **Implementation in header:** [gb.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6040) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

  Source: [gb.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1357) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_79d4dc89deacd6e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1357 (gb: gb_char_is_alpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1357) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

- [`os\char_is_alphanumeric`](../../docs/core_catalog/bindings/os.lm2#L2043)

  **Call shape [`gb_char_is_alphanumeric`](../../docs/core_catalog/bindings/os.lm2#L2043):**

  ```lm2
  os\gb\char_is_alphanumeric(input_c)
  ```

  <a id="worked-capi_b9545684c2539ab4"></a>
  **LMX example · `gb_char_is_alphanumeric`**

  Collect the inputs of `char_is_alphanumeric` in one method description.

  ```lm2
  ReadCharIsAlphanumeric:
      char: c
      return: os\gb\b32
      run:
          return: os\gb\char_is_alphanumeric(c)
  ```

  Calling `run` yields a `b32` value that another method of the same input type can receive.

  **Implementation in header:** [gb.h:6047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6047) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

  Source: [gb.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1358) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b9545684c2539ab4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1358 (gb: gb_char_is_alphanumeric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1358) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

- [`os\char_is_digit`](../../docs/core_catalog/bindings/os.lm2#L2048)

  **Call shape [`gb_char_is_digit`](../../docs/core_catalog/bindings/os.lm2#L2048):**

  ```lm2
  os\gb\char_is_digit(input_c)
  ```

  **Implementation in header:** [gb.h:6026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6026) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

  Source: [gb.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1355) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_90e1c678f2d290b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1355 (gb: gb_char_is_digit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1355) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

- [`os\char_is_hex_digit`](../../docs/core_catalog/bindings/os.lm2#L2053)

  **Call shape [`gb_char_is_hex_digit`](../../docs/core_catalog/bindings/os.lm2#L2053):**

  ```lm2
  os\gb\char_is_hex_digit(input_c)
  ```

  **Implementation in header:** [gb.h:6032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6032) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

  Source: [gb.h:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1356) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8d0622a2860cb52c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1356 (gb: gb_char_is_hex_digit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1356) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

- [`os\char_is_space`](../../docs/core_catalog/bindings/os.lm2#L2058)

  **Call shape [`gb_char_is_space`](../../docs/core_catalog/bindings/os.lm2#L2058):**

  ```lm2
  os\gb\char_is_space(input_c)
  ```

  **Implementation in header:** [gb.h:6015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6015) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

  Source: [gb.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1354) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_753a3e0d92b56f2c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1354 (gb: gb_char_is_space)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1354) · [LMX adapter: os.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2033)

- [`os\char_last_occurence`](../../docs/core_catalog/bindings/os.lm2#L2369)

  **Call shape [`gb_char_last_occurence`](../../docs/core_catalog/bindings/os.lm2#L2369):**

  ```lm2
  os\gb\char_last_occurence(input_str input_c)
  ```

  **Implementation in header:** [gb.h:6271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6271) · [LMX adapter: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2356)

  Source: [gb.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1382) · [LMX adapter: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2356)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe1614ca8209e761).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1382 (gb: gb_char_last_occurence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1382) · [LMX adapter: os.lm2:2356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2356)

- [`os\char_to_lower`](../../docs/core_catalog/bindings/os.lm2#L2024)

  /////////////////////////////////////////////////////////////

  **Call shape [`gb_char_to_lower`](../../docs/core_catalog/bindings/os.lm2#L2024):**

  ```lm2
  os\gb\char_to_lower(input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Char Functions

  </details>

  **Implementation in header:** [gb.h:6003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6003) · [LMX adapter: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2018)

  Source: [gb.h:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1346) · [LMX adapter: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2018) · [gb.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1352) · [LMX adapter: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2018)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c74dca6e262e96e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1352 (gb: gb_char_to_lower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1352) · [LMX adapter: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2018)

- [`os\char_to_upper`](../../docs/core_catalog/bindings/os.lm2#L2029)

  **Call shape [`gb_char_to_upper`](../../docs/core_catalog/bindings/os.lm2#L2029):**

  ```lm2
  os\gb\char_to_upper(input_c)
  ```

  **Implementation in header:** [gb.h:6009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6009) · [LMX adapter: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2018)

  Source: [gb.h:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1353) · [LMX adapter: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2018)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_44b76cc98929ab3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1353 (gb: gb_char_to_upper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1353) · [LMX adapter: os.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2018)

- [`os\digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2067)

  **Call shape [`gb_digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2067):**

  ```lm2
  os\gb\digit_to_int(input_c)
  ```

  **Implementation in header:** [gb.h:6051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6051) · [LMX adapter: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2062)

  Source: [gb.h:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1359) · [LMX adapter: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2062)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_897f8836c285c580).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1359 (gb: gb_digit_to_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1359) · [LMX adapter: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2062)

- [`os\hex_digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2072)

  **Call shape [`gb_hex_digit_to_int`](../../docs/core_catalog/bindings/os.lm2#L2072):**

  ```lm2
  os\gb\hex_digit_to_int(input_c)
  ```

  **Implementation in header:** [gb.h:6055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6055) · [LMX adapter: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2062)

  Source: [gb.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1360) · [LMX adapter: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2062)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_be538fc6bd3a4758).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1360 (gb: gb_hex_digit_to_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1360) · [LMX adapter: os.lm2:2062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2062)

- [`os\i64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2464)

  **Call shape [`gb_i64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2464):**

  ```lm2
  os\gb\i64_to_str(input_value input_string input_base)
  ```

  **Implementation in header:** [gb.h:6403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6403) · [LMX adapter: os.lm2:2456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2456)

  Source: [gb.h:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1392) · [LMX adapter: os.lm2:2456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2456)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_390abbf68a7bc06a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1392 (gb: gb_i64_to_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1392) · [LMX adapter: os.lm2:2456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2456)

- [`os\u64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2786)

  **Call shape [`gb_u64_to_str`](../../docs/core_catalog/bindings/os.lm2#L2786):**

  ```lm2
  os\gb\u64_to_str(input_value input_string input_base)
  ```

  **Implementation in header:** [gb.h:6429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6429) · [LMX adapter: os.lm2:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2778)

  Source: [gb.h:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1393) · [LMX adapter: os.lm2:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2778)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fd31bd3085212627).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1393 (gb: gb_u64_to_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1393) · [LMX adapter: os.lm2:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2778)

- [`os\ucs2_to_utf8`](../../docs/core_catalog/bindings/os.lm2#L2773)

  **Call shape [`gb_ucs2_to_utf8`](../../docs/core_catalog/bindings/os.lm2#L2773):**

  ```lm2
  os\gb\ucs2_to_utf8(input_buffer input_len input_str)
  ```

  **Implementation in header:** [gb.h:6810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6810) · [LMX adapter: os.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2764)

  Source: [gb.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1408) · [LMX adapter: os.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2764)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e830254c2dc3628b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1408 (gb: gb_ucs2_to_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1408) · [LMX adapter: os.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2764)

- [`os\ucs2_to_utf8_buf`](../../docs/core_catalog/bindings/os.lm2#L2933)

  **Call shape [`gb_ucs2_to_utf8_buf`](../../docs/core_catalog/bindings/os.lm2#L2933):**

  ```lm2
  os\gb\ucs2_to_utf8_buf(input_str)
  ```

  **Implementation in header:** [gb.h:6854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6854) · [LMX adapter: os.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2928)

  Source: [gb.h:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1410) · [LMX adapter: os.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2928)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_17c6a93c9c3793df).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1410 (gb: gb_ucs2_to_utf8_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1410) · [LMX adapter: os.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2928)

- [`os\strcasecmp`](../../docs/core_catalog/bindings/os.lm2#L429)

  A couple of prototypes for functions in case some platform doesn't have it

  **Call shape [`strcasecmp`](../../docs/core_catalog/bindings/os.lm2#L429):**

  ```lm2
  os\apr\strcasecmp(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The following two routines were donated for SVR4 by Andreas Vogel

  </details>

  **C implementation:** [apr_cpystrn.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=en#line-248)

  Source: [apr_cpystrn.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=en#line-246) · [apr_general.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-121) · [LMX adapter: os.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-421)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bb9748c98bd1db26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\strncasecmp`](../../docs/core_catalog/bindings/os.lm2#L473)

  **Call shape [`strncasecmp`](../../docs/core_catalog/bindings/os.lm2#L473):**

  ```lm2
  os\apr\strncasecmp(input_a input_b input_n)
  ```

  **C implementation:** [apr_cpystrn.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=en#line-267)

  Source: [apr_general.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_general.h&lang=en#line-133) · [LMX adapter: os.lm2:464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-464)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2fdef6af28758033).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="example-capi_c74dca6e262e96e0"></a>
#### LMX example · `gb_char_to_lower`

In ASCII the capital letter A has code 65. Convert it to lower case.

```lm2
LowercaseLetter:
    return: char
    run:
        char: code := 65
        return: os\gb\char_to_lower(code)
```

The result is 97, the code for a. This operation works on a single ASCII character.

[`gb_char_to_lower`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c74dca6e262e96e0) · [Reference inputs](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2#L61)

**Practical examples**

- [Grow a string that owns its storage](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#scenario-more_systems_gb_string_growth)

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `arena`, `tmp_mem` | Scratch memory or an arena selects temporary storage; begin returns checkpoint tmp_mem, and end releases allocations made after it. |
| `allocator_data`, `type`, `size`, `alignment`, `old_memory`, `old_size`, `flags` | The allocator callback takes the operation type, byte size/alignment and the old allocation for resize. |
| `addr`, `vm`, `ptr` | VM alloc/free takes a requested address/mapping description; scratch is_in_use checks whether ptr belongs to an active scratch allocation. |

- [`os\scratch_allocator`](../../docs/core_catalog/bindings/os.lm2#L2923)

  Allocation Types: alloc, free, free_all, resize

  **Call shape [`gb_scratch_allocator`](../../docs/core_catalog/bindings/os.lm2#L2923):**

  ```lm2
  os\gb\scratch_allocator(input_s)
  ```

  <a id="worked-capi_9ae8f54c876bbf9a"></a>
  **LMX example · `gb_scratch_allocator`**

  Collect the inputs of `scratch_allocator` in one method description.

  ```lm2
  ReadScratchAllocator:
      @os\gb\gbScratchMemory: s
      return: os\gb\gbAllocator
      run:
          return: os\gb\scratch_allocator(s)
  ```

  Calling `run` yields a `gbAllocator` value that another method of the same input type can receive.

  **Implementation in header:** [gb.h:5715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5715) · [LMX adapter: os.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2916)

  Source: [gb.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1287) · [LMX adapter: os.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2916) · [gb.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1288) · [LMX adapter: os.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2916)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9ae8f54c876bbf9a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1288 (gb: gb_scratch_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1288) · [LMX adapter: os.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2916)

- [`os\scratch_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L2486)

  **Call shape [`gb_scratch_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L2486):**

  ```lm2
  os\gb\scratch_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Source: [gb.h:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1289) · [LMX adapter: os.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2469)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_816fd9b4a53d7376).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1289 (gb: gb_scratch_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1289) · [LMX adapter: os.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2469)

- [`os\scratch_memory_is_in_use`](../../docs/core_catalog/bindings/os.lm2#L2733)

  **Call shape [`gb_scratch_memory_is_in_use`](../../docs/core_catalog/bindings/os.lm2#L2733):**

  ```lm2
  os\gb\scratch_memory_is_in_use(input_s input_ptr)
  ```

  **Implementation in header:** [gb.h:5707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5707) · [LMX adapter: os.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2725)

  Source: [gb.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1284) · [LMX adapter: os.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2725)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_32dfc451a0b98b17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1284 (gb: gb_scratch_memory_is_in_use)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1284) · [LMX adapter: os.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2725)

- [`os\temp_arena_memory_begin`](../../docs/core_catalog/bindings/os.lm2#L2863)

  **Call shape [`gb_temp_arena_memory_begin`](../../docs/core_catalog/bindings/os.lm2#L2863):**

  ```lm2
  os\gb\temp_arena_memory_begin(input_arena)
  ```

  **Implementation in header:** [gb.h:5410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5410) · [LMX adapter: os.lm2:2858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2858)

  Source: [gb.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1187) · [LMX adapter: os.lm2:2858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2858)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f14fc4a2feff298c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1187 (gb: gb_temp_arena_memory_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1187) · [LMX adapter: os.lm2:2858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2858)

- [`os\temp_arena_memory_end`](../../docs/core_catalog/bindings/os.lm2#L2251)

  **Call shape [`gb_temp_arena_memory_end`](../../docs/core_catalog/bindings/os.lm2#L2251):**

  ```lm2
  os\gb\temp_arena_memory_end(input_tmp_mem)
  ```

  **Implementation in header:** [gb.h:5418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5418) · [LMX adapter: os.lm2:2247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2247)

  Source: [gb.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1188) · [LMX adapter: os.lm2:2247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2247)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_10f36c3774c9eb99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1188 (gb: gb_temp_arena_memory_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1188) · [LMX adapter: os.lm2:2247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2247)

- [`os\vm_alloc`](../../docs/core_catalog/bindings/os.lm2#L2498)

  **Call shape [`gb_vm_alloc`](../../docs/core_catalog/bindings/os.lm2#L2498):**

  ```lm2
  os\gb\vm_alloc(input_addr input_size)
  ```

  **Implementation in header — source variants:** [gb.h:5190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5190) · [LMX adapter: os.lm2:2491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2491) · [gb.h:5251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5251) · [LMX adapter: os.lm2:2491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2491)

  Source: [gb.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1069) · [LMX adapter: os.lm2:2491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2491)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_afb4501447584fdf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1069 (gb: gb_vm_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1069) · [LMX adapter: os.lm2:2491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2491)

- [`os\vm_free`](../../docs/core_catalog/bindings/os.lm2#L2291)

  **Call shape [`gb_vm_free`](../../docs/core_catalog/bindings/os.lm2#L2291):**

  ```lm2
  os\gb\vm_free(input_vm)
  ```

  **Implementation in header — source variants:** [gb.h:5198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5198) · [LMX adapter: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2286) · [gb.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5259) · [LMX adapter: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2286)

  Source: [gb.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1070) · [LMX adapter: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2286)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f2960eb1fea78028).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1070 (gb: gb_vm_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1070) · [LMX adapter: os.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2286)

### Platform and processor capabilities

Queries return properties of the current platform, devices and available instruction sets.

| Arguments | Purpose and use |
| --- | --- |
| `width`, `height`, `bits_per_pixel` | Pixel dimensions and bits per pixel form a gbVideoMode value. |
| `mode` | A gbVideoMode value is passed to the mode-availability check. |

- [`os\video_mode`](../../docs/core_catalog/bindings/os.lm2#L2320)

  **Call shape [`gb_video_mode`](../../docs/core_catalog/bindings/os.lm2#L2320):**

  ```lm2
  os\gb\video_mode(input_width input_height input_bits_per_pixel)
  ```

  **Implementation in header:** [gb.h:10763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10763) · [LMX adapter: os.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2311)

  Source: [gb.h:2495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2495) · [LMX adapter: os.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2311)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d43d557636583d92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2495 (gb: gb_video_mode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2495) · [LMX adapter: os.lm2:2311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2311)

- [`os\video_mode_is_valid`](../../docs/core_catalog/bindings/os.lm2#L2271)

  **Call shape [`gb_video_mode_is_valid`](../../docs/core_catalog/bindings/os.lm2#L2271):**

  ```lm2
  os\gb\video_mode_is_valid(input_mode)
  ```

  <a id="worked-capi_c9110a952cdb67a9"></a>
  **LMX example · `gb_video_mode_is_valid`**

  Collect the inputs of `video_mode_is_valid` in one method description.

  ```lm2
  ReadVideoModeIsValid:
      os\gb\gbVideoMode: mode
      return: os\gb\b32
      run:
          return: os\gb\video_mode_is_valid(mode)
  ```

  Calling `run` yields a `b32` value that another method of the same input type can receive.

  **Implementation in header:** [gb.h:10771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10771) · [LMX adapter: os.lm2:2266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2266)

  Source: [gb.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2496) · [LMX adapter: os.lm2:2266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2266)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c9110a952cdb67a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2496 (gb: gb_video_mode_is_valid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2496) · [LMX adapter: os.lm2:2266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2266)

[All operator groups](../operators.en.md)
