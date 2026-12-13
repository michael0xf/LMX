# Time

Time — the Apache APR, Apache APR-util, gb and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os\time`.

Measure a duration from clock differences and represent a date with calendar fields and a time zone. Units depend on the method; a counter’s frequency converts its readings to seconds.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L13964) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L13679) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L13912) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L13986) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Contents

- [Clocks and time measurement](#purpose-clock)
- [Calendar and conversions](#purpose-calendar)
- [Waiting and intervals](#purpose-waiting)

<a id="purpose-clock"></a>
## Clocks and time measurement

Counter differences and frequency determine elapsed time.

| Arguments | Meaning and use |
| --- | --- |
| `interval` | Initial timer delay: milliseconds for SDL_AddTimer, nanoseconds for SDL_AddTimerNS. |
| `callback`, `userdata` | The callback receives userdata, the timer ID and the current interval. It returns the next interval in the same units; 0 stops repetition. SDL invokes it on a separate thread, so its data must remain available and shared access must be synchronized. |
| `ms`, `ns` | Delay duration: SDL_Delay takes milliseconds; SDL_DelayNS and SDL_DelayPrecise take nanoseconds. The actual delay may be longer. |
| `id` | The ID returned by SDL_AddTimer or SDL_AddTimerNS; SDL_RemoveTimer cancels that timer. |
| `p` | The APR pool whose lifetime bounds the finer clock resolution requested by apr_time_clock_hires. This is the resource owner, not a time value. |

Clock-reading methods take no arguments. SDL_GetTicks/SDL_GetTicksNS return milliseconds/nanoseconds since SDL initialization. Divide the difference between SDL_GetPerformanceCounter readings by SDL_GetPerformanceFrequency to obtain seconds. apr_time_now returns microseconds since the Unix epoch; gb_time_now returns a high-resolution clock reading in seconds, suitable for measuring an interval by subtraction.

- [`os\time\AddTimer`](../../docs/core_catalog/bindings/os.lm2#L14211)

  Call a callback function at a future time.

  **Result:** a timer ID or 0 on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_AddTimer`](../../docs/core_catalog/bindings/os.lm2#L14211):**

  ```lm2
  os\time\sdl\AddTimer(input_interval input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback function is passed the current timer interval and the user
  supplied parameter from the SDL_AddTimer() call and should return the next
  timer interval. If the value returned from the callback is 0, the timer is
  canceled and will be removed.

  The callback is run on a separate thread, and for short timeouts can
  potentially be called before this function returns.

  Timers take into account the amount of time it took to execute the
  callback. For example, if the callback took 250 ms to execute and returned
  1000 (ms), the timer would only wait another 750 ms before its next
  iteration.

  Timing may be inexact due to OS scheduling. Be sure to note the current
  time with SDL_GetTicksNS() or SDL_GetPerformanceCounter() in case your
  callback needs to adjust for variances.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddTimerNS
  sa: SDL_RemoveTimer

  </details>

  **C implementation — source variants:** [SDL_timer.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=en#line-361) · [SDL_timer.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=en#line-495)

  Source: [SDL_timer.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-334) · [LMX adapter: os.lm2:14200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14200) · [SDL_timer.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-368) · [LMX adapter: os.lm2:14200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14200)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3bf12b1989356ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AddTimer](https://wiki.libsdl.org/SDL3/SDL_AddTimer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\AddTimerNS`](../../docs/core_catalog/bindings/os.lm2#L14227)

  Call a callback function at a future time.

  **Result:** a timer ID or 0 on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_AddTimerNS`](../../docs/core_catalog/bindings/os.lm2#L14227):**

  ```lm2
  os\time\sdl\AddTimerNS(input_interval input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback function is passed the current timer interval and the user
  supplied parameter from the SDL_AddTimerNS() call and should return the
  next timer interval. If the value returned from the callback is 0, the
  timer is canceled and will be removed.

  The callback is run on a separate thread, and for short timeouts can
  potentially be called before this function returns.

  Timers take into account the amount of time it took to execute the
  callback. For example, if the callback took 250 ns to execute and returned
  1000 (ns), the timer would only wait another 750 ns before its next
  iteration.

  Timing may be inexact due to OS scheduling. Be sure to note the current
  time with SDL_GetTicksNS() or SDL_GetPerformanceCounter() in case your
  callback needs to adjust for variances.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddTimer
  sa: SDL_RemoveTimer

  </details>

  **C implementation — source variants:** [SDL_timer.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=en#line-366) · [SDL_timer.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=en#line-500)

  Source: [SDL_timer.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-396) · [LMX adapter: os.lm2:14216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14216) · [SDL_timer.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-430) · [LMX adapter: os.lm2:14216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14216)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f4d504457f74755).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AddTimerNS](https://wiki.libsdl.org/SDL3/SDL_AddTimerNS) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\Delay`](../../docs/core_catalog/bindings/os.lm2#L14099)

  Wait a specified number of milliseconds before returning.

  **Call shape [`SDL_Delay`](../../docs/core_catalog/bindings/os.lm2#L14099):**

  ```lm2
  os\time\sdl\Delay(input_ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function waits a specified number of milliseconds before returning. It
  waits at least the specified time, but possibly longer due to OS
  scheduling.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DelayNS
  sa: SDL_DelayPrecise

  </details>

  **C implementation:** [SDL_timer.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=en#line-676)

  Source: [SDL_timer.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-247) · [LMX adapter: os.lm2:14094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14094) · [SDL_timer.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-263) · [LMX adapter: os.lm2:14094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14094)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2b23fe8bba21011).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Delay](https://wiki.libsdl.org/SDL3/SDL_Delay) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\DelayNS`](../../docs/core_catalog/bindings/os.lm2#L14119)

  Wait a specified number of nanoseconds before returning.

  **Call shape [`SDL_DelayNS`](../../docs/core_catalog/bindings/os.lm2#L14119):**

  ```lm2
  os\time\sdl\DelayNS(input_ns)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function waits a specified number of nanoseconds before returning. It
  waits at least the specified time, but possibly longer due to OS
  scheduling.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Delay
  sa: SDL_DelayPrecise

  </details>

  **C implementation:** [SDL_timer.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=en#line-681)

  Source: [SDL_timer.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-265) · [LMX adapter: os.lm2:14114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14114) · [SDL_timer.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-281) · [LMX adapter: os.lm2:14114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14114)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c6747d77230be93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DelayNS](https://wiki.libsdl.org/SDL3/SDL_DelayNS) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\DelayPrecise`](../../docs/core_catalog/bindings/os.lm2#L14125)

  Wait a specified number of nanoseconds before returning.

  **Call shape [`SDL_DelayPrecise`](../../docs/core_catalog/bindings/os.lm2#L14125):**

  ```lm2
  os\time\sdl\DelayPrecise(input_ns)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function waits a specified number of nanoseconds before returning. It
  will attempt to wait as close to the requested time as possible, busy
  waiting if necessary, but could return later due to OS scheduling.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_Delay
  sa: SDL_DelayNS

  </details>

  **C implementation:** [SDL_timer.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=en#line-686)

  Source: [SDL_timer.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-283) · [LMX adapter: os.lm2:14114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14114) · [SDL_timer.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-299) · [LMX adapter: os.lm2:14114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14114)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_973e356b3d09498b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DelayPrecise](https://wiki.libsdl.org/SDL3/SDL_DelayPrecise) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\GetPerformanceCounter`](../../docs/core_catalog/bindings/os.lm2#L14266)

  Get the current value of the high resolution counter.

  **Result:** the current counter value.

  **Call shape [`SDL_GetPerformanceCounter`](../../docs/core_catalog/bindings/os.lm2#L14266):**

  ```lm2
  os\time\sdl\GetPerformanceCounter()
  ```

  <a id="worked-capi_6bb413ce873e9c02"></a>
  **LMX example · `SDL_GetPerformanceCounter`**

  Collect the inputs of `GetPerformanceCounter` in one method description.

  ```lm2
  ReadGetPerformanceCounter:
      return: os\time\sdl\Uint64
      run:
          return: os\time\sdl\GetPerformanceCounter()
  ```

  Calling `run` yields a `Uint64` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  This function is typically used for profiling.

  The counter values are only meaningful relative to each other. Differences
  between values can be converted to times by using
  SDL_GetPerformanceFrequency().

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPerformanceFrequency

  </details>

  <details>
  <summary>C implementation — source variants (7)</summary>

  - [haiku/SDL_systimer.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fhaiku%2FSDL_systimer.c&lang=en#line-28)
  - [n3ds/SDL_systimer.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fn3ds%2FSDL_systimer.c&lang=en#line-28)
  - [ps2/SDL_systimer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fps2%2FSDL_systimer.c&lang=en#line-32)
  - [psp/SDL_systimer.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fpsp%2FSDL_systimer.c&lang=en#line-33)
  - [unix/SDL_systimer.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Funix%2FSDL_systimer.c&lang=en#line-87)
  - [vita/SDL_systimer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fvita%2FSDL_systimer.c&lang=en#line-32)
  - [windows/SDL_systimer.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fwindows%2FSDL_systimer.c&lang=en#line-27)

  </details>

  Source: [SDL_timer.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-215) · [LMX adapter: os.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14259) · [SDL_timer.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-232) · [LMX adapter: os.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14259)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bb413ce873e9c02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPerformanceCounter](https://wiki.libsdl.org/SDL3/SDL_GetPerformanceCounter) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\GetPerformanceFrequency`](../../docs/core_catalog/bindings/os.lm2#L14273)

  Get the count per second of the high resolution counter.

  **Result:** a platform-specific count per second.

  **Call shape [`SDL_GetPerformanceFrequency`](../../docs/core_catalog/bindings/os.lm2#L14273):**

  ```lm2
  os\time\sdl\GetPerformanceFrequency()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPerformanceCounter

  </details>

  <details>
  <summary>C implementation — source variants (7)</summary>

  - [haiku/SDL_systimer.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fhaiku%2FSDL_systimer.c&lang=en#line-33)
  - [n3ds/SDL_systimer.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fn3ds%2FSDL_systimer.c&lang=en#line-33)
  - [ps2/SDL_systimer.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fps2%2FSDL_systimer.c&lang=en#line-37)
  - [psp/SDL_systimer.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fpsp%2FSDL_systimer.c&lang=en#line-40)
  - [unix/SDL_systimer.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Funix%2FSDL_systimer.c&lang=en#line-120)
  - [vita/SDL_systimer.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fvita%2FSDL_systimer.c&lang=en#line-37)
  - [windows/SDL_systimer.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2Fwindows%2FSDL_systimer.c&lang=en#line-35)

  </details>

  Source: [SDL_timer.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-234) · [LMX adapter: os.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14259) · [SDL_timer.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-245) · [LMX adapter: os.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14259)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2819ceea3baf7ee2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPerformanceFrequency](https://wiki.libsdl.org/SDL3/SDL_GetPerformanceFrequency) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\GetTicks`](../../docs/core_catalog/bindings/os.lm2#L14281)

  Get the number of milliseconds that have elapsed since the SDL library initialization.

  **Result:** an unsigned 64‑bit integer that represents the number of
  milliseconds that have elapsed since the SDL library was
  initialized (typically via a call to SDL_Init).

  **Call shape [`SDL_GetTicks`](../../docs/core_catalog/bindings/os.lm2#L14281):**

  ```lm2
  os\time\sdl\GetTicks()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTicksNS

  </details>

  **C implementation:** [SDL_timer.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=en#line-658)

  Source: [SDL_timer.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-187) · [LMX adapter: os.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14259) · [SDL_timer.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-201) · [LMX adapter: os.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14259)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b2f3e40e04eb624).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTicks](https://wiki.libsdl.org/SDL3/SDL_GetTicks) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\GetTicksNS`](../../docs/core_catalog/bindings/os.lm2#L14288)

  Get the number of nanoseconds since SDL library initialization.

  **Result:** an unsigned 64-bit value representing the number of nanoseconds
  since the SDL library initialized.

  **Call shape [`SDL_GetTicksNS`](../../docs/core_catalog/bindings/os.lm2#L14288):**

  ```lm2
  os\time\sdl\GetTicksNS()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_timer.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=en#line-640)

  Source: [SDL_timer.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-203) · [LMX adapter: os.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14259) · [SDL_timer.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-213) · [LMX adapter: os.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14259)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3fde2fa3172db35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTicksNS](https://wiki.libsdl.org/SDL3/SDL_GetTicksNS) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\RemoveTimer`](../../docs/core_catalog/bindings/os.lm2#L14066)

  Remove a timer created with SDL_AddTimer().

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RemoveTimer`](../../docs/core_catalog/bindings/os.lm2#L14066):**

  ```lm2
  os\time\sdl\RemoveTimer(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddTimer

  </details>

  **C implementation — source variants:** [SDL_timer.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=en#line-371) · [SDL_timer.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftimer%2FSDL_timer.c&lang=en#line-505)

  Source: [SDL_timer.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-432) · [LMX adapter: os.lm2:14059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14059) · [SDL_timer.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_timer.h&lang=en#line-445) · [LMX adapter: os.lm2:14059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14059)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d29de24a6119a60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RemoveTimer](https://wiki.libsdl.org/SDL3/SDL_RemoveTimer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\time_clock_hires`](../../docs/core_catalog/bindings/os.lm2#L13888)

  Improve the clock resolution for the lifetime of the given pool. Generally this is only desirable on benchmarking and other very time-sensitive applications, and has no impact on most platforms.

  **Call shape [`apr_time_clock_hires`](../../docs/core_catalog/bindings/os.lm2#L13888):**

  ```lm2
  os\time\apr\time_clock_hires(input_p)
  ```

  **C implementation — source variants:** [unix/time.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-347) · [win32/time.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-322) · [win32/time.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-334)

  Source: [apr_time.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-223) · [LMX adapter: os.lm2:13882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13882) · [apr_time.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-229) · [LMX adapter: os.lm2:13882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13882)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ed2162fe7a0e0f9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\time\time_now`](../../docs/core_catalog/bindings/os.lm2#L13877)

  **Result:** the current time

  **Call shape [`apr_time_now`](../../docs/core_catalog/bindings/os.lm2#L13877):**

  ```lm2
  os\time\apr\time_now()
  ```

  **C implementation — source variants:** [unix/time.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-74) · [win32/time.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-90)

  Source: [apr_time.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-84) · [LMX adapter: os.lm2:13871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13871) · [apr_time.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-87) · [LMX adapter: os.lm2:13871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13871)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ec5bf39100b0e76b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\time\gb\time_now`](../../docs/core_catalog/bindings/os.lm2#L13981)

  **Call shape [`gb_time_now`](../../docs/core_catalog/bindings/os.lm2#L13981):**

  ```lm2
  os\time\gb\time_now()
  ```

  **Implementation in header — source variants:** [gb.h:8719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8719) · [LMX adapter: os.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13976) · [gb.h:8752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8752) · [LMX adapter: os.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13976)

  Source: [gb.h:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2119) · [LMX adapter: os.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13976)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe7bf01dad07fbb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2119 (gb: gb_time_now)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2119) · [LMX adapter: os.lm2:13976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13976)

<a id="purpose-calendar"></a>
## Calendar and conversions

A calendar representation splits time into a date and time of day under the selected time-zone rules.

| Arguments | Meaning and use |
| --- | --- |
| `dt`, `ticks`, `localTime` | SDL_DateTimeToTime reads the calendar fields in dt and writes ticks; SDL_TimeToDateTime reads ticks and fills dt. SDL_Time is measured in nanoseconds since the Unix epoch. localTime selects local time when converting ticks; false selects UTC. |
| `dateFormat`, `timeFormat` | Output pointers for the system locale's preferred date and time formats. Either may be NULL when that result is not needed. |
| `t`, `date_str` | t is the input APR time in microseconds since the Unix epoch; date_str is the output string. apr_ctime requires APR_CTIME_LEN (25) bytes, and apr_rfc822_date requires APR_RFC822_DATE_LEN (30), including the terminating NUL. |
| `s`, `max`, `retsize` | In apr_strftime, s is the output buffer, max is its byte capacity including room for NUL, and retsize receives the written string length excluding NUL. |
| `format`, `tm` | format is a strftime format string and tm contains the input apr_time_exp_t calendar fields; both are used to produce s. |
| `input`, `result` | apr_time_exp_gmt reads numeric input time and writes calendar fields to result. apr_time_exp_gmt_get reverses this: it reads input fields and writes numeric result time, accounting for the timezone offset. Numeric apr_time_t values use microseconds since the Unix epoch. |
| `date` | Input string for apr_date_parse_http or apr_date_parse_rfc. The result is APR time in microseconds; 0 indicates an invalid or out-of-range date. |
| `data`, `mask` | The input string and apr_date_checkmask pattern: @ means uppercase letter, $ lowercase letter, & hexadecimal digit, # digit, ~ digit or space, and * the remaining text. Other characters match literally; the result is 1 for a match and 0 otherwise. |

- [`os\time\DateTimeToTime`](../../docs/core_catalog/bindings/os.lm2#L14255)

  Converts a calendar time to an SDL_Time in nanoseconds since the epoch.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_DateTimeToTime`](../../docs/core_catalog/bindings/os.lm2#L14255):**

  ```lm2
  os\time\sdl\DateTimeToTime(input_dt input_ticks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function ignores the day_of_week member of the SDL_DateTime struct, so
  it may remain unset.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_time.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=en#line-164)

  Source: [SDL_time.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-147) · [LMX adapter: os.lm2:14246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14246) · [SDL_time.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-162) · [LMX adapter: os.lm2:14246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14246)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f331d2e63dcccbe8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DateTimeToTime](https://wiki.libsdl.org/SDL3/SDL_DateTimeToTime) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\GetDateTimeLocalePreferences`](../../docs/core_catalog/bindings/os.lm2#L14241)

  Gets the current preferred date and time format for the system locale.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetDateTimeLocalePreferences`](../../docs/core_catalog/bindings/os.lm2#L14241):**

  ```lm2
  os\time\sdl\GetDateTimeLocalePreferences(input_dateFormat input_timeFormat)
  ```

  <a id="worked-capi_babd77ff8381c511"></a>
  **LMX example · `SDL_GetDateTimeLocalePreferences`**

  Record the answer from `GetDateTimeLocalePreferences` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := os\time\sdl\GetDateTimeLocalePreferences(dateFormat timeFormat)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This might be a "slow" call that has to query the operating system. It's
  best to ask for this once and save the results. However, the preferred
  formats can change, usually because the user has changed a system
  preference outside of your program.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_time.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=en#line-59)

  Source: [SDL_time.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-94) · [LMX adapter: os.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14232) · [SDL_time.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-113) · [LMX adapter: os.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14232)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_babd77ff8381c511).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDateTimeLocalePreferences](https://wiki.libsdl.org/SDL3/SDL_GetDateTimeLocalePreferences) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\TimeToDateTime`](../../docs/core_catalog/bindings/os.lm2#L14181)

  Converts an SDL_Time in nanoseconds since the epoch to a calendar time in the SDL_DateTime format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_TimeToDateTime`](../../docs/core_catalog/bindings/os.lm2#L14181):**

  ```lm2
  os\time\sdl\TimeToDateTime(input_ticks input_dt input_localTime)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [n3ds/SDL_systime.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fn3ds%2FSDL_systime.c&lang=en#line-124)
  - [ps2/SDL_systime.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fps2%2FSDL_systime.c&lang=en#line-46)
  - [psp/SDL_systime.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fpsp%2FSDL_systime.c&lang=en#line-96)
  - [unix/SDL_systime.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Funix%2FSDL_systime.c&lang=en#line-154)
  - [vita/SDL_systime.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fvita%2FSDL_systime.c&lang=en#line-101)
  - [windows/SDL_systime.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fwindows%2FSDL_systime.c&lang=en#line-111)

  </details>

  Source: [SDL_time.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-129) · [LMX adapter: os.lm2:14169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14169) · [SDL_time.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-145) · [LMX adapter: os.lm2:14169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14169)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c549fd1ba9cd3131).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_TimeToDateTime](https://wiki.libsdl.org/SDL3/SDL_TimeToDateTime) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\ctime`](../../docs/core_catalog/bindings/os.lm2#L13840)

  apr_ctime formats dates in the ctime() format in an efficient manner. It is a fixed length format and requires APR_CTIME_LEN bytes of storage including the trailing NUL terminator. Unlike ANSI/ISO C ctime(), apr_ctime() does not include a \\n at the end of the string.

  **Call shape [`apr_ctime`](../../docs/core_catalog/bindings/os.lm2#L13840):**

  ```lm2
  os\time\apr\ctime(input_date_str input_t)
  ```

  **C implementation — source variants:** [unix/timestr.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftimestr.c&lang=en#line-90) · [win32/timestr.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftimestr.c&lang=en#line-82)

  Source: [apr_time.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-199) · [LMX adapter: os.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13830) · [apr_time.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-209) · [LMX adapter: os.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13830)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cb65e57320ae16da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\time\date_checkmask`](../../docs/core_catalog/bindings/os.lm2#L13935)

  Compare a string to a mask The mask tests for an exact match for any other character

  **Result:** 1 if the string matches, 0 otherwise

  **Call shape [`apr_date_checkmask`](../../docs/core_catalog/bindings/os.lm2#L13935):**

  ```lm2
  os\time\apr_util\date_checkmask(input_data input_mask)
  ```

  **C implementation:** [apr_date.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=en#line-55)

  Source: [apr_date.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-45) · [LMX adapter: os.lm2:13925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13925) · [apr_date.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-60) · [LMX adapter: os.lm2:13925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13925)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c811f3898dfb9c57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\time\date_parse_http`](../../docs/core_catalog/bindings/os.lm2#L13947)

  Parses an HTTP date in one of three standard forms:

  **Result:** the apr_time_t number of microseconds since 1 Jan 1970 GMT, or
  0 if this would be out of range or if the date is invalid.

  **Call shape [`apr_date_parse_http`](../../docs/core_catalog/bindings/os.lm2#L13947):**

  ```lm2
  os\time\apr_util\date_parse_http(input_date)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sun, 06 Nov 1994 08:49:37 GMT  ; RFC 822, updated by RFC 1123
  Sunday, 06-Nov-94 08:49:37 GMT ; RFC 850, obsoleted by RFC 1036
  Sun Nov  6 08:49:37 1994       ; ANSI C's asctime() format

  </details>

  **C implementation:** [apr_date.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=en#line-145)

  Source: [apr_date.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-62) · [LMX adapter: os.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13939) · [apr_date.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-73) · [LMX adapter: os.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13939)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6b368021b454eb48).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\time\date_parse_rfc`](../../docs/core_catalog/bindings/os.lm2#L13956)

  Parses a string resembling an RFC 822 date. This is meant to be leinent in its parsing of dates. Hence, this will parse a wider range of dates than apr_date_parse_http.

  **Result:** the apr_time_t number of microseconds since 1 Jan 1970 GMT, or
  0 if this would be out of range or if the date is invalid.

  **Call shape [`apr_date_parse_rfc`](../../docs/core_catalog/bindings/os.lm2#L13956):**

  ```lm2
  os\time\apr_util\date_parse_rfc(input_date)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The prominent mailer (or poster, if mailer is unknown) that has
  been seen in the wild is included for the unknown formats.

  Sun, 06 Nov 1994 08:49:37 GMT  ; RFC 822, updated by RFC 1123
  Sunday, 06-Nov-94 08:49:37 GMT ; RFC 850, obsoleted by RFC 1036
  Sun Nov  6 08:49:37 1994       ; ANSI C's asctime() format
  Sun, 6 Nov 1994 08:49:37 GMT   ; RFC 822, updated by RFC 1123
  Sun, 06 Nov 94 08:49:37 GMT    ; RFC 822
  Sun, 6 Nov 94 08:49:37 GMT     ; RFC 822
  Sun, 06 Nov 94 08:49 GMT       ; Unknown [drtr\@ast.cam.ac.uk]
  Sun, 6 Nov 94 08:49 GMT        ; Unknown [drtr\@ast.cam.ac.uk]
  Sun, 06 Nov 94 8:49:37 GMT     ; Unknown [Elm 70.85]
  Sun, 6 Nov 94 8:49:37 GMT      ; Unknown [Elm 70.85]

  </details>

  **C implementation:** [apr_date.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=en#line-319)

  Source: [apr_date.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-75) · [LMX adapter: os.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13939) · [apr_date.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-99) · [LMX adapter: os.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13939)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6bc8f1e28e0ba5d1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\time\rfc822_date`](../../docs/core_catalog/bindings/os.lm2#L13848)

  apr_rfc822_date formats dates in the RFC822 format in an efficient manner. It is a fixed length format which requires APR_RFC822_DATA_LEN bytes of storage, including the trailing NUL terminator.

  **Call shape [`apr_rfc822_date`](../../docs/core_catalog/bindings/os.lm2#L13848):**

  ```lm2
  os\time\apr\rfc822_date(input_date_str input_t)
  ```

  **C implementation — source variants:** [unix/timestr.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftimestr.c&lang=en#line-42) · [win32/timestr.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftimestr.c&lang=en#line-34)

  Source: [apr_time.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-187) · [LMX adapter: os.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13830) · [apr_time.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-195) · [LMX adapter: os.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13830)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3376efedcb637eec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\time\strftime`](../../docs/core_catalog/bindings/os.lm2#L13867)

  Formats the exploded time according to the format specified

  **Call shape [`apr_strftime`](../../docs/core_catalog/bindings/os.lm2#L13867):**

  ```lm2
  os\time\apr\strftime(input_s input_retsize input_max input_format input_tm)
  ```

  **C implementation — source variants:** [unix/timestr.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftimestr.c&lang=en#line-132) · [win32/timestr.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftimestr.c&lang=en#line-199)

  Source: [apr_time.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-211) · [LMX adapter: os.lm2:13853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13853) · [apr_time.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-219) · [LMX adapter: os.lm2:13853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13853)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6e56d70812d582f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\time\time_exp_gmt`](../../docs/core_catalog/bindings/os.lm2#L13770)

  Convert a time to its human readable components (GMT).

  **Call shape [`apr_time_exp_gmt`](../../docs/core_catalog/bindings/os.lm2#L13770):**

  ```lm2
  os\time\apr\time_exp_gmt(input_result input_input)
  ```

  **C implementation — source variants:** [unix/time.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-120) · [win32/time.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-105)

  Source: [apr_time.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-144) · [LMX adapter: os.lm2:13762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13762) · [apr_time.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-149) · [LMX adapter: os.lm2:13762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13762)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_adc89d8f25415d8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\time\time_exp_gmt_get`](../../docs/core_catalog/bindings/os.lm2#L13812)

  Convert time value from human readable format to a numeric apr_time_t that always represents GMT.

  **Call shape [`apr_time_exp_gmt_get`](../../docs/core_catalog/bindings/os.lm2#L13812):**

  ```lm2
  os\time\apr\time_exp_gmt_get(input_result input_input)
  ```

  **C implementation — source variants:** [unix/time.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-167) · [win32/time.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-257)

  Source: [apr_time.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-169) · [LMX adapter: os.lm2:13797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13797) · [apr_time.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-175) · [LMX adapter: os.lm2:13797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13797)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0f84c73a934ea3e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="purpose-waiting"></a>
## Waiting and intervals

Waiting pauses work for an interval or until a specified condition.

| Arguments | Meaning and use |
| --- | --- |
| `ticks` | An output pointer for the current time in SDL_GetCurrentTime; an input value in SDL_TimeToWindows. SDL_Time stores nanoseconds since the Unix epoch. |
| `year`, `month`, `day` | Calendar date: year, month 1–12 and day of month. SDL_GetDayOfWeek returns 0–6 starting on Sunday; SDL_GetDayOfYear returns 0–365. Invalid dates return -1. SDL_GetDaysInMonth uses only year and month. |
| `dwLowDateTime`, `dwHighDateTime` | The low and high 32-bit words of Windows FILETIME. SDL_TimeFromWindows reads them and returns SDL_Time; SDL_TimeToWindows writes them through the supplied pointers. |
| `t` | The apr_sleep interval in microseconds. This is a delay duration, not an absolute date; the actual delay may be longer. |
| `input`, `result` | apr_time_ansi_put reads time_t and writes APR time. apr_time_exp_get reads calendar fields and writes numeric time; apr_time_exp_lt and apr_time_exp_tz read numeric time and fill calendar fields. result always denotes the output location; numeric APR time uses microseconds since the Unix epoch. |
| `offs` | The offset from GMT in seconds for apr_time_exp_tz; a positive value denotes a timezone east of UTC. apr_time_exp_lt selects the local timezone without this argument. |

- [`os\time\GetCurrentTime`](../../docs/core_catalog/bindings/os.lm2#L14301)

  Gets the current value of the system realtime clock in nanoseconds since Jan 1, 1970 in Universal Coordinated Time (UTC).

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetCurrentTime`](../../docs/core_catalog/bindings/os.lm2#L14301):**

  ```lm2
  os\time\sdl\GetCurrentTime(input_ticks)
  ```

  <a id="worked-capi_58c79cf81c6945f7"></a>
  **LMX example · `SDL_GetCurrentTime`**

  Record the answer from `GetCurrentTime` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := os\time\sdl\GetCurrentTime(ticks)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [n3ds/SDL_systime.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fn3ds%2FSDL_systime.c&lang=en#line-109)
  - [ps2/SDL_systime.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fps2%2FSDL_systime.c&lang=en#line-35)
  - [psp/SDL_systime.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fpsp%2FSDL_systime.c&lang=en#line-68)
  - [unix/SDL_systime.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Funix%2FSDL_systime.c&lang=en#line-102)
  - [vita/SDL_systime.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fvita%2FSDL_systime.c&lang=en#line-74)
  - [windows/SDL_systime.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2Fwindows%2FSDL_systime.c&lang=en#line-78)

  </details>

  Source: [SDL_time.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-115) · [LMX adapter: os.lm2:14293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14293) · [SDL_time.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-127) · [LMX adapter: os.lm2:14293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14293)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58c79cf81c6945f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentTime](https://wiki.libsdl.org/SDL3/SDL_GetCurrentTime) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\GetDayOfWeek`](../../docs/core_catalog/bindings/os.lm2#L14155)

  Get the day of week for a calendar date.

  **Result:** a value between 0 and 6 (0 being Sunday) if the date is valid or
  -1 on failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetDayOfWeek`](../../docs/core_catalog/bindings/os.lm2#L14155):**

  ```lm2
  os\time\sdl\GetDayOfWeek(input_year input_month input_day)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_time.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=en#line-115)

  Source: [SDL_time.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-228) · [LMX adapter: os.lm2:14143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14143) · [SDL_time.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-241) · [LMX adapter: os.lm2:14143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23a8169279f48bde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDayOfWeek](https://wiki.libsdl.org/SDL3/SDL_GetDayOfWeek) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\GetDayOfYear`](../../docs/core_catalog/bindings/os.lm2#L14164)

  Get the day of year for a calendar date.

  **Result:** the day of year [0-365] if the date is valid or -1 on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GetDayOfYear`](../../docs/core_catalog/bindings/os.lm2#L14164):**

  ```lm2
  os\time\sdl\GetDayOfYear(input_year input_month input_day)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_time.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=en#line-98)

  Source: [SDL_time.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-213) · [LMX adapter: os.lm2:14143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14143) · [SDL_time.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-226) · [LMX adapter: os.lm2:14143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12f235b24ecd6e20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDayOfYear](https://wiki.libsdl.org/SDL3/SDL_GetDayOfYear) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\GetDaysInMonth`](../../docs/core_catalog/bindings/os.lm2#L14139)

  Get the number of days in a month for a given year.

  **Result:** the number of days in the requested month or -1 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetDaysInMonth`](../../docs/core_catalog/bindings/os.lm2#L14139):**

  ```lm2
  os\time\sdl\GetDaysInMonth(input_year input_month)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_time.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=en#line-74)

  Source: [SDL_time.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-199) · [LMX adapter: os.lm2:14130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14130) · [SDL_time.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-211) · [LMX adapter: os.lm2:14130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b6b34a096f4c7c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDaysInMonth](https://wiki.libsdl.org/SDL3/SDL_GetDaysInMonth) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\TimeFromWindows`](../../docs/core_catalog/bindings/os.lm2#L14090)

  Converts a Windows FILETIME (100-nanosecond intervals since January 1, 1601) to an SDL time.

  **Result:** the converted SDL time.

  **Call shape [`SDL_TimeFromWindows`](../../docs/core_catalog/bindings/os.lm2#L14090):**

  ```lm2
  os\time\sdl\TimeFromWindows(input_dwLowDateTime input_dwHighDateTime)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function takes the two 32-bit values of the FILETIME structure as
  parameters.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_time.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=en#line-210)

  Source: [SDL_time.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-182) · [LMX adapter: os.lm2:14081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14081) · [SDL_time.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-197) · [LMX adapter: os.lm2:14081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14081)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce8458c3fc93a838).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_TimeFromWindows](https://wiki.libsdl.org/SDL3/SDL_TimeFromWindows) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\TimeToWindows`](../../docs/core_catalog/bindings/os.lm2#L14195)

  Converts an SDL time into a Windows FILETIME (100-nanosecond intervals since January 1, 1601).

  **Call shape [`SDL_TimeToWindows`](../../docs/core_catalog/bindings/os.lm2#L14195):**

  ```lm2
  os\time\sdl\TimeToWindows(input_ticks input_dwLowDateTime input_dwHighDateTime)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function fills in the two 32-bit values of the FILETIME structure.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_time.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftime%2FSDL_time.c&lang=en#line-194)

  Source: [SDL_time.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-164) · [LMX adapter: os.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14186) · [SDL_time.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_time.h&lang=en#line-180) · [LMX adapter: os.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14186)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a60710deae84b656).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_TimeToWindows](https://wiki.libsdl.org/SDL3/SDL_TimeToWindows) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\time\sleep`](../../docs/core_catalog/bindings/os.lm2#L13707)

  Sleep for the specified number of micro-seconds.

  **Call shape [`apr_sleep`](../../docs/core_catalog/bindings/os.lm2#L13707):**

  ```lm2
  os\time\apr\sleep(input_t)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: May sleep for longer than the specified time.

  </details>

  **C implementation — source variants:** [unix/time.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-237) · [win32/time.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-312)

  Source: [apr_time.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-178) · [LMX adapter: os.lm2:13702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13702) · [apr_time.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-183) · [LMX adapter: os.lm2:13702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13702)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_157454e1a40ae3f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\time\time_ansi_put`](../../docs/core_catalog/bindings/os.lm2#L13825)

  Convert an ansi time_t to an apr_time_t

  **Call shape [`apr_time_ansi_put`](../../docs/core_catalog/bindings/os.lm2#L13825):**

  ```lm2
  os\time\apr\time_ansi_put(input_result input_input)
  ```

  **C implementation — source variants:** [unix/time.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-66) · [win32/time.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-82)

  Source: [apr_time.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-125) · [LMX adapter: os.lm2:13817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13817) · [apr_time.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-130) · [LMX adapter: os.lm2:13817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13817)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4e36f93219853dcb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\time\time_exp_get`](../../docs/core_catalog/bindings/os.lm2#L13805)

  Convert time value from human readable format to a numeric apr_time_t (elapsed microseconds since the epoch).

  **Call shape [`apr_time_exp_get`](../../docs/core_catalog/bindings/os.lm2#L13805):**

  ```lm2
  os\time\apr\time_exp_get(input_result input_input)
  ```

  **C implementation — source variants:** [unix/time.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-138) · [win32/time.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-226)

  Source: [apr_time.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-160) · [LMX adapter: os.lm2:13797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13797) · [apr_time.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-166) · [LMX adapter: os.lm2:13797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13797)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fc31fd26b23c19cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\time\time_exp_lt`](../../docs/core_catalog/bindings/os.lm2#L13777)

  Convert a time to its human readable components in the local timezone.

  **Call shape [`apr_time_exp_lt`](../../docs/core_catalog/bindings/os.lm2#L13777):**

  ```lm2
  os\time\apr\time_exp_lt(input_result input_input)
  ```

  **C implementation — source variants:** [unix/time.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-126) · [win32/time.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-139)

  Source: [apr_time.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-152) · [LMX adapter: os.lm2:13762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13762) · [apr_time.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-157) · [LMX adapter: os.lm2:13762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13762)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f0d846bd4809ec2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\time\time_exp_tz`](../../docs/core_catalog/bindings/os.lm2#L13792)

  Convert a time to its human readable components using an offset from GMT.

  **Call shape [`apr_time_exp_tz`](../../docs/core_catalog/bindings/os.lm2#L13792):**

  ```lm2
  os\time\apr\time_exp_tz(input_result input_input input_offs)
  ```

  **C implementation — source variants:** [unix/time.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Funix%2Ftime.c&lang=en#line-112) · [win32/time.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ftime%2Fwin32%2Ftime.c&lang=en#line-121)

  Source: [apr_time.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-133) · [LMX adapter: os.lm2:13782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13782) · [apr_time.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_time.h&lang=en#line-140) · [LMX adapter: os.lm2:13782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13782)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_84a38d165422abb1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

[All operator groups](../operators.en.md)
