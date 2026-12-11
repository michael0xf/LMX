# User interfaces

User interfaces — the microui, Nuklear, SDL 3 and tinyfiledialogs libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

An interface combines windows, layout and widgets. Each frame receives input, builds the needed widgets and produces drawing commands; dialogs and clipboard operations connect it to the user’s environment.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| tinyfiledialogs | [Help](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L13841) | System dialogs for messages and file, folder and color selection. |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_microui.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nuklear.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L916) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L10453) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Related groups

- [Terminal](ui-terminal.en.md) — `ui\terminal`.
- [Windows](ui-window.en.md) — `ui\window`.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Layout and sizing](ui--layout.en.md) | 57 |
| [Styles and colors](ui--styles.en.md) | 68 |
| [Text, fonts and editing](ui--text.en.md) | 162 |
| [Controls and widgets](ui--widgets.en.md) | 84 |
| [Drawing and draw lists](ui--drawing.en.md) | 154 |

## Contents

- [Contexts, buffers and diagnostics](#purpose-resources)
- [Windows, popups and focus](#purpose-windows)
- [Mouse, keyboard and input](#purpose-input)
- [Dialogs](#purpose-dialogs)
- [Clipboard](#purpose-clipboard)
- [Notification area](#purpose-tray)

<a id="purpose-resources"></a>
## Contexts, buffers and diagnostics

A context retains interface-frame state and working buffers.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `puserdata` | GetAssertionHandler writes the installed assertion handler’s data through this output pointer. |
| `ctx`, `data`, `size` | Mu_get_id reads size bytes from data and computes an ID using the current ID stack in ctx. |
| `items`, `len`, `id` | Mu_pool_get finds id in the len-element items array and returns its index or -1. |

Assertion-report, default-handler and platform-name queries take no arguments.

- [`ui\GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11231)

  Get the current assertion handler.

  **Result:** the SDL_AssertionHandler that is called when an assert triggers.

  **Call shape [`SDL_GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11231):**

  ```lm2
  ui\sdl\GetAssertionHandler(input_puserdata)
  ```

  <a id="worked-capi_73664eb88905c6fc"></a>
  **LMX example · `SDL_GetAssertionHandler`**

  Collect the inputs of `GetAssertionHandler` in one method description.

  ```lm2
  ReadGetAssertionHandler:
      @@: puserdata
      return: ui\sdl\SDL_AssertionHandler
      run:
          return: ui\sdl\GetAssertionHandler(puserdata)
  ```

  Calling `run` yields a `SDL_AssertionHandler` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  This returns the function pointer that is called when an assertion is
  triggered. This is either the value last passed to
  SDL_SetAssertionHandler(), or if no application-specified function is set,
  is equivalent to calling SDL_GetDefaultAssertionHandler().

  The parameter `puserdata` is a pointer to a void*, which will store the
  "userdata" pointer that was passed to SDL_SetAssertionHandler(). This value
  will always be NULL for the default handler. If you don't care about this
  data, it is safe to pass a NULL pointer to this function to ignore it.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAssertionHandler

  </details>

  **C implementation:** [SDL_assert.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=en#line-435)

  Source: [SDL_assert.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L627) · [SDL_assert.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L650)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73664eb88905c6fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_GetAssertionHandler) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L11083)

  Get a list of all assertion failures.

  **Result:** a list of all failed assertions or NULL if the list is empty. This
  memory should not be modified or freed by the application. This
  pointer remains valid until the next call to SDL_Quit() or
  SDL_ResetAssertionReport().

  **Call shape [`SDL_GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L11083):**

  ```lm2
  ui\sdl\GetAssertionReport()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function gets all assertions triggered since the last call to
  SDL_ResetAssertionReport(), or the start of the program.

  The proper way to examine this data looks something like this:

  ```c
  const SDL_AssertData *item = SDL_GetAssertionReport();
  while (item) {
  printf("'%s', %s (%s:%d), triggered %u times, always ignore: %s.\\n",
  item->condition, item->function, item->filename,
  item->linenum, item->trigger_count,
  item->always_ignore ? "yes" : "no");
  item = item->next;
  }
  ```

  threadsafety: This function is not thread safe. Other threads calling
  SDL_ResetAssertionReport() simultaneously, may render the
  returned pointer invalid.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ResetAssertionReport

  </details>

  **C implementation:** [SDL_assert.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=en#line-411)

  Source: [SDL_assert.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L652) · [SDL_assert.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L684)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_544d63b3f2934987).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAssertionReport](https://wiki.libsdl.org/SDL3/SDL_GetAssertionReport) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11017)

  Get the default assertion handler.

  **Result:** the default SDL_AssertionHandler that is called when an assert
  triggers.

  **Call shape [`SDL_GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11017):**

  ```lm2
  ui\sdl\GetDefaultAssertionHandler()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This returns the function pointer that is called by default when an
  assertion is triggered. This is an internal function provided by SDL, that
  is used for assertions when SDL_SetAssertionHandler() hasn't been used to
  provide a different function.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAssertionHandler

  </details>

  **C implementation:** [SDL_assert.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=en#line-430)

  Source: [SDL_assert.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L608) · [SDL_assert.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L625)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ccf9af9e3080c93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDefaultAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_GetDefaultAssertionHandler) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L11028)

  Get the name of the platform.

  **Result:** the name of the platform. If the correct platform name is not
  available, returns a string beginning with the text "Unknown".

  **Call shape [`SDL_GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L11028):**

  ```lm2
  ui\sdl\GetPlatform()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Here are the names returned for some (but not all) supported platforms:

  - "Windows"
  - "macOS"
  - "Linux"
  - "iOS"
  - "Android"

  Get the name of the platform

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-761)

  Source: [SDL.c:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL.c#L760) · [SDL_platform.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_platform.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3160bae6e7be0a26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPlatform](https://wiki.libsdl.org/SDL3/SDL_GetPlatform) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L214)

  **Call shape [`mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L214):**

  ```lm2
  ui\microui\mu_get_id(input_ctx input_data input_size)
  ```

  **C implementation:** [microui.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-230)

  Source: [microui.h:224](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L224) · [microui.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_e77b5d299ed23b20).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_get_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L224)

- [`ui\mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L563)

  **Call shape [`mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L563):**

  ```lm2
  ui\microui\mu_pool_get(input_ctx input_items input_len input_id)
  ```

  **C implementation:** [microui.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-361)

  Source: [microui.h:236](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L236) · [microui.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_8ba51ec2cbb04ab7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_pool_get](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L236)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `url` | The address SDL_OpenURL passes to the system URL handler. |
| `data`, `func`, `file`, `line` | ReportAssertion takes the assertion record and its location: function, file and line number. |
| `ctx`, `arg1` (`ctx`) | The UI context for commands, the ID stack and frame completion. |
| `cmd`, `type`, `size`, `arg2` (`cmd`) | Mu_next_command updates cmd to the next command; mu_push_command reserves a command of the given type and byte size. Nk__next reads the current cmd and returns the next one. |
| `items`, `idx` | Mu_pool_update marks items[idx] as used in the current frame. |
| `data`, `size` | Mu_push_id reads size data bytes and pushes the computed ID onto the stack. |
| `arg1` (`b`), `arg2` (`b`), `arg1` (`buffer`) | The Nuklear buffer to clear, mark, append to, or query for memory and size. |
| `arg1` (`s`) | The output memory-status record filled by nk_buffer_info. |
| `type`, `memory`, `size`, `align` | Nk_buffer_push copies size input bytes from memory to the buffer side selected by type, using alignment align. Nk_buffer_mark records that side’s position. |
| `cmds`, `vertices`, `elements`, `arg5` (`config`) | Nk_convert fills initialized command, vertex and index buffers; config sets the vertex format and conversion parameters. |
| `arg1` (`id`), `arg1` (`ptr`) | Nk_handle_id/ptr constructs a handle from an input integer ID or pointer. |
| `key`, `len`, `seed` | Murmur hash reads len key bytes; seed is the initial hash value. |
| `x`, `y`, `xy` | Vec2 constructors take two coordinates or read them from a two-element xy array. |

- [`ui\OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L10692)

  Open a URL/URI in the browser or other appropriate external application.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L10692):**

  ```lm2
  ui\sdl\OpenURL(input_url)
  ```

  <a id="worked-capi_b3a20e04451eefcd"></a>
  **LMX example · `SDL_OpenURL`**

  Record the answer from `OpenURL` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag ui\sdl\OpenURL(url)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  Open a URL in a separate, system-provided application. How this works will
  vary wildly depending on the platform. This will likely launch what makes
  sense to handle a specific URL's protocol (a web browser for `http://`,
  etc), but it might also be able to launch file managers for directories and
  other things.

  What happens when you open a URL varies wildly as well: your game window
  may lose focus (and may or may not lose focus if your game was fullscreen
  or grabbing input at the time). On mobile devices, your app will likely
  move to the background or your process might be paused. Any given platform
  may or may not handle a given URL.

  If this is unimplemented (or simply unavailable) for a platform, this will
  fail with an error. A successful result does not mean the URL loaded, just
  that we launched _something_ to handle it (or at least believe we did).

  All this to say: this function can be useful, but you should definitely
  test it on every platform you target.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_url.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmisc%2FSDL_url.c&lang=en#line-25)

  Source: [SDL_misc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_misc.h#L41) · [SDL_misc.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_misc.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3a20e04451eefcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenURL](https://wiki.libsdl.org/SDL3/SDL_OpenURL) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L10869)

  Never call this directly.

  **Result:** assert state.

  **Call shape [`SDL_ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L10869):**

  ```lm2
  ui\sdl\ReportAssertion(input_data input_func input_file input_line)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use the SDL_assert macros instead.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_assert.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=en#line-317)

  Source: [SDL_assert.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L348) · [SDL_assert.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c59cc7769ad5c05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReportAssertion](https://wiki.libsdl.org/SDL3/SDL_ReportAssertion) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L625)

  **Call shape [`mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L625):**

  ```lm2
  ui\microui\mu_next_command(input_ctx input_cmd)
  ```

  **C implementation:** [microui.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-437)

  Source: [microui.h:248](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L248) · [microui.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_9f68b93aeeb0db4e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_next_command](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L248)

- [`ui\mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L547)

  **Call shape [`mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L547):**

  ```lm2
  ui\microui\mu_pool_update(input_ctx input_items input_idx)
  ```

  **C implementation:** [microui.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-371)

  Source: [microui.h:237](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L237) · [microui.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_0345c61b95e44f04).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_pool_update](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L237)

- [`ui\mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L807)

  **Call shape [`mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L807):**

  ```lm2
  ui\microui\mu_pop_id(input_ctx)
  ```

  **C implementation:** [microui.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-244)

  Source: [microui.h:226](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_2b3284adfe27f1ea).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_pop_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L226)

- [`ui\mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L294)

  ============================================================================ * commandlist *============================================================================

  **Call shape [`mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L294):**

  ```lm2
  ui\microui\mu_push_command(input_ctx input_type input_size)
  ```

  **C implementation:** [microui.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-427)

  Source: [microui.c:423](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L423) · [microui.h:247](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_07cc2a8d0a5d8757).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_push_command](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L247)

- [`ui\mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L226)

  **Call shape [`mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L226):**

  ```lm2
  ui\microui\mu_push_id(input_ctx input_data input_size)
  ```

  **C implementation:** [microui.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-239)

  Source: [microui.h:225](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L225) · [microui.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_7665d6b05cc96eb8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_push_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L225)

- [`ui\mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L34)

  **Call shape [`mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L34):**

  ```lm2
  ui\microui\mu_vec2(input_x input_y)
  ```

  **C implementation:** [microui.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-76)

  Source: [microui.h:216](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L216) · [microui.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_1b7eb576f0330764).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_vec2](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L216)

- [`ui\nk__next`](../../docs/core_catalog/bindings/ui.lm2#L6341)

  Returns draw command pointer pointing to the next command inside the draw command list

  **Result:** draw command pointer pointing to the next command inside the draw command list

  **Call shape [`nk__next`](../../docs/core_catalog/bindings/ui.lm2#L6341):**

  ```lm2
  ui\nuklear\nk__next(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  const struct nk_command* nk__next(struct nk_context*, const struct nk_command*);
  ```

  </details>

  **Implementation in header:** [nuklear.h:19924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19924)

  Source: [nuklear.h:1241](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1241) · [nuklear.h:1254](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1254)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e1d2945d4acfb543).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk__next](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1254)

- [`ui\nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L8709)

  **Call shape [`nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L8709):**

  ```lm2
  ui\nuklear\nk_buffer_clear(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8792)

  Source: [nuklear.h:4466](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4466) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e76474596bd4cfc3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_clear](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4466)

- [`ui\nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L7748)

  **Call shape [`nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L7748):**

  ```lm2
  ui\nuklear\nk_buffer_info(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8812)

  Source: [nuklear.h:4462](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4462) · [nuklear.h:4462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4462)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_99edc7a4026c9623).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_info](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4462)

- [`ui\nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2956)

  **Call shape [`nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2956):**

  ```lm2
  ui\nuklear\nk_buffer_mark(input_arg1 input_type)
  ```

  **Implementation in header:** [nuklear.h:8761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8761)

  Source: [nuklear.h:4464](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4464) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_89300d788921dd2e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_mark](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4464)

- [`ui\nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L8700)

  **Call shape [`nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L8700):**

  ```lm2
  ui\nuklear\nk_buffer_memory(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8824)

  Source: [nuklear.h:4468](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4468) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_13e4844b579162fe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_memory](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4468)

- [`ui\nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L8402)

  **Call shape [`nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L8402):**

  ```lm2
  ui\nuklear\nk_buffer_memory_const(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8831)

  Source: [nuklear.h:4469](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4469) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_64ee602cbaa3f5d6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_memory_const](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4469)

- [`ui\nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2981)

  **Call shape [`nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2981):**

  ```lm2
  ui\nuklear\nk_buffer_push(input_arg1 input_type input_memory input_size input_align)
  ```

  **Implementation in header:** [nuklear.h:8753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8753)

  Source: [nuklear.h:4463](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4463) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fea6a344238ea4a7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_push](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4463)

- [`ui\nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L8412)

  **Call shape [`nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L8412):**

  ```lm2
  ui\nuklear\nk_buffer_total(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8838)

  Source: [nuklear.h:4470](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4470) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e0d237b60e208c44).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_total](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4470)

- [`ui\nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L8795)

  Resets the context state at the end of the frame.

  **Call shape [`nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L8795):**

  ```lm2
  ui\nuklear\nk_clear(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This includes mostly garbage collector tasks like removing windows or table
  not called and therefore used anymore.

  ```c
  void nk_clear(struct nk_context *ctx);
  ```

  </details>

  **Implementation in header:** [nuklear.h:19702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19702)

  Source: [nuklear.h:667](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L667) · [nuklear.h:680](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_51d1989995c3a660).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_clear](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L680)

- [`ui\nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L6700)

  Converts all internal draw commands into vertex draw commands and fills three buffers with vertices, vertex draw commands and vertex indices.

  **Result:** one of enum nk_convert_result error codes

  Parameter                       | Description
  --------------------------------|-----------------------------------------------------------
  NK_CONVERT_SUCCESS              | Signals a successful draw command to vertex buffer conversion
  NK_CONVERT_INVALID_PARAM        | An invalid argument was passed in the function call
  NK_CONVERT_COMMAND_BUFFER_FULL  | The provided buffer for storing draw commands is full or failed to allocate more memory
  NK_CONVERT_VERTEX_BUFFER_FULL   | The provided buffer for storing vertices is full or failed to allocate more memory
  NK_CONVERT_ELEMENT_BUFFER_FULL  | The provided buffer for storing indices is full or failed to allocate more memory

  **Call shape [`nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L6700):**

  ```lm2
  ui\nuklear\nk_convert(input_arg1 input_cmds input_vertices input_elements input_arg5)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The vertex format as well as some other configuration values have to be
  configured by filling out a `nk_convert_config` struct.

  ```c
  nk_flags nk_convert(struct nk_context *ctx, struct nk_buffer *cmds,
  struct nk_buffer *vertices, struct nk_buffer *elements, const struct nk_convert_config*);
  ```

  </details>

  **Implementation in header:** [nuklear.h:11031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-11031)

  Source: [nuklear.h:1270](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1270) · [nuklear.h:1299](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1299)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1b1696673d6f64fd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_convert](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1299)

- [`ui\nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1676)

  **Call shape [`nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1676):**

  ```lm2
  ui\nuklear\nk_handle_id(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:24625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24625)

  Source: [nuklear.h:4022](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4022) · [nuklear.h:4022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4022)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ac516eef22e79533).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_handle_id](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4022)

- [`ui\nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8345)

  **Call shape [`nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8345):**

  ```lm2
  ui\nuklear\nk_handle_ptr(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:24618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24618)

  Source: [nuklear.h:4021](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4021) · [nuklear.h:4021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4021)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e63e7ddb46512735).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_handle_ptr](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4021)

- [`ui\nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L1903)

  **Call shape [`nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L1903):**

  ```lm2
  ui\nuklear\nk_murmur_hash(input_key input_len input_seed)
  ```

  **Implementation in header:** [nuklear.h:7788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7788)

  Source: [nuklear.h:4047](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4047) · [nuklear.h:4047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4047)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ab616455116cd9c1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_murmur_hash](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4047)

- [`ui\nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1651)

  **Upstream usage excerpt:**

  ```c
  canvas->panel_padding = ctx->style.window.padding;
  canvas->item_spacing = ctx->style.window.spacing;
  canvas->window_background = ctx->style.window.fixed_background;

  /* use the complete window space and set background */
  ctx->style.window.spacing = nk_vec2(0,0);
  ctx->style.window.padding = nk_vec2(0,0);
  ctx->style.window.fixed_background = nk_style_item_color(background_color);

  /* create/update window and set position + size */
  if (!nk_begin(ctx, "Canvas", nk_rect(x, y, width, height), NK_WINDOW_NO_SCROLLBAR|flags))
      return nk_false;

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1651):**

  ```lm2
  ui\nuklear\nk_vec2(input_x input_y)
  ```

  **Implementation in header:** [nuklear.h:6792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6792)

  Source: [nuklear.h:4050](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4050) · [canvas.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b428487a7d4e1d0f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_vec2](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4050)

- [`ui\nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L1752)

  **Call shape [`nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L1752):**

  ```lm2
  ui\nuklear\nk_vec2i(input_x input_y)
  ```

  **Implementation in header:** [nuklear.h:6799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6799)

  Source: [nuklear.h:4051](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4051) · [nuklear.h:4051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4051)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_26d1a063be19cc6d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_vec2i](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4051)

- [`ui\nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L1090)

  **Call shape [`nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L1090):**

  ```lm2
  ui\nuklear\nk_vec2iv(input_xy)
  ```

  **Implementation in header:** [nuklear.h:6812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6812)

  Source: [nuklear.h:4053](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4053) · [nuklear.h:4053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4053)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fa456cd26b908126).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_vec2iv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4053)

- [`ui\nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L1035)

  **Call shape [`nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L1035):**

  ```lm2
  ui\nuklear\nk_vec2v(input_xy)
  ```

  **Implementation in header:** [nuklear.h:6807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6807)

  Source: [nuklear.h:4052](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4052) · [nuklear.h:4052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4052)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_90960ed95cbdea23).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_vec2v](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4052)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Storage for the UI context prepared by init. |
| `items`, `len`, `id` | Mu_pool_init selects an entry in the len-element items pool and assigns id to it. |
| `arg1` (`b`), `arg1` (`buffer`), `type` | The Nuklear buffer to initialize or reset; reset’s type selects the buffer side restored to its saved mark. |
| `arg2` (`a`), `size` (`initial_size`), `arg2` (`alloc`) | The allocator and initial buffer capacity in bytes; init_default uses the default allocator. |
| `memory` (`m`), `size`, `memory` | Fixed forms use the supplied size-byte memory; it must remain available while the buffer/context is used. |
| `arg3` (`font`), `arg4` (`font`), `arg2` (`font`) | The font description used to measure and display UI text. |
| `cmds`, `pool` | Init_custom takes existing command and UI-element storage buffers. |

ResetAssertionReport takes no arguments and clears the accumulated assertion report.

- [`ui\ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L11091)

  Clear the list of all assertion failures.

  **Call shape [`SDL_ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L11091):**

  ```lm2
  ui\sdl\ResetAssertionReport()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will clear the list of all assertions triggered up to that
  point. Immediately following this call, SDL_GetAssertionReport will return
  no items. In addition, any previously-triggered assertions will be reset to
  a trigger_count of zero, and their always_ignore state will be false.

  threadsafety: This function is not thread safe. Other threads triggering an
  assertion, or simultaneously calling this function may cause
  memory leaks or crashes.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAssertionReport

  </details>

  **C implementation:** [SDL_assert.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=en#line-416)

  Source: [SDL_assert.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L686) · [SDL_assert.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86308883e385fc95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ResetAssertionReport](https://wiki.libsdl.org/SDL3/SDL_ResetAssertionReport) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_init`](../../docs/core_catalog/bindings/ui.lm2#L787)

  **Call shape [`mu_init`](../../docs/core_catalog/bindings/ui.lm2#L787):**

  ```lm2
  ui\microui\mu_init(input_ctx)
  ```

  **C implementation:** [microui.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-130)

  Source: [microui.h:220](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_1369b8d08ade99f6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_init](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L220)

  <a id="scenario-more_systems_microui_input"></a>
  **Collect text and key state for an interface**

  Feed MicroUI two text chunks and presses of Shift and Ctrl. Text input and held keys are stored separately.

  ```lm3
  include: "../bindings/ui.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_microui.lm2"

  MoreSystemsMicrouiInput:
      return: int
      run:
          ui\microui\mu_Context: context
          ui\microui\mu_init(@context)
          ui\microui\mu_input_text(@context "hel")
          ui\microui\mu_input_text(@context "lo")
          ui\microui\mu_input_keydown(@context MicrouiNative\MU_KEY_SHIFT())
          ui\microui\mu_input_keydown(@context MicrouiNative\MU_KEY_CTRL())
          ui\microui\mu_input_keyup(@context MicrouiNative\MU_KEY_SHIFT())
          Standard\assert(Standard\strcmp(context\input_text "hello") = 0)
          Standard\assert(context\key_down = MicrouiNative\MU_KEY_CTRL())
          Standard\assert(context\key_pressed = (MicrouiNative\MU_KEY_SHIFT() | MicrouiNative\MU_KEY_CTRL()))
          Standard\puts("MicroUI: hello; Ctrl held; Shift released")
          return: 0
  ```

  The text becomes “hello”. Releasing Shift leaves Ctrl held, while the pressed-key mask retains both press events.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_microui_input.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_microui_input.lm3&lang=en&ref=main#line-1)

- [`ui\mu_pool_init`](../../docs/core_catalog/bindings/ui.lm2#L573)

  ============================================================================ * pool *============================================================================

  **Call shape [`mu_pool_init`](../../docs/core_catalog/bindings/ui.lm2#L573):**

  ```lm2
  ui\microui\mu_pool_init(input_ctx input_items input_len input_id)
  ```

  **C implementation:** [microui.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-346)

  Source: [microui.c:342](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L342) · [microui.h:235](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_6e65f834d74a240c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_pool_init](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L235)

- [`ui\nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L3010)

  **Call shape [`nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L3010):**

  ```lm2
  ui\nuklear\nk_buffer_init(input_arg1 input_arg2 input_size)
  ```

  **Implementation in header:** [nuklear.h:8602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8602)

  Source: [nuklear.h:4460](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4460) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_02a7b11c0ca4fdf3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_init](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4460)

- [`ui\nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8721)

  **Call shape [`nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8721):**

  ```lm2
  ui\nuklear\nk_buffer_init_default(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8591)

  Source: [nuklear.h:4458](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4458) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5896db6b37bc2a1c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_init_default](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4458)

- [`ui\nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L2995)

  **Call shape [`nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L2995):**

  ```lm2
  ui\nuklear\nk_buffer_init_fixed(input_arg1 input_memory input_size)
  ```

  **Implementation in header:** [nuklear.h:8619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8619)

  Source: [nuklear.h:4461](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4461) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_46ccd7f699686cfc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_init_fixed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4461)

- [`ui\nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2963)

  **Call shape [`nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2963):**

  ```lm2
  ui\nuklear\nk_buffer_reset(input_arg1 input_type)
  ```

  **Implementation in header:** [nuklear.h:8771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8771)

  Source: [nuklear.h:4465](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4465) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_73b1e58aecc9daae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_reset](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4465)

- [`ui\nk_init`](../../docs/core_catalog/bindings/ui.lm2#L6312)

  # nk_init Initializes a `nk_context` struct with memory allocation callbacks for nuklear to allocate memory from. Used internally for `nk_init_default` and provides a kitchen sink allocation interface to nuklear. Can be useful for cases like monitoring memory consumption.

  **Result:** either `false(0)` on failure or `true(1)` on success.

  **Call shape [`nk_init`](../../docs/core_catalog/bindings/ui.lm2#L6312):**

  ```lm2
  ui\nuklear\nk_init(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  nk_bool nk_init(struct nk_context *ctx, const struct nk_allocator *alloc, const struct nk_user_font *font);
  ```

  Parameter   | Description
  ------------|---------------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:19658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19658)

  Source: [nuklear.h:627](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L627) · [nuklear.h:645](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L645)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_49f6b38ad3558d85).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_init](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L645)

- [`ui\nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6668)

  Initializes a `nk_context` struct from two different either fixed or growing buffers.

  **Result:** either `false(0)` on failure or `true(1)` on success.

  **Call shape [`nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6668):**

  ```lm2
  ui\nuklear\nk_init_custom(input_arg1 input_cmds input_pool input_arg4)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The first buffer is for allocating draw commands while the second buffer is
  used for allocating windows, panels and state tables.

  ```c
  nk_bool nk_init_custom(struct nk_context *ctx, struct nk_buffer *cmds, struct nk_buffer *pool, const struct nk_user_font *font);
  ```

  </details>

  **Implementation in header:** [nuklear.h:19637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19637)

  Source: [nuklear.h:647](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L647) · [nuklear.h:665](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L665)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0d577a8be5aa08e0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_init_custom](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L665)

- [`ui\nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6557)

  # nk_init_default Initializes a `nk_context` struct with a default standard library allocator. Should be used if you don't want to be bothered with memory management in nuklear.

  **Result:** either `false(0)` on failure or `true(1)` on success.

  **Call shape [`nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6557):**

  ```lm2
  ui\nuklear\nk_init_default(input_arg1 input_arg2)
  ```

  <a id="worked-capi_24bfb7f80e50d418"></a>
  **LMX example · `nk_init_default`**

  Record the answer from `nk_init_default` and count true results.

  ```lm2
  int: matches 0
  ui\nuklear\nk_bool: flag ui\nuklear\nk_init_default(inputStructNkContext1 inputStructNkUserFont2)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  nk_bool nk_init_default(struct nk_context *ctx, const struct nk_user_font *font);
  ```

  Parameter   | Description
  ------------|---------------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:19616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19616)

  Source: [nuklear.h:584](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L584) · [nuklear.h:600](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_24bfb7f80e50d418).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_init_default](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L600)

- [`ui\nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L6293)

  # nk_init_fixed Initializes a `nk_context` struct from single fixed size memory block Should be used if you want complete control over nuklear's memory management. Especially recommended for system with little memory or systems with virtual memory. For the later case you can just allocate for example 16MB of virtual memory and only the required amount of memory will actually be committed.

  **Result:** either `false(0)` on failure or `true(1)` on success.

  **Call shape [`nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L6293):**

  ```lm2
  ui\nuklear\nk_init_fixed(input_arg1 input_memory input_size input_arg4)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  nk_bool nk_init_fixed(struct nk_context *ctx, void *memory, nk_size size, const struct nk_user_font *font);
  ```

  warning: Make sure the passed memory block is aligned correctly for `nk_draw_commands`.

  Parameter   | Description
  ------------|--------------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:19626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19626)

  Source: [nuklear.h:602](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L602) · [nuklear.h:625](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L625)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_08f70698b1f2d195).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_init_fixed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L625)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `handler`, `userdata` | SDL takes a new assertion handler and data to pass to it. |
| `arg1` (`ctx`), `handle` | Nk_set_user_data stores handle in the Nuklear context for subsequent drawing commands. |

- [`ui\SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10705)

  Set an application-defined assertion handler.

  **Call shape [`SDL_SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10705):**

  ```lm2
  ui\sdl\SetAssertionHandler(input_handler input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function allows an application to show its own assertion UI and/or
  force the response to an assertion failure. If the application doesn't
  provide this, SDL will try to do the right thing, popping up a
  system-specific GUI dialog, and probably minimizing any fullscreen windows.

  This callback may fire from any thread, but it runs wrapped in a mutex, so
  it will only fire from one thread at a time.

  This callback is NOT reset to SDL's internal handler upon SDL_Quit()!

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAssertionHandler

  </details>

  **C implementation:** [SDL_assert.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=en#line-400)

  Source: [SDL_assert.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L581) · [SDL_assert.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea4710800147be40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_SetAssertionHandler) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L6192)

  Sets the currently passed userdata passed down into each draw command.

  **Call shape [`nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L6192):**

  ```lm2
  ui\nuklear\nk_set_user_data(input_arg1 input_handle)
  ```

  <a id="worked-capi_a6ec798f94be84f4"></a>
  **LMX example · `nk_set_user_data`**

  Call `nk_set_user_data` only after a settings change.

  ```lm2
  if: settingsChanged
      ui\nuklear\nk_set_user_data(inputStructNkContext1 handle)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_set_user_data(struct nk_context *ctx, nk_handle data);
  ```

  </details>

  **Implementation in header:** [nuklear.h:19671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19671)

  Source: [nuklear.h:695](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L695) · [nuklear.h:706](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a6ec798f94be84f4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_set_user_data](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L706)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Arg1 is buffer b for nk_buffer_free or context ctx for nk_free. The corresponding function releases memory owned by that object.

- [`ui\nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L8715)

  **Call shape [`nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L8715):**

  ```lm2
  ui\nuklear\nk_buffer_free(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8802)

  Source: [nuklear.h:4467](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4467) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_62b3da4a532fcdc9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_buffer_free](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4467)

- [`ui\nk_free`](../../docs/core_catalog/bindings/ui.lm2#L8831)

  Frees all memory allocated by nuklear; Not needed if context was initialized with `nk_init_fixed`.

  **Call shape [`nk_free`](../../docs/core_catalog/bindings/ui.lm2#L8831):**

  ```lm2
  ui\nuklear\nk_free(input_arg1)
  ```

  <a id="worked-capi_8d121012a0f9d66e"></a>
  **LMX example · `nk_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      ui\nuklear\nk_free(inputStructNkContext1)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `nk_free`.

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_free(struct nk_context *ctx);
  ```

  </details>

  **Implementation in header:** [nuklear.h:19680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19680)

  Source: [nuklear.h:682](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L682) · [nuklear.h:692](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L692)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8d121012a0f9d66e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_free](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L692)

<a id="purpose-windows"></a>
## Windows, popups and focus

A window or popup creates an interface region; focus selects the input recipient.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context in which a frame, window, group or popup is begun/ended. |
| `name`, `title`, `name` (`id`), `id` (`title`), `arg3` (`title`) | Name/id identifies a window or group; title supplies the displayed heading. In list_view_begin, adapter field id holds the list title. |
| `rect`, `opt`, `bounds`, `flags`, `arg3` (`flags`), `arg4` (`flags`), `arg2` (`type`), `bounds` (`rect`) | The rectangle supplies position and size; flags/opt select window/group properties. Popup_begin’s type selects the popup kind. |
| `cnt` | Mu_bring_to_front takes the container to raise above others. |
| `out` (`view`), `row_height`, `row_count`, `arg1` (`view`) | List_view_begin fills the visible-list description: row_height is row height and row_count the total number of rows. List_view_end finishes that view. |
| `state`, `cond` | State selects collapsed/expanded or shown/hidden. The *_if form applies it when cond is nonzero. |

- [`ui\mu_begin`](../../docs/core_catalog/bindings/ui.lm2#L757)

  **Call shape [`mu_begin`](../../docs/core_catalog/bindings/ui.lm2#L757):**

  ```lm2
  ui\microui\mu_begin(input_ctx)
  ```

  **C implementation:** [microui.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-138)

  Source: [microui.h:221](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_cd5612ad9db98577).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_begin](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L221)

- [`ui\mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L61)

  **Call shape [`mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L61):**

  ```lm2
  ui\microui\mu_begin_popup(input_ctx input_name)
  ```

  **C implementation:** [microui.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1179)

  Source: [microui.h:291](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L291) · [microui.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_7f2c7a678beb9097).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_begin_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L291)

- [`ui\mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L169)

  **Call shape [`mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L169):**

  ```lm2
  ui\microui\mu_begin_window_ex(input_ctx input_title input_rect input_opt)
  ```

  **C implementation:** [microui.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1083)

  Source: [microui.h:288](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L288) · [microui.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_b96ef646545a947b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_begin_window_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L288)

- [`ui\mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L534)

  **Call shape [`mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L534):**

  ```lm2
  ui\microui\mu_bring_to_front(input_ctx input_cnt)
  ```

  **C implementation:** [microui.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-337)

  Source: [microui.h:233](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L233) · [microui.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_b37e0f4a1dcce090).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_bring_to_front](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L233)

- [`ui\mu_end`](../../docs/core_catalog/bindings/ui.lm2#L762)

  **Call shape [`mu_end`](../../docs/core_catalog/bindings/ui.lm2#L762):**

  ```lm2
  ui\microui\mu_end(input_ctx)
  ```

  **C implementation:** [microui.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-156)

  Source: [microui.h:222](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_5aec43c5e9520547).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_end](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L222)

- [`ui\mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L772)

  **Call shape [`mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L772):**

  ```lm2
  ui\microui\mu_end_popup(input_ctx)
  ```

  **C implementation:** [microui.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1186)

  Source: [microui.h:292](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_78bd37124d0e84ff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_end_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L292)

- [`ui\mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L782)

  **Call shape [`mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L782):**

  ```lm2
  ui\microui\mu_end_window(input_ctx)
  ```

  **C implementation:** [microui.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1162)

  Source: [microui.h:289](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_4c3ba45c0ba43af6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_end_window](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L289)

- [`ui\mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L82)

  **Call shape [`mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L82):**

  ```lm2
  ui\microui\mu_open_popup(input_ctx input_name)
  ```

  **C implementation:** [microui.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1168)

  Source: [microui.h:290](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L290) · [microui.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_bacfa7b7bef63452).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_open_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L290)

- [`ui\nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L8780)

  Returns a draw command list iterator to iterate all draw commands accumulated over one frame.

  **Result:** draw command pointer pointing to the first command inside the draw command list

  **Call shape [`nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L8780):**

  ```lm2
  ui\nuklear\nk__begin(input_arg1)
  ```

  <a id="worked-capi_4751e2be561dd940"></a>
  **LMX example · `nk__begin`**

  Save the address returned by `nk__begin` and check it before accessing the data.

  ```lm2
  @ui\nuklear\const_struct_nk_command: address ui\nuklear\nk__begin(inputStructNkContext1)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  const struct nk_command* nk__begin(struct nk_context*);
  ```

  </details>

  **Implementation in header:** [nuklear.h:19902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19902)

  Source: [nuklear.h:1226](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1226) · [nuklear.h:1239](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1239)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4751e2be561dd940).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk__begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1239)

- [`ui\nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L4929)

  # # nk_begin Starts a new window; needs to be called every frame for every window (unless hidden) or otherwise the window gets removed

  **Result:** `true(1)` if the window can be filled up with widgets from this point
  until `nk_end` or `false(0)` otherwise for example if minimized

  **Upstream usage excerpt:**

  ```c
  /* nuklear - v1.00 - public domain */
  static void
  calculator(struct nk_context *ctx)
  {
      if (nk_begin(ctx, "Calculator", nk_rect(10, 10, 180, 250),
          NK_WINDOW_BORDER|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_MOVABLE))
      {
          static int set = 0, prev = 0, op = 0;
          static const char numbers[] = "789456123";
          static const char ops[] = "+-*/";
          static double a = 0, b = 0;
          static double *current = &a;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L4929):**

  ```lm2
  ui\nuklear\nk_begin(input_ctx input_title input_bounds input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  nk_bool nk_begin(struct nk_context *ctx, const char *title, struct nk_rect bounds, nk_flags flags);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:20913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-20913)

  Source: [nuklear.h:1539](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1539) · [nuklear.h:1559](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1559)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1781e192a863ac77).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1559)

- [`ui\nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3485)

  # # nk_begin_titled Extended window start with separated title and identifier to allow multiple windows with same title but not name

  **Result:** `true(1)` if the window can be filled up with widgets from this point
  until `nk_end` or `false(0)` otherwise for example if minimized

  **Call shape [`nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3485):**

  ```lm2
  ui\nuklear\nk_begin_titled(input_ctx input_name input_title input_bounds input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  nk_bool nk_begin_titled(struct nk_context *ctx, const char *name, const char *title, struct nk_rect bounds, nk_flags flags);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:20919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-20919)

  Source: [nuklear.h:1561](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1561) · [nuklear.h:1582](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1582)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_401c05d6bc0b40fc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_begin_titled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1582)

- [`ui\nk_end`](../../docs/core_catalog/bindings/ui.lm2#L8989)

  # # nk_end Needs to be called at the end of the window building process to process scaling, scrollbars and general cleanup. All widget calls after this functions will result in asserts or no state changes

  **Upstream usage excerpt:**

  ```c
              current = &a;
              if (set) current = &b;
              b = 0; set = 0;
          }
      }
      nk_end(ctx);
  }

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_end`](../../docs/core_catalog/bindings/ui.lm2#L8989):**

  ```lm2
  ui\nuklear\nk_end(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_end(struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21074)

  Source: [nuklear.h:1584](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1584) · [nuklear.h:1598](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1598)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_497ecf63b66acc89).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1598)

- [`ui\nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L4537)

  Starts a new widget group. Requires a previous layouting function to specify a pos/size. ```c nk_bool nk_group_begin(struct nk_context*, const char *title, nk_flags); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Upstream usage excerpt:**

  ```c
  /* calculate scrolled node window position and size */
  nk_layout_space_push(ctx, nk_rect(it->bounds.x - nodedit->scrolling.x,
      it->bounds.y - nodedit->scrolling.y, it->bounds.w, it->bounds.h));

  /* execute node window */
  if (nk_group_begin(ctx, it->name, NK_WINDOW_MOVABLE|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_BORDER|NK_WINDOW_TITLE))
  {
      /* always have last selected node on top */

      node = nk_window_get_panel(ctx);
      if (nk_input_mouse_clicked(in, NK_BUTTON_LEFT, node->bounds) &&
          (!(it->prev && nk_input_mouse_clicked(in, NK_BUTTON_LEFT,
          nk_layout_space_rect_to_screen(ctx, node->bounds)))) &&
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L4537):**

  ```lm2
  ui\nuklear\nk_group_begin(input_arg1 input_title input_arg3)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23535)

  Source: [nuklear.h:2889](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2889) · [nuklear.h:2903](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2903)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cb04848447116e60).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_group_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2903)

- [`ui\nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3460)

  Starts a new widget group. Requires a previous layouting function to specify a pos/size. ```c nk_bool nk_group_begin_titled(struct nk_context*, const char *name, const char *title, nk_flags); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3460):**

  ```lm2
  ui\nuklear\nk_group_begin_titled(input_arg1 input_name input_title input_arg4)
  ```

  **Implementation in header:** [nuklear.h:23496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23496)

  Source: [nuklear.h:2905](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2905) · [nuklear.h:2918](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2918)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e0cdf75283f456e4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_group_begin_titled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2918)

- [`ui\nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L8838)

  # # nk_group_end Ends a widget group ```c void nk_group_end(struct nk_context*); ```

  **Upstream usage excerpt:**

  ```c
      it->color.r = (nk_byte)nk_propertyi(ctx, "#R:", 0, it->color.r, 255, 1,1);
      it->color.g = (nk_byte)nk_propertyi(ctx, "#G:", 0, it->color.g, 255, 1,1);
      it->color.b = (nk_byte)nk_propertyi(ctx, "#B:", 0, it->color.b, 255, 1,1);
      it->color.a = (nk_byte)nk_propertyi(ctx, "#A:", 0, it->color.a, 255, 1,1);
      /* ====================================================*/
      nk_group_end(ctx);
  }
  {
      /* node connector and linking */
      float space;
      struct nk_rect bounds;
      bounds = nk_layout_space_rect_to_local(ctx, node->bounds);
      bounds.x += nodedit->scrolling.x;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L8838):**

  ```lm2
  ui\nuklear\nk_group_end(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23540)

  Source: [nuklear.h:2920](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2920) · [nuklear.h:2931](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2931)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e72ff9a24cc37db1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_group_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2931)

- [`ui\nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L8854)

  Begins the input mirroring process by resetting text, scroll mouse, previous mouse position and movement as well as key state transitions.

  **Call shape [`nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L8854):**

  ```lm2
  ui\nuklear\nk_input_begin(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_input_begin(struct nk_context*);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18290)

  Source: [nuklear.h:835](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L835) · [nuklear.h:846](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L846)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ed63e76093658728).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L846)

- [`ui\nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L8861)

  End the input mirroring process by resetting mouse grabbing state to ensure the mouse cursor is not grabbed indefinitely.

  **Call shape [`nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L8861):**

  ```lm2
  ui\nuklear\nk_input_end(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_input_end(struct nk_context *ctx);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18310)

  Source: [nuklear.h:957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L957) · [nuklear.h:968](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_21e730ebd98c38d0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L968)

- [`ui\nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L6751)

  **Call shape [`nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L6751):**

  ```lm2
  ui\nuklear\nk_list_view_begin(input_arg1 input_out input_id input_arg4 input_row_height input_row_count)
  ```

  **Implementation in header:** [nuklear.h:23631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23631)

  Source: [nuklear.h:3302](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3302) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8351092d0cc2791f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_list_view_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3302)

- [`ui\nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L9065)

  **Call shape [`nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L9065):**

  ```lm2
  ui\nuklear\nk_list_view_end(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:23689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23689)

  Source: [nuklear.h:3303](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3303) · [nuklear.h:3303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3303)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1a59149d7f1a8fbd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_list_view_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3303)

- [`ui\nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L5299)

  **Upstream usage excerpt:**

  ```c

  if (show_app_about)
  {
      /* about popup */
      static struct nk_rect s = {20, 100, 300, 190};
      if (nk_popup_begin(ctx, NK_POPUP_STATIC, "About", NK_WINDOW_CLOSABLE, s))
      {
          nk_layout_row_dynamic(ctx, 20, 1);
          nk_label(ctx, "Nuklear", NK_TEXT_LEFT);
          nk_label(ctx, "By Micha Mettke", NK_TEXT_LEFT);
          nk_label(ctx, "nuklear is licensed under the public domain License.",  NK_TEXT_LEFT);
          nk_popup_end(ctx);
      } else show_app_about = nk_false;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L5299):**

  ```lm2
  ui\nuklear\nk_popup_begin(input_arg1 input_arg2 input_arg3 input_arg4 input_bounds)
  ```

  **Implementation in header:** [nuklear.h:21468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21468)

  Source: [nuklear.h:3780](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3780) · [overview.c:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cb19a20e33be4fe6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_popup_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3780)

- [`ui\nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L8935)

  **Upstream usage excerpt:**

  ```c
              {
                  nk_layout_row_dynamic(ctx, 20, 1);
                  nk_label(ctx, "Nuklear", NK_TEXT_LEFT);
                  nk_label(ctx, "By Micha Mettke", NK_TEXT_LEFT);
                  nk_label(ctx, "nuklear is licensed under the public domain License.",  NK_TEXT_LEFT);
                  nk_popup_end(ctx);
              } else show_app_about = nk_false;
          }

  #ifdef INCLUDE_STYLE
          /* style selector */
          nk_layout_row_dynamic(ctx, 0, 2);
          {
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L8935):**

  ```lm2
  ui\nuklear\nk_popup_end(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:21660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21660)

  Source: [nuklear.h:3782](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3782) · [overview.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ac5885985bc8ee3e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_popup_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3782)

- [`ui\nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8947)

  **Call shape [`nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8947):**

  ```lm2
  ui\nuklear\nk_style_hide_cursor(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:19566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19566)

  Source: [nuklear.h:3937](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3937) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c5a0c684f76a5114).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_hide_cursor](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3937)

- [`ui\nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L8335)

  **Call shape [`nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L8335):**

  ```lm2
  ui\nuklear\nk_style_item_hide()
  ```

  **Implementation in header:** [nuklear.h:18790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18790)

  Source: [nuklear.h:5654](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5654)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7db956857cc70ed3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_item_hide](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5654)

- [`ui\nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8953)

  **Call shape [`nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8953):**

  ```lm2
  ui\nuklear\nk_style_show_cursor(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:19561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19561)

  Source: [nuklear.h:3936](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3936) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2442a1e628b1408d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_show_cursor](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3936)

- [`ui\nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L3592)

  # # nk_window_collapse Updates collapse state of a window with given name ```c void nk_window_collapse(struct nk_context*, const char *name, enum nk_collapse_states state); ```

  **Call shape [`nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L3592):**

  ```lm2
  ui\nuklear\nk_window_collapse(input_ctx input_name input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21380)

  Source: [nuklear.h:2086](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2086) · [nuklear.h:2100](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2100)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_01b1405ed6a0267e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_collapse](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2100)

- [`ui\nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L3609)

  # # nk_window_collapse_if Updates collapse state of a window with given name if given condition is met ```c void nk_window_collapse_if(struct nk_context*, const char *name, enum nk_collapse_states, int cond); ```

  **Call shape [`nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L3609):**

  ```lm2
  ui\nuklear\nk_window_collapse_if(input_ctx input_name input_state input_cond)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21398)

  Source: [nuklear.h:2102](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2102) · [nuklear.h:2117](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2117)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b3372cc955e56e13).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_collapse_if](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2117)

- [`ui\nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L2170)

  # # nk_window_find Finds and returns a window from passed name

  **Result:** a `nk_window` struct pointing to the identified window or NULL if
  no window with the given name was found

  **Call shape [`nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L2170):**

  ```lm2
  ui\nuklear\nk_window_find(input_ctx input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  struct nk_window *nk_window_find(struct nk_context *ctx, const char *name);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21317)

  Source: [nuklear.h:1600](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1600) · [nuklear.h:1616](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1616)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_39b2c246ebed4243).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_find](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1616)

- [`ui\nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L3624)

  # # nk_window_show updates visibility state of a window with given name ```c void nk_window_show(struct nk_context*, const char *name, enum nk_show_states); ```

  **Call shape [`nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L3624):**

  ```lm2
  ui\nuklear\nk_window_show(input_ctx input_name input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21406)

  Source: [nuklear.h:2119](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2119) · [nuklear.h:2132](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2132)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_025f17053cb97ace).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_show](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2132)

- [`ui\nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L3641)

  # # nk_window_show_if Updates visibility state of a window with given name if a given condition is met ```c void nk_window_show_if(struct nk_context*, const char *name, enum nk_show_states, int cond); ```

  **Call shape [`nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L3641):**

  ```lm2
  ui\nuklear\nk_window_show_if(input_ctx input_name input_state input_cond)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21423)

  Source: [nuklear.h:2134](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2134) · [nuklear.h:2149](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2149)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5d38556863a2f341).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_show_if](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2149)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `ctx` | The current-window context for size, content-region, focus and activity queries. |
| `name` | The specific container or window name to query. |

- [`ui\mu_get_container`](../../docs/core_catalog/bindings/ui.lm2#L72)

  **Call shape [`mu_get_container`](../../docs/core_catalog/bindings/ui.lm2#L72):**

  ```lm2
  ui\microui\mu_get_container(input_ctx input_name)
  ```

  **C implementation:** [microui.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-331)

  Source: [microui.h:232](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L232) · [microui.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_d263b1f54cb7ebdf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_get_container](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L232)

- [`ui\mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L749)

  **Call shape [`mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L749):**

  ```lm2
  ui\microui\mu_get_current_container(input_ctx)
  ```

  **C implementation:** [microui.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-304)

  Source: [microui.h:231](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_f3759cab1bd9548c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_get_current_container](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L231)

- [`ui\nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L8498)

  # # nk_item_is_any_active

  **Result:** if the any window is being hovered or any widget is currently active.
  Can be used to decide if input should be processed by UI or your specific input handling.
  Example could be UI and 3D camera to move inside a 3D space.
  ```c
  nk_bool nk_item_is_any_active(struct nk_context*);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if any window is hovered or any item is active or `false(0)` otherwise

  **Call shape [`nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L8498):**

  ```lm2
  ui\nuklear\nk_item_is_any_active(input_ctx)
  ```

  **Implementation in header:** [nuklear.h:21250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21250)

  Source: [nuklear.h:1972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1972) · [nuklear.h:1988](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1988)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c39c3e6581821802).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_item_is_any_active](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1988)

- [`ui\nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L8584)

  # # nk_window_get_content_region

  **Result:** the position and size of the currently visible and non-clipped space
  inside the currently processed window.

  `nk_rect` struct with screen position and size (no scrollbar offset)
  of the visible space inside the current window

  **Upstream usage excerpt:**

  ```c
          return nk_false;

      /* allocate the complete window space for drawing */
      {
          struct nk_rect total_space;
          total_space = nk_window_get_content_region(ctx);
          nk_layout_row_dynamic(ctx, total_space.h, 1);
          nk_widget(&total_space, ctx);
          canvas->painter = nk_window_get_canvas(ctx);
      }

      return nk_true;
  }
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L8584):**

  ```lm2
  ui\nuklear\nk_window_get_content_region(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

  ```c
  struct nk_rect nk_window_get_content_region(struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21132)

  Source: [nuklear.h:1733](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1733) · [nuklear.h:1752](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1752)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2ff381b020e1590f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_get_content_region](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1752)

- [`ui\nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L8597)

  # # nk_window_get_content_region_max

  **Result:** the lower right screen position of the currently visible and
  non-clipped space inside the currently processed window.

  `nk_vec2` struct with lower right screen position (no scrollbar offset)
  of the visible space inside the current window

  **Call shape [`nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L8597):**

  ```lm2
  ui\nuklear\nk_window_get_content_region_max(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

  ```c
  struct nk_vec2 nk_window_get_content_region_max(struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21149)

  Source: [nuklear.h:1775](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1775) · [nuklear.h:1794](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1794)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9cc8bcbc39b46d05).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_get_content_region_max](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1794)

- [`ui\nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L8607)

  # # nk_window_get_content_region_min

  **Result:** the upper left position of the currently visible and non-clipped
  space inside the currently processed window.

  **Call shape [`nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L8607):**

  ```lm2
  ui\nuklear\nk_window_get_content_region_min(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

  ```c
  struct nk_vec2 nk_window_get_content_region_min(struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21140)

  Source: [nuklear.h:1754](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1754) · [nuklear.h:1773](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1773)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f57870da2e627d6c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_get_content_region_min](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1773)

- [`ui\nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L8476)

  # # nk_window_get_height

  **Result:** the height of the currently processed window.

  the current window height

  **Call shape [`nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L8476):**

  ```lm2
  ui\nuklear\nk_window_get_height(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

  ```c
  float nk_window_get_height(const struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21124)

  Source: [nuklear.h:1693](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1693) · [nuklear.h:1710](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1710)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bdfa85cb93b0793e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_get_height](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1710)

- [`ui\nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L8483)

  nk_window_get_width

  **Result:** the width of the currently processed window.

  the current window width

  **Call shape [`nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L8483):**

  ```lm2
  ui\nuklear\nk_window_get_width(input_ctx)
  ```

  <a id="worked-capi_7bec1053f7d2c881"></a>
  **LMX example · `nk_window_get_width`**

  Measure how far the result of `nk_window_get_width` lies from `reference`.

  ```lm2
  float: observed ui\nuklear\nk_window_get_width(ctx)
  float: difference observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

  ```c
  float nk_window_get_width(const struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21116)

  Source: [nuklear.h:1675](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1675) · [nuklear.h:1691](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1691)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7bec1053f7d2c881).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_get_width](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1691)

- [`ui\nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L8506)

  # # nk_window_has_focus

  **Result:** if the currently processed window is currently active
  `false(0)` if current window is not active or `true(1)` if it is

  **Call shape [`nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L8506):**

  ```lm2
  ui\nuklear\nk_window_has_focus(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

  ```c
  nk_bool nk_window_has_focus(const struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21199)

  Source: [nuklear.h:1853](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1853) · [nuklear.h:1869](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1869)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_22bbcc1e9c6fa228).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_has_focus](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1869)

- [`ui\nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L2123)

  # # nk_window_is_active Same as nk_window_has_focus for some reason ```c nk_bool nk_window_is_active(struct nk_context *ctx, const char *name); ```

  **Result:** `true(1)` if current window is active or `false(0)` window not found or not active

  **Call shape [`nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L2123):**

  ```lm2
  ui\nuklear\nk_window_is_active(input_ctx input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21302)

  Source: [nuklear.h:1941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1941) · [nuklear.h:1955](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1955)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_14f0c6c51a7d24c8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_is_active](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1955)

- [`ui\nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8515)

  # # nk_window_is_any_hovered

  **Result:** if the any window is being hovered
  ```c
  nk_bool nk_window_is_any_hovered(struct nk_context*);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if any window is hovered or `false(0)` otherwise

  **Call shape [`nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8515):**

  ```lm2
  ui\nuklear\nk_window_is_any_hovered(input_ctx)
  ```

  **Implementation in header:** [nuklear.h:21223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21223)

  Source: [nuklear.h:1957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1957) · [nuklear.h:1970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1970)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c15626a7b4bdf484).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_is_any_hovered](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1970)

- [`ui\nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L2145)

  # # nk_window_is_collapsed

  **Result:** if the window with given name is currently minimized/collapsed
  ```c
  nk_bool nk_window_is_collapsed(struct nk_context *ctx, const char *name);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if current window is minimized and `false(0)` if window not
  found or is not minimized

  **Call shape [`nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L2145):**

  ```lm2
  ui\nuklear\nk_window_is_collapsed(input_ctx input_name)
  ```

  **Implementation in header:** [nuklear.h:21257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21257)

  Source: [nuklear.h:1889](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1889) · [nuklear.h:1905](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1905)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_46cda6dda97548c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_is_collapsed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1905)

- [`ui\nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L2156)

  # # nk_window_is_hidden

  **Result:** if the window with given name is hidden
  ```c
  nk_bool nk_window_is_hidden(struct nk_context *ctx, const char *name);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if current window is hidden or `false(0)` window not found or visible

  **Call shape [`nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L2156):**

  ```lm2
  ui\nuklear\nk_window_is_hidden(input_ctx input_name)
  ```

  **Implementation in header:** [nuklear.h:21287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21287)

  Source: [nuklear.h:1924](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1924) · [nuklear.h:1939](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1939)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a5c0017a31a4ea13).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_is_hidden](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1939)

- [`ui\nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8522)

  # # nk_window_is_hovered Return if the current window is being hovered

  **Result:** `true(1)` if current window is hovered or `false(0)` otherwise

  **Call shape [`nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8522):**

  ```lm2
  ui\nuklear\nk_window_is_hovered(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

  ```c
  nk_bool nk_window_is_hovered(struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21208)

  Source: [nuklear.h:1871](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1871) · [nuklear.h:1887](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1887)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d1653c6c04ea3c32).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_is_hovered](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1887)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `ctx` | The context whose focus is changed. |
| `id`, `name` | Mu_set_focus selects an item by id; nk_window_set_focus selects a window by name. |

- [`ui\mu_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L383)

  **Call shape [`mu_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L383):**

  ```lm2
  ui\microui\mu_set_focus(input_ctx input_id)
  ```

  **C implementation:** [microui.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-213)

  Source: [microui.h:223](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L223) · [microui.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_df77cc2472027e23).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_set_focus](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L223)

- [`ui\nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L3440)

  # # nk_window_set_focus Sets the window with given name as active ```c void nk_window_set_focus(struct nk_context*, const char *name); ```

  **Call shape [`nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L3440):**

  ```lm2
  ui\nuklear\nk_window_set_focus(input_ctx input_name)
  ```

  <a id="worked-capi_8ffda1c85d951b9d"></a>
  **LMX example · `nk_window_set_focus`**

  Call `nk_window_set_focus` only after a settings change.

  ```lm2
  if: settingsChanged
      ui\nuklear\nk_window_set_focus(ctx name)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21432)

  Source: [nuklear.h:2038](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2038) · [nuklear.h:2051](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2051)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8ffda1c85d951b9d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_set_focus](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2051)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `ctx` | The context of the current popup or containing named windows. |
| `name` | The window name to close or query with is_closed. |

- [`ui\nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L8929)

  **Upstream usage excerpt:**

  ```c
      nk_layout_row_dynamic(ctx, 25, 1);
      nk_label(ctx, "A terrible error as occurred", NK_TEXT_LEFT);
      nk_layout_row_dynamic(ctx, 25, 2);
      if (nk_button_label(ctx, "OK")) {
          popup_active = 0;
          nk_popup_close(ctx);
      }
      if (nk_button_label(ctx, "Cancel")) {
          popup_active = 0;
          nk_popup_close(ctx);
      }
      nk_popup_end(ctx);
  } else popup_active = nk_false;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L8929):**

  ```lm2
  ui\nuklear\nk_popup_close(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:21648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21648)

  Source: [nuklear.h:3781](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3781) · [overview.c:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L867)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f25c3740b48aa74f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_popup_close](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3781)

- [`ui\nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L3432)

  # # nk_window_close Closes a window and marks it for being freed at the end of the frame ```c void nk_window_close(struct nk_context *ctx, const char *name); ```

  **Call shape [`nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L3432):**

  ```lm2
  ui\nuklear\nk_window_close(input_ctx input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21326)

  Source: [nuklear.h:2071](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2071) · [nuklear.h:2084](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2084)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_81682c171170f2e5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_close](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2084)

- [`ui\nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L2134)

  # # nk_window_is_closed

  **Result:** if the window with given name was closed by calling `nk_close`
  ```c
  nk_bool nk_window_is_closed(struct nk_context *ctx, const char *name);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if current window was closed or `false(0)` window not found or not closed

  **Upstream usage excerpt:**

  ```c
              nodedit->scrolling.x += in->mouse.delta.x;
              nodedit->scrolling.y += in->mouse.delta.y;
          }
      }
      nk_end(ctx);
      return !nk_window_is_closed(ctx, "NodeEdit");
  }

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L2134):**

  ```lm2
  ui\nuklear\nk_window_is_closed(input_ctx input_name)
  ```

  <a id="worked-capi_76a3eaa3ba1ebda7"></a>
  **LMX example · `nk_window_is_closed`**

  Record the answer from `nk_window_is_closed` and count true results.

  ```lm2
  int: matches 0
  ui\nuklear\nk_bool: flag ui\nuklear\nk_window_is_closed(ctx name)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:21272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21272)

  Source: [nuklear.h:1907](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1907) · [nuklear.h:1922](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1922)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_76a3eaa3ba1ebda7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_is_closed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1922)

<a id="purpose-input"></a>
## Mouse, keyboard and input

Feed input changes into the interface context before building widgets that depend on them.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context receiving keyboard and mouse events. |
| `key`, `btn`, `arg2` (`key`), `down` | Key/btn selects a key or button; nk_input_key’s down specifies press or release. Microui selects it through keydown/keyup/mousedown/mouseup. |
| `x`, `y` | Input coordinates of the new mouse position in UI space. |
| `arg2` (`c`), `arg2` (`unicode`) | One character of input: c is a char; unicode is an nk_rune code point. |
| `rect`, `arg1` (`i`), `arg2` (`id`), `arg3` (`rect`) | Queries take recorded input i, button id and rectangle rect. Mu_mouse_over checks its rect using ctx. |

- [`ui\mu_input_keydown`](../../docs/core_catalog/bindings/ui.lm2#L247)

  **Call shape [`mu_input_keydown`](../../docs/core_catalog/bindings/ui.lm2#L247):**

  ```lm2
  ui\microui\mu_input_keydown(input_ctx input_key)
  ```

  **C implementation:** [microui.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-404)

  Source: [microui.h:243](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L243) · [microui.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_eedd50edf66365f2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_keydown](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L243)

- [`ui\mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L253)

  **Call shape [`mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L253):**

  ```lm2
  ui\microui\mu_input_keyup(input_ctx input_key)
  ```

  **C implementation:** [microui.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-410)

  Source: [microui.h:244](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L244) · [microui.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_042c8cf174be87d0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_keyup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L244)

- [`ui\mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L330)

  **Call shape [`mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L330):**

  ```lm2
  ui\microui\mu_input_mousedown(input_ctx input_x input_y input_btn)
  ```

  **C implementation:** [microui.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-385)

  Source: [microui.h:240](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L240) · [microui.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_8613e02d94caf006).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_mousedown](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L240)

- [`ui\mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L308)

  ============================================================================ * input handlers *============================================================================

  **Call shape [`mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L308):**

  ```lm2
  ui\microui\mu_input_mousemove(input_ctx input_x input_y)
  ```

  **C implementation:** [microui.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-380)

  Source: [microui.c:376](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L376) · [microui.h:239](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_1d0c0b2ac3a89ace).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_mousemove](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L239)

- [`ui\mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L338)

  **Call shape [`mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L338):**

  ```lm2
  ui\microui\mu_input_mouseup(input_ctx input_x input_y input_btn)
  ```

  **C implementation:** [microui.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-392)

  Source: [microui.h:241](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L241) · [microui.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_82c3ed0e056e3cf9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_mouseup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L241)

- [`ui\mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L438)

  **Call shape [`mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L438):**

  ```lm2
  ui\microui\mu_mouse_over(input_ctx input_rect)
  ```

  **C implementation:** [microui.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-672)

  Source: [microui.h:265](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L265) · [microui.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_c0803dc311e54d6c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_mouse_over](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L265)

- [`ui\nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L3389)

  Copies a single ASCII character into an internal text buffer

  **Call shape [`nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L3389):**

  ```lm2
  ui\nuklear\nk_input_char(input_arg1 input_arg2)
  ```

  <a id="worked-capi_97c6f2dfbb6c9b56"></a>
  **LMX example · `nk_input_char`**

  Count calls to `nk_input_char` while processing the next item.

  ```lm2
  if: hasItem
      ui\nuklear\nk_input_char(inputStructNkContext1 inputChar2)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  This is basically a helper function to quickly push ASCII characters into
  nuklear.

  note: Stores up to NK_INPUT_MAX bytes between `nk_input_begin` and `nk_input_end`.

  ```c
  void nk_input_char(struct nk_context *ctx, char c);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18405)

  Source: [nuklear.h:908](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L908) · [nuklear.h:924](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L924)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_97c6f2dfbb6c9b56).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_char](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L924)

- [`ui\nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L5225)

  Mirrors the state of a specific key to nuklear

  **Call shape [`nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L5225):**

  ```lm2
  ui\nuklear\nk_input_key(input_arg1 input_arg2 input_down)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_input_key(struct nk_context*, enum nk_keys key, nk_bool down);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18337)

  Source: [nuklear.h:862](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L862) · [nuklear.h:874](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L874)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9aa49e8dcd45ec22).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_key](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L874)

- [`ui\nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L5951)

  Mirrors current mouse position to nuklear

  **Call shape [`nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L5951):**

  ```lm2
  ui\nuklear\nk_input_motion(input_arg1 input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_input_motion(struct nk_context *ctx, int x, int y);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18325)

  Source: [nuklear.h:848](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L848) · [nuklear.h:860](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L860)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4c23222a9cbe76be).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_motion](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L860)

- [`ui\nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2510)

  **Upstream usage excerpt:**

  ```c
  if (nk_group_begin(ctx, it->name, NK_WINDOW_MOVABLE|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_BORDER|NK_WINDOW_TITLE))
  {
      /* always have last selected node on top */

      node = nk_window_get_panel(ctx);
      if (nk_input_mouse_clicked(in, NK_BUTTON_LEFT, node->bounds) &&
          (!(it->prev && nk_input_mouse_clicked(in, NK_BUTTON_LEFT,
          nk_layout_space_rect_to_screen(ctx, node->bounds)))) &&
          nodedit->end != it)
      {
          updated = it;
      }

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2510):**

  ```lm2
  ui\nuklear\nk_input_mouse_clicked(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:18640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18640)

  Source: [nuklear.h:4974](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4974) · [node_editor.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c75069b08a92e28c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_mouse_clicked](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4974)

- [`ui\nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L6205)

  Converts a unicode rune into UTF-8 and copies the result into an internal text buffer.

  **Call shape [`nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L6205):**

  ```lm2
  ui\nuklear\nk_input_unicode(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Stores up to NK_INPUT_MAX bytes between `nk_input_begin` and `nk_input_end`.

  ```c
  void nk_input_unicode(struct nk_context*, nk_rune rune);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18414)

  Source: [nuklear.h:941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L941) · [nuklear.h:955](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L955)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_588a399f23546598).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_unicode](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L955)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`i`) | The recorded Nuklear input state read by the queries. |
| `arg2` (`id`), `arg2` (`key`) | Id selects a mouse button; key selects a key. Pressed/released checks a state transition, while down checks the current press. |

- [`ui\nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L2450)

  **Call shape [`nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L2450):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click(input_arg1 input_arg2)
  ```

  <a id="worked-capi_f583d75d667aab78"></a>
  **LMX example · `nk_input_has_mouse_click`**

  Record the answer from `nk_input_has_mouse_click` and count true results.

  ```lm2
  int: matches 0
  ui\nuklear\nk_bool: flag ui\nuklear\nk_input_has_mouse_click(inputStructNkInput1 inputEnumNkButtons2)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:18423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18423)

  Source: [nuklear.h:4960](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4960) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f583d75d667aab78).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_has_mouse_click](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4960)

- [`ui\nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2556)

  **Call shape [`nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2556):**

  ```lm2
  ui\nuklear\nk_input_is_key_down(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18695)

  Source: [nuklear.h:4980](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4980) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4e8dd2f6a89c5a4a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_is_key_down](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4980)

- [`ui\nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2563)

  **Call shape [`nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2563):**

  ```lm2
  ui\nuklear\nk_input_is_key_pressed(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18675)

  Source: [nuklear.h:4978](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4978) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9e704cbe91da003f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_is_key_pressed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4978)

- [`ui\nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2570)

  **Call shape [`nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2570):**

  ```lm2
  ui\nuklear\nk_input_is_key_released(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18685)

  Source: [nuklear.h:4979](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4979) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9d2de3c33ee982fd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_is_key_released](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4979)

- [`ui\nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L2457)

  **Upstream usage excerpt:**

  ```c
          }
          nk_layout_space_end(ctx);

          /* window content scrolling */
          if (nk_input_is_mouse_hovering_rect(in, nk_window_get_bounds(ctx)) &&
              nk_input_is_mouse_down(in, NK_BUTTON_MIDDLE)) {
              nodedit->scrolling.x += in->mouse.delta.x;
              nodedit->scrolling.y += in->mouse.delta.y;
          }
      }
      nk_end(ctx);
      return !nk_window_is_closed(ctx, "NodeEdit");
  }
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L2457):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_down(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18647)

  Source: [nuklear.h:4975](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4975) · [node_editor.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_74362c17943e7200).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_is_mouse_down](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4975)

- [`ui\nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L8652)

  **Call shape [`nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L8652):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_moved(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:18669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18669)

  Source: [nuklear.h:4973](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4973) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_528c2ca2d5124a46).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_is_mouse_moved](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4973)

- [`ui\nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2464)

  **Upstream usage excerpt:**

  ```c
  nk_layout_row_dynamic(ctx, 30, 1);
  nk_label(ctx, "Mouse Buttons", NK_TEXT_LEFT);
  nk_layout_row_dynamic(ctx, 20, 2);
  for (i = 0; i < NK_BUTTON_MAX; i++) {
      nk_label(ctx, button_names[i], NK_TEXT_LEFT);
      if (nk_input_is_mouse_pressed(in, (enum nk_buttons)i))
          nk_label(ctx, "Pressed", NK_TEXT_LEFT);
      else if (nk_input_is_mouse_down(in, (enum nk_buttons)i))
          nk_label(ctx, "Down", NK_TEXT_LEFT);
      else if (nk_input_is_mouse_released(in, (enum nk_buttons)i))
          nk_label(ctx, "Released", NK_TEXT_LEFT);
      else
          nk_label(ctx, "Up", NK_TEXT_LEFT);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2464):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_pressed(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18653)

  Source: [nuklear.h:4976](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4976) · [overview.c:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1498)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_68c2fd4c63cab2fa).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_is_mouse_pressed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4976)

- [`ui\nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L2471)

  **Upstream usage excerpt:**

  ```c
      struct nk_rect circle;
      circle.x = node->bounds.x-4;
      circle.y = node->bounds.y + space * (float)(n+1);
      circle.w = 8; circle.h = 8;
      nk_fill_circle(canvas, circle, nk_rgb(100, 100, 100));
      if (nk_input_is_mouse_released(in, NK_BUTTON_LEFT) &&
          nk_input_is_mouse_hovering_rect(in, circle) &&
          nodedit->linking.active && nodedit->linking.node != it) {
          nodedit->linking.active = nk_false;
          node_editor_link(nodedit, nodedit->linking.input_id,
              nodedit->linking.input_slot, it->ID, n);
      }
  }
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L2471):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_released(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18663)

  Source: [nuklear.h:4977](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4977) · [node_editor.c:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6c29172f4ff28a2b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_is_mouse_released](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4977)

<a id="purpose-dialogs"></a>
## Dialogs

A dialog receives labels, selection options and an initial value; its result reflects the user’s choice.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `type`, `callback`, `userdata`, `props` | An SDL file dialog takes type/properties and a callback receiving selected paths and userdata. |
| `window`, `filters`, `nfilters`, `default_location`, `allow_many` | Window is the parent window; filters/nfilters supplies a filter list; default_location is the initial path; allow_many permits multiple files/folders. |
| `messageboxdata`, `buttonid`, `flags`, `title`, `message` | An SDL message box takes a complete description or flags/title/message. Buttonid is the output ID of the chosen button. |
| `aTitle`, `aMessage`, `aDefaultInput`, `aDialogType`, `aIconType`, `aDefaultButton` | Tinyfiledialogs takes a title, message, dialog/icon kind and default button or input text. |
| `aDefaultPathAndOrFile`, `aNumOfFilterPatterns`, `aFilterPatterns`, `aSingleFilterDescription`, `aAllowMultipleSelects`, `aDefaultPath` | The initial path, file-pattern array with its element count and description; aAllowMultipleSelects enables multiple selection. |
| `aDefaultHexRGB`, `aDefaultRGB`, `aoResultRGB` | The initial color is a #RRGGBB string or three RGB bytes; aoResultRGB receives the three selected RGB bytes. |
| `aMbcsString`, `aUtf16string`, `aUtf8string` | The input string in the encoding named by the conversion function. The function returns the converted string. |

- [`ui\ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L10818)

  Create and launch a file dialog with the specified properties.

  **Call shape [`SDL_ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L10818):**

  ```lm2
  ui\sdl\ShowFileDialogWithProperties(input_type input_callback input_userdata input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These are the supported properties:

  - `SDL_PROP_FILE_DIALOG_FILTERS_POINTER`: a pointer to a list of
  SDL_DialogFileFilter structs, which will be used as filters for
  file-based selections. Ignored if the dialog is an "Open Folder" dialog.
  If non-NULL, the array of filters must remain valid at least until the
  callback is invoked.
  - `SDL_PROP_FILE_DIALOG_NFILTERS_NUMBER`: the number of filters in the
  array of filters, if it exists.
  - `SDL_PROP_FILE_DIALOG_WINDOW_POINTER`: the window that the dialog should
  be modal for.
  - `SDL_PROP_FILE_DIALOG_LOCATION_STRING`: the default folder or file to
  start the dialog at.
  - `SDL_PROP_FILE_DIALOG_MANY_BOOLEAN`: true to allow the user to select
  more than one entry.
  - `SDL_PROP_FILE_DIALOG_TITLE_STRING`: the title for the dialog.
  - `SDL_PROP_FILE_DIALOG_ACCEPT_STRING`: the label that the accept button
  should have.
  - `SDL_PROP_FILE_DIALOG_CANCEL_STRING`: the label that the cancel button
  should have.

  Note that each platform may or may not support any of the properties.

  threadsafety: This function should be called only from the main thread. The
  callback may be invoked from the same thread or from a
  different one, depending on the OS's constraints.

  since: This function is available since SDL 3.2.0.

  sa: SDL_FileDialogType
  sa: SDL_DialogFileCallback
  sa: SDL_DialogFileFilter
  sa: SDL_ShowOpenFileDialog
  sa: SDL_ShowSaveFileDialog
  sa: SDL_ShowOpenFolderDialog

  </details>

  **C implementation:** [SDL_dialog.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=en#line-26)

  Source: [SDL_dialog.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L279) · [SDL_dialog.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8badd6c6b18d578).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowFileDialogWithProperties](https://wiki.libsdl.org/SDL3/SDL_ShowFileDialogWithProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L11006)

  Create a modal message box.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L11006):**

  ```lm2
  ui\sdl\ShowMessageBox(input_messageboxdata input_buttonid)
  ```

  <a id="worked-capi_02c36f684424171f"></a>
  **LMX example · `SDL_ShowMessageBox`**

  Record the answer from `ShowMessageBox` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag ui\sdl\ShowMessageBox(messageboxdata buttonid)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  If your needs aren't complex, it might be easier to use
  SDL_ShowSimpleMessageBox.

  This function should be called on the thread that created the parent
  window, or on the main thread if the messagebox has no parent. It will
  block execution of that thread until the user clicks a button or closes the
  messagebox.

  This function may be called at any time, even before SDL_Init(). This makes
  it useful for reporting errors like a failure to create a renderer or
  OpenGL context.

  On X11, SDL rolls its own dialog box with X11 primitives instead of a
  formal toolkit like GTK+ or Qt.

  Note that if SDL_Init() would fail because there isn't any available video
  target, this function is likely to fail for the same reasons. If this is a
  concern, check the return value from this function and fall back to writing
  to stderr if you can.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ShowSimpleMessageBox

  </details>

  **C implementation:** [SDL_video.c:5975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5975)

  Source: [SDL_messagebox.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L141) · [SDL_messagebox.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02c36f684424171f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowMessageBox](https://wiki.libsdl.org/SDL3/SDL_ShowMessageBox) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10801)

  Displays a dialog that lets the user select a file on their filesystem.

  **Call shape [`SDL_ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10801):**

  ```lm2
  ui\sdl\ShowOpenFileDialog(input_callback input_userdata input_window input_filters input_nfilters input_default_location input_allow_many)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is an asynchronous function; it will return immediately, and the
  result will be passed to the callback.

  The callback will be invoked with a null-terminated list of files the user
  chose. The list will be empty if the user canceled the dialog, and it will
  be NULL if an error occurred.

  Note that the callback may be called from a different thread than the one
  the function was invoked on.

  Depending on the platform, the user may be allowed to input paths that
  don't yet exist.

  On Linux, dialogs may require XDG Portals, which requires DBus, which
  requires an event-handling loop. Apps that do not use SDL to handle events
  should add a call to SDL_PumpEvents in their main loop.

  threadsafety: This function should be called only from the main thread. The
  callback may be invoked from the same thread or from a
  different one, depending on the OS's constraints.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DialogFileCallback
  sa: SDL_DialogFileFilter
  sa: SDL_ShowSaveFileDialog
  sa: SDL_ShowOpenFolderDialog
  sa: SDL_ShowFileDialogWithProperties

  </details>

  **C implementation:** [SDL_dialog.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=en#line-67)

  Source: [SDL_dialog.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L115) · [SDL_dialog.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2287105fb45b2c39).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowOpenFileDialog](https://wiki.libsdl.org/SDL3/SDL_ShowOpenFileDialog) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L10747)

  Displays a dialog that lets the user select a folder on their filesystem.

  **Call shape [`SDL_ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L10747):**

  ```lm2
  ui\sdl\ShowOpenFolderDialog(input_callback input_userdata input_window input_default_location input_allow_many)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is an asynchronous function; it will return immediately, and the
  result will be passed to the callback.

  The callback will be invoked with a null-terminated list of files the user
  chose. The list will be empty if the user canceled the dialog, and it will
  be NULL if an error occurred.

  Note that the callback may be called from a different thread than the one
  the function was invoked on.

  Depending on the platform, the user may be allowed to input paths that
  don't yet exist.

  On Linux, dialogs may require XDG Portals, which requires DBus, which
  requires an event-handling loop. Apps that do not use SDL to handle events
  should add a call to SDL_PumpEvents in their main loop.

  threadsafety: This function should be called only from the main thread. The
  callback may be invoked from the same thread or from a
  different one, depending on the OS's constraints.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DialogFileCallback
  sa: SDL_ShowOpenFileDialog
  sa: SDL_ShowSaveFileDialog
  sa: SDL_ShowFileDialogWithProperties

  </details>

  **C implementation:** [SDL_dialog.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=en#line-112)

  Source: [SDL_dialog.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L217) · [SDL_dialog.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d1bdfdf185259ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowOpenFolderDialog](https://wiki.libsdl.org/SDL3/SDL_ShowOpenFolderDialog) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10772)

  Displays a dialog that lets the user choose a new or existing file on their filesystem.

  **Call shape [`SDL_ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10772):**

  ```lm2
  ui\sdl\ShowSaveFileDialog(input_callback input_userdata input_window input_filters input_nfilters input_default_location)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is an asynchronous function; it will return immediately, and the
  result will be passed to the callback.

  The callback will be invoked with a null-terminated list of files the user
  chose. The list will be empty if the user canceled the dialog, and it will
  be NULL if an error occurred.

  Note that the callback may be called from a different thread than the one
  the function was invoked on.

  The chosen file may or may not already exist.

  On Linux, dialogs may require XDG Portals, which requires DBus, which
  requires an event-handling loop. Apps that do not use SDL to handle events
  should add a call to SDL_PumpEvents in their main loop.

  threadsafety: This function should be called only from the main thread. The
  callback may be invoked from the same thread or from a
  different one, depending on the OS's constraints.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DialogFileCallback
  sa: SDL_DialogFileFilter
  sa: SDL_ShowOpenFileDialog
  sa: SDL_ShowOpenFolderDialog
  sa: SDL_ShowFileDialogWithProperties

  </details>

  **C implementation:** [SDL_dialog.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=en#line-90)

  Source: [SDL_dialog.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L168) · [SDL_dialog.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d899c41dee1cde08).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowSaveFileDialog](https://wiki.libsdl.org/SDL3/SDL_ShowSaveFileDialog) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10836)

  Display a simple modal message box.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10836):**

  ```lm2
  ui\sdl\ShowSimpleMessageBox(input_flags input_title input_message input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If your needs aren't complex, this function is preferred over
  SDL_ShowMessageBox.

  `flags` may be any of the following:

  - `SDL_MESSAGEBOX_ERROR`: error dialog
  - `SDL_MESSAGEBOX_WARNING`: warning dialog
  - `SDL_MESSAGEBOX_INFORMATION`: informational dialog

  This function should be called on the thread that created the parent
  window, or on the main thread if the messagebox has no parent. It will
  block execution of that thread until the user clicks a button or closes the
  messagebox.

  This function may be called at any time, even before SDL_Init(). This makes
  it useful for reporting errors like a failure to create a renderer or
  OpenGL context.

  On X11, SDL rolls its own dialog box with X11 primitives instead of a
  formal toolkit like GTK+ or Qt.

  Note that if SDL_Init() would fail because there isn't any available video
  target, this function is likely to fail for the same reasons. If this is a
  concern, check the return value from this function and fall back to writing
  to stderr if you can.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ShowMessageBox

  </details>

  **C implementation:** [SDL_video.c:6101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6101)

  Source: [SDL_messagebox.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L179) · [SDL_messagebox.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faab0f52fdcc3ee2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowSimpleMessageBox](https://wiki.libsdl.org/SDL3/SDL_ShowSimpleMessageBox) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L14210)

  if you pass "tinyfd_query" as aTitle, the functions will not display the dialogs but will return 0 for console mode, 1 for graphic mode. tinyfd_response is then filled with the retain solution. possible values for tinyfd_response are (all lowercase) for graphic mode: windows_wchar windows applescript kdialog zenity zenity3 yad matedialog shellementary qarma shanty boxer python2-tkinter python3-tkinter python-dbus perl-dbus gxmessage gmessage xmessage xdialog gdialog dunst for console mode: dialog whiptail basicinput no_solution

  **Upstream usage excerpt:**

  ```c
  FILE * lIn;
  wchar_t lWcharBuff[1024];
  wchar_t lBuffer[1024];
  wchar_t const * lFilterPatterns[2] = { L"*.txt", L"*.text" };

  tinyfd_beep();

  /* we query tinyfiledialogs version number */
  lWillBeGraphicMode = tinyfd_inputBoxW(L"tinyfd_query", NULL, NULL);

  wcscpy(lBuffer, L"v");
  mbstowcs(lWcharBuff, tinyfd_version, strlen(tinyfd_version) + 1);
  wcscat(lBuffer, lWcharBuff);
  ```

  The example uses Win32 system dialogs. Example license — Zlib.

  **Call shape [`tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L14210):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_beep()
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-738) · [tinyfiledialogs.c:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-4713)

  Source: [tinyfiledialogs.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L120) · [tinyfiledialogs.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_b0dfe54c34813926).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L14044)

  returns NULL on cancel

  **Upstream usage excerpt:**

  ```c
          return 1;
  }

  tinyfd_messageBox("The selected folder is", lTheSelectFolderName, "ok", "info", 1);

  lTheHexColor = tinyfd_colorChooser(
          "choose a nice color",
          "#FF0077",
          lRgbColor,
          lRgbColor);

  if (!lTheHexColor)
  {
  ```

  Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

  **Call shape [`tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L14044):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_colorChooser(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3572) · [tinyfiledialogs.c:8063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-8063)

  Source: [tinyfiledialogs.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L175) · [tinyfiledialogs.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_e09d422fd0a1f36f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L14128)

  windows only - utf-16 version

  **Upstream usage excerpt:**

  ```c
  }

  tinyfd_messageBoxW(L"The selected folder is",
          lTheSelectFolderName, L"ok", L"info", 1);

  lTheHexColor = tinyfd_colorChooserW(
          L"choose a nice color",
          L"#FF0077",
          lRgbColor,
          lRgbColor);

  if (!lTheHexColor)
  {
  ```

  The example uses Win32 system dialogs. Example license — Zlib.

  **Call shape [`tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L14128):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_colorChooserW(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
  ```

  **C implementation:** [tinyfiledialogs.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-2234)

  Source: [tinyfiledialogs.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L239) · [tinyfiledialogs.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_21a08e64e3f97f8b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L13909)

  0 for cancel/no , 1 for ok/yes , 2 for no in yesnocancel

  **Upstream usage excerpt:**

  ```c
  #endif

          tinyfd_beep();

          /* we query tinyfiledialogs version number */
          lWillBeGraphicMode = tinyfd_inputBox("tinyfd_query", NULL, NULL);

          strcpy(lBuffer, "tinyfiledialogs\nv");
          strcat(lBuffer, tinyfd_version);
          if (lWillBeGraphicMode)
          {
                  strcat(lBuffer, "\ngraphic mode: ");
          }
  ```

  Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

  **Call shape [`tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L13909):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_inputBox(input_aTitle input_aMessage input_aDefaultInput)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3249) · [tinyfiledialogs.c:6074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-6074)

  Source: [tinyfiledialogs.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L146) · [tinyfiledialogs.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_bcc1bd1be52c7ed5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13973)

  windows only - utf-16 version

  **Upstream usage excerpt:**

  ```c
  wchar_t const * lFilterPatterns[2] = { L"*.txt", L"*.text" };

  tinyfd_beep();

  /* we query tinyfiledialogs version number */
  lWillBeGraphicMode = tinyfd_inputBoxW(L"tinyfd_query", NULL, NULL);

  wcscpy(lBuffer, L"v");
  mbstowcs(lWcharBuff, tinyfd_version, strlen(tinyfd_version) + 1);
  wcscat(lBuffer, lWcharBuff);
  if (lWillBeGraphicMode)
  {
          wcscat(lBuffer, L"\ngraphic mode: ");
  ```

  The example uses Win32 system dialogs. Example license — Zlib.

  **Call shape [`tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13973):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_inputBoxW(input_aTitle input_aMessage input_aDefaultInput)
  ```

  **C implementation:** [tinyfiledialogs.c:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1734)

  Source: [tinyfiledialogs.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L207) · [tinyfiledialogs.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_4353dd9aa618a7a4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L13880)

  **Call shape [`tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L13880):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_mbcsTo16(input_aMbcsString)
  ```

  **C implementation:** [tinyfiledialogs.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-644)

  Source: [tinyfiledialogs.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L81) · [tinyfiledialogs.c:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L644)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_20fbeff760ac15fe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L13871)

  **Call shape [`tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L13871):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_mbcsTo8(input_aMbcsString)
  ```

  **C implementation:** [tinyfiledialogs.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-730)

  Source: [tinyfiledialogs.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L82) · [tinyfiledialogs.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L730)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_2c675eb71d39ace1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L14023)

  return has only meaning for tinyfd_query

  **Upstream usage excerpt:**

  ```c
          else
          {
                  strcat(lBuffer, "\nconsole mode: ");
          }
          strcat(lBuffer, tinyfd_response);
          tinyfd_messageBox("hello", lBuffer, "ok", "info", 0);

          tinyfd_notifyPopup("the title", "the message\n\tfrom outer-space", "info");

          if ( lWillBeGraphicMode && ! tinyfd_forceConsole )
          {
  #if 0
                  lIntValue = tinyfd_messageBox("Hello World", "\
  ```

  Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

  **Call shape [`tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L14023):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_messageBox(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3108) · [tinyfiledialogs.c:4784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-4784)

  Source: [tinyfiledialogs.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L138) · [tinyfiledialogs.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_02ea26d88014973f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L14149)

  windows only - utf-16 version

  **Upstream usage excerpt:**

  ```c
  wcscat(lBuffer, lWcharBuff);
  wcscat(lBuffer, L"\n");
  mbstowcs(lWcharBuff, tinyfd_needs + 78, strlen(tinyfd_needs + 78) + 1);
  wcscat(lBuffer, lWcharBuff);

  tinyfd_messageBoxW(L"hello", lBuffer, L"ok", L"info", 0);

  tinyfd_notifyPopupW(L"the title", L"the message\n\tfrom outer-space", L"info");

  lPassword = tinyfd_inputBoxW(
          L"a password box", L"your password will be revealed later", NULL);

  if (!lPassword) return 1;
  ```

  The example uses Win32 system dialogs. Example license — Zlib.

  **Call shape [`tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L14149):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_messageBoxW(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
  ```

  **C implementation:** [tinyfiledialogs.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1069)

  Source: [tinyfiledialogs.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L198) · [tinyfiledialogs.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_f5ec86f33f5034dc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L13924)

  "info" "warning" "error"

  **Upstream usage excerpt:**

  ```c
                  strcat(lBuffer, "\nconsole mode: ");
          }
          strcat(lBuffer, tinyfd_response);
          tinyfd_messageBox("hello", lBuffer, "ok", "info", 0);

          tinyfd_notifyPopup("the title", "the message\n\tfrom outer-space", "info");

          if ( lWillBeGraphicMode && ! tinyfd_forceConsole )
          {
  #if 0
                  lIntValue = tinyfd_messageBox("Hello World", "\
  graphic dialogs [Yes]\n\
  console mode [No]\n\
  ```

  Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

  **Call shape [`tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L13924):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_notifyPopup(input_aTitle input_aMessage input_aIconType)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3229) · [tinyfiledialogs.c:5819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-5819)

  Source: [tinyfiledialogs.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L134) · [hello.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_e012504a5eed87b3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L13988)

  windows only - utf-16 version

  **Upstream usage excerpt:**

  ```c
  mbstowcs(lWcharBuff, tinyfd_needs + 78, strlen(tinyfd_needs + 78) + 1);
  wcscat(lBuffer, lWcharBuff);

  tinyfd_messageBoxW(L"hello", lBuffer, L"ok", L"info", 0);

  tinyfd_notifyPopupW(L"the title", L"the message\n\tfrom outer-space", L"info");

  lPassword = tinyfd_inputBoxW(
          L"a password box", L"your password will be revealed later", NULL);

  if (!lPassword) return 1;

  lTheSaveFileName = tinyfd_saveFileDialogW(
  ```

  The example uses Win32 system dialogs. Example license — Zlib.

  **Call shape [`tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L13988):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_notifyPopupW(input_aTitle input_aMessage input_aIconType)
  ```

  **C implementation:** [tinyfiledialogs.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1545)

  Source: [tinyfiledialogs.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L192) · [tinyfiledialogs.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_d760b37f9c1e3d0a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L14093)

  returns NULL on cancel

  **Upstream usage excerpt:**

  ```c
          return 1 ;
  }
  fputs(lPassword, lIn);
  fclose(lIn);

  lTheOpenFileName = tinyfd_openFileDialog(
          "let us read the password back",
          "../",
          2,
          lFilterPatterns,
          "text files",
          1);

  ```

  Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

  **Call shape [`tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L14093):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_openFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3457) · [tinyfiledialogs.c:7146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-7146)

  Source: [tinyfiledialogs.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L160) · [tinyfiledialogs.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_41c6386fe1198ce8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14175)

  windows only - utf-16 version

  **Upstream usage excerpt:**

  ```c
          return 1 ;
  }
  fputws(lPassword, lIn);
  fclose(lIn);

  lTheOpenFileName = tinyfd_openFileDialogW(
          L"let us read the password back",
          L"",
          2,
          lFilterPatterns,
          NULL,
          0);

  ```

  The example uses Win32 system dialogs. Example license — Zlib.

  **Call shape [`tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14175):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_openFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
  ```

  **C implementation:** [tinyfiledialogs.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1986)

  Source: [tinyfiledialogs.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L222) · [tinyfiledialogs.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_333133fe17df35b0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L14067)

  returns NULL on cancel

  **Upstream usage excerpt:**

  ```c

  if (!lPassword) return 1;

  tinyfd_messageBox("your password as read", lPassword, "ok", "info", 1);

  lTheSaveFileName = tinyfd_saveFileDialog(
          "let us save this password",
          "./passwordFile.txt",
          2,
          lFilterPatterns,
          NULL);

  if (! lTheSaveFileName)
  ```

  Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

  **Call shape [`tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L14067):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_saveFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3387) · [tinyfiledialogs.c:6672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-6672)

  Source: [tinyfiledialogs.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L152) · [tinyfiledialogs.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_e20e409a0e200ba2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14198)

  windows only - utf-16 version

  **Upstream usage excerpt:**

  ```c
  lPassword = tinyfd_inputBoxW(
          L"a password box", L"your password will be revealed later", NULL);

  if (!lPassword) return 1;

  lTheSaveFileName = tinyfd_saveFileDialogW(
          L"let us save this password",
          L"passwordFile.txt",
          2,
          lFilterPatterns,
          NULL);

  if (! lTheSaveFileName)
  ```

  The example uses Win32 system dialogs. Example license — Zlib.

  **Call shape [`tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14198):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_saveFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
  ```

  **C implementation:** [tinyfiledialogs.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1884)

  Source: [tinyfiledialogs.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L213) · [tinyfiledialogs.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_29af67c2bc7f1e25).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L13893)

  returns NULL on cancel

  **Upstream usage excerpt:**

  ```c
  fgets(lBuffer, sizeof(lBuffer), lIn);
  fclose(lIn);

  tinyfd_messageBox("your password as it was saved", lBuffer, "ok", "info", 1);

  lTheSelectFolderName = tinyfd_selectFolderDialog(
          "let us just select a directory", "../../");

  if (!lTheSelectFolderName)
  {
          tinyfd_messageBox(
                  "Error",
                  "Select folder name is NULL",
  ```

  Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

  **Call shape [`tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L13893):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_selectFolderDialog(input_aTitle input_aDefaultPath)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3522) · [tinyfiledialogs.c:7736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-7736)

  Source: [tinyfiledialogs.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L170) · [tinyfiledialogs.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_b64f9f1d81d3e561).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13957)

  windows only - utf-16 version

  **Upstream usage excerpt:**

  ```c
  fclose(lIn);

  tinyfd_messageBoxW(L"your password is",
                  lBuffer, L"ok", L"info", 1);

  lTheSelectFolderName = tinyfd_selectFolderDialogW(
          L"let us just select a directory", L"C:\\");

  if (!lTheSelectFolderName)
  {
          tinyfd_messageBoxW(
                  L"Error",
                  L"Select folder name is NULL",
  ```

  The example uses Win32 system dialogs. Example license — Zlib.

  **Call shape [`tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13957):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_selectFolderDialogW(input_aTitle input_aDefaultPath)
  ```

  **C implementation:** [tinyfiledialogs.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-2183)

  Source: [tinyfiledialogs.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L233) · [tinyfiledialogs.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_36a58701e7a7ff56).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L13997)

  **Call shape [`tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L13997):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf16to8(input_aUtf16string)
  ```

  **C implementation:** [tinyfiledialogs.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-712)

  Source: [tinyfiledialogs.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L84) · [tinyfiledialogs.c:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_9747372ede1a9e45).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L14002)

  **Call shape [`tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L14002):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf16toMbcs(input_aUtf16string)
  ```

  **C implementation:** [tinyfiledialogs.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-686)

  Source: [tinyfiledialogs.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L80) · [tinyfiledialogs.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L686)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_fc4e34a691923208).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L13943)

  **Upstream usage excerpt:**

  ```c
                  return 1 ;
          }

  #ifdef _WIN32
          if (tinyfd_winUtf8)
                  lIn = _wfopen(tinyfd_utf8to16(lTheSaveFileName), L"w"); /* the UTF-8 filename is converted to UTF-16 to open the file*/
          else
  #endif
          lIn = fopen(lTheSaveFileName, "w");

          if (!lIn)
          {
                  tinyfd_messageBox(
  ```

  Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

  **Call shape [`tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L13943):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf8to16(input_aUtf8string)
  ```

  **C implementation:** [tinyfiledialogs.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-662)

  Source: [tinyfiledialogs.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L83) · [hello.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_a20e1a759424b96a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13934)

  Here are some functions to help you convert between UTF-16 UTF-8 MBSC

  **Call shape [`tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13934):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf8toMbcs(input_aUtf8string)
  ```

  **C implementation:** [tinyfiledialogs.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-704)

  Source: [tinyfiledialogs.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L78) · [tinyfiledialogs.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_a2874539e7fd246d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

ACharVariableName or aIntVariableName names the tinyfiledialogs string or integer global to query.

- [`ui\tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L13851)

  ********** 3 funtions for C# (you don't need this in C or C++) :

  **Call shape [`tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L13851):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_getGlobalChar(input_aCharVariableName)
  ```

  <a id="worked-capi_2f500e747cc363d4"></a>
  **LMX example · `tinyfd_getGlobalChar`**

  Save the address returned by `tinyfd_getGlobalChar` and check it before accessing the data.

  ```lm2
  const_char_ptr: address ui\tinyfiledialogs\tinyfd_getGlobalChar(aCharVariableName)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [tinyfiledialogs.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-488)

  Source: [tinyfiledialogs.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L90) · [tinyfiledialogs.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_2f500e747cc363d4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13862)

  returns -1 on error

  **Call shape [`tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13862):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_getGlobalInt(input_aIntVariableName)
  ```

  **C implementation:** [tinyfiledialogs.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-498)

  Source: [tinyfiledialogs.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L92) · [tinyfiledialogs.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_5ac89950768b6cae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

  <a id="scenario-more_systems_tinyfd_console_settings"></a>
  **Temporarily select console dialog mode**

  Save tinyfd_forceConsole and enable console mode for a later dialog call. Access by name configures the library through its public functions.

  ```lm3
  include: "../bindings/ui.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsTinyfdConsoleSettings:
      return: int
      run:
          int: original ui\tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole")
          Standard\assert(original >= 0)
          Standard\assert(ui\tinyfiledialogs\tinyfd_setGlobalInt("tinyfd_forceConsole" 1) = 1)
          Standard\assert(ui\tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole") = 1)
          Standard\assert(ui\tinyfiledialogs\tinyfd_setGlobalInt("unknown_setting" 1) = -1)
          Standard\assert(ui\tinyfiledialogs\tinyfd_setGlobalInt("tinyfd_forceConsole" original) = original)
          Standard\assert(ui\tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole") = original)
          Standard\puts("dialog console preference set and restored")
          return: 0
  ```

  Reading returns the selected value 1. An unknown setting is rejected with −1, and the original setting is restored.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinyfd_console_settings.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinyfd_console_settings.lm3&lang=en&ref=main#line-1)

<a id="example-capi_5ac89950768b6cae"></a>
#### LMX example · `tinyfd_getGlobalInt`

Query a dialog setting named `lmx_unknown_option`. Supply its name as a C string.

```lm2
UnknownOption:
    const_char_ptr: name
    return: int
    run:
        int: option ui\tinyfiledialogs\tinyfd_getGlobalInt(name)
        return: option = -1
```

The library returns −1 for the unknown name, which distinguishes it from a setting with value 0.

[`tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_5ac89950768b6cae) · [Reference inputs](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L59)

**Practical examples**

- [Temporarily select console dialog mode](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#scenario-more_systems_tinyfd_console_settings)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

AIntVariableName names a tinyfiledialogs integer global; aValue is the new value.

- [`ui\tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L14107)

  returns -1 on error

  **Call shape [`tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L14107):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_setGlobalInt(input_aIntVariableName input_aValue)
  ```

  <a id="worked-capi_320c029b6afce95d"></a>
  **LMX example · `tinyfd_setGlobalInt`**

  Compare the result of `tinyfd_setGlobalInt` with a reference value `expected` of the same type.

  ```lm2
  int: observed ui\tinyfiledialogs\tinyfd_setGlobalInt(aIntVariableName aValue)
  int: matches observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [tinyfiledialogs.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-513)

  Source: [tinyfiledialogs.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L93) · [tinyfiledialogs.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_320c029b6afce95d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

<a id="purpose-clipboard"></a>
## Clipboard

Operations transfer data between the application and the system clipboard.

| Arguments | Purpose and use |
| --- | --- |
| `mime_type`, `size` | Mime_type selects the data format; GetClipboardData returns a buffer and writes its byte length through size. |
| `callback`, `cleanup`, `userdata` | Callback supplies data on request; cleanup releases application-owned resources; both receive userdata. |
| `num_mime_types`, `mime_types` | For SetClipboardData these are the input format list and element count. For GetClipboardMimeTypes, num_mime_types is the returned list’s output length. |
| `text` | The input text placed in the clipboard or primary selection. |

- [`ui\ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L11038)

  Clear the clipboard data.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L11038):**

  ```lm2
  ui\sdl\ClearClipboardData()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetClipboardData

  </details>

  **C implementation:** [SDL_clipboard.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-166)

  Source: [SDL_clipboard.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L257) · [SDL_clipboard.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fea59071df487bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ClearClipboardData](https://wiki.libsdl.org/SDL3/SDL_ClearClipboardData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10851)

  Get the data from the clipboard for a given mime type.

  **Result:** the retrieved data buffer or NULL on failure; call SDL_GetError()
  for more information. This should be freed with SDL_free() when it
  is no longer needed.

  **Call shape [`SDL_GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10851):**

  ```lm2
  ui\sdl\GetClipboardData(input_mime_type input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The size of text data does not include the terminator, but the text is
  guaranteed to be null-terminated.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasClipboardData
  sa: SDL_SetClipboardData

  </details>

  **C implementation:** [SDL_clipboard.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-196)

  Source: [SDL_clipboard.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L271) · [SDL_clipboard.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d4626bc4f00b44b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetClipboardData](https://wiki.libsdl.org/SDL3/SDL_GetClipboardData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L11244)

  Retrieve the list of mime types available in the clipboard.

  **Result:** a null-terminated array of strings with mime types, or NULL on
  failure; call SDL_GetError() for more information. This should be
  freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L11244):**

  ```lm2
  ui\sdl\GetClipboardMimeTypes(input_num_mime_types)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetClipboardData

  </details>

  **C implementation:** [SDL_clipboard.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-303)

  Source: [SDL_clipboard.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L308) · [SDL_clipboard.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0661b3006e44e296).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetClipboardMimeTypes](https://wiki.libsdl.org/SDL3/SDL_GetClipboardMimeTypes) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L11063)

  Get UTF-8 text from the clipboard.

  **Result:** the clipboard text on success or an empty string on failure; call
  SDL_GetError() for more information. This should be freed with
  SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L11063):**

  ```lm2
  ui\sdl\GetClipboardText()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns an empty string if there is not enough memory left
  for a copy of the clipboard's content.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasClipboardText
  sa: SDL_SetClipboardText

  </details>

  **C implementation:** [SDL_clipboard.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-372)

  Source: [SDL_clipboard.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L106) · [SDL_clipboard.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9544d9e73ce07f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetClipboardText](https://wiki.libsdl.org/SDL3/SDL_GetClipboardText) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L11071)

  Get UTF-8 text from the primary selection.

  **Result:** the primary selection text on success or an empty string on
  failure; call SDL_GetError() for more information. This should be
  freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L11071):**

  ```lm2
  ui\sdl\GetPrimarySelectionText()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns an empty string if there is not enough memory left
  for a copy of the primary selection's content.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasPrimarySelectionText
  sa: SDL_SetPrimarySelectionText

  </details>

  **C implementation:** [SDL_clipboard.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-449)

  Source: [SDL_clipboard.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L155) · [SDL_clipboard.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ab9496296345ea8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPrimarySelectionText](https://wiki.libsdl.org/SDL3/SDL_GetPrimarySelectionText) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10663)

  Query whether there is data in the clipboard for the provided mime type.

  **Result:** true if data exists in the clipboard for the provided mime type,
  false if it does not.

  **Call shape [`SDL_HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10663):**

  ```lm2
  ui\sdl\HasClipboardData(input_mime_type)
  ```

  <a id="worked-capi_e638e5dbaeef4456"></a>
  **LMX example · `SDL_HasClipboardData`**

  Record the answer from `HasClipboardData` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag ui\sdl\HasClipboardData(mime_type)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetClipboardData
  sa: SDL_GetClipboardData

  </details>

  **C implementation:** [SDL_clipboard.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-247)

  Source: [SDL_clipboard.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L292) · [SDL_clipboard.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e638e5dbaeef4456).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasClipboardData](https://wiki.libsdl.org/SDL3/SDL_HasClipboardData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L11045)

  Query whether the clipboard exists and contains a non-empty text string.

  **Result:** true if the clipboard has text, or false if it does not.

  **Call shape [`SDL_HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L11045):**

  ```lm2
  ui\sdl\HasClipboardText()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetClipboardText
  sa: SDL_SetClipboardText

  </details>

  **C implementation:** [SDL_clipboard.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-400)

  Source: [SDL_clipboard.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L125) · [SDL_clipboard.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8c0e017ed255deb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasClipboardText](https://wiki.libsdl.org/SDL3/SDL_HasClipboardText) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L11052)

  Query whether the primary selection exists and contains a non-empty text string.

  **Result:** true if the primary selection has text, or false if it does not.

  **Call shape [`SDL_HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L11052):**

  ```lm2
  ui\sdl\HasPrimarySelectionText()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPrimarySelectionText
  sa: SDL_SetPrimarySelectionText

  </details>

  **C implementation:** [SDL_clipboard.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-469)

  Source: [SDL_clipboard.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L174) · [SDL_clipboard.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b3ee6e4002f4dbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasPrimarySelectionText](https://wiki.libsdl.org/SDL3/SDL_HasPrimarySelectionText) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10725)

  Offer clipboard data to the OS.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10725):**

  ```lm2
  ui\sdl\SetClipboardData(input_callback input_cleanup input_userdata input_mime_types input_num_mime_types)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Tell the operating system that the application is offering clipboard data
  for each of the provided mime-types. Once another application requests the
  data the callback function will be called, allowing it to generate and
  respond with the data for the requested mime-type.

  The size of text data does not include any terminator, and the text does
  not need to be null-terminated (e.g., you can directly copy a portion of a
  document).

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ClearClipboardData
  sa: SDL_GetClipboardData
  sa: SDL_HasClipboardData

  </details>

  **C implementation:** [SDL_clipboard.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-96)

  Source: [SDL_clipboard.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L224) · [SDL_clipboard.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ada8f6ba9992000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetClipboardData](https://wiki.libsdl.org/SDL3/SDL_SetClipboardData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10674)

  Put UTF-8 text into the clipboard.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10674):**

  ```lm2
  ui\sdl\SetClipboardText(input_text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetClipboardText
  sa: SDL_HasClipboardText

  </details>

  **C implementation:** [SDL_clipboard.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-354)

  Source: [SDL_clipboard.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L90) · [SDL_clipboard.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_970dffee0f3123f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetClipboardText](https://wiki.libsdl.org/SDL3/SDL_SetClipboardText) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10681)

  Put UTF-8 text into the primary selection.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10681):**

  ```lm2
  ui\sdl\SetPrimarySelectionText(input_text)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Primary selection text

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPrimarySelectionText
  sa: SDL_HasPrimarySelectionText

  </details>

  **C implementation:** [SDL_clipboard.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-421)

  Source: [SDL_clipboard.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_clipboard.c#L419) · [SDL_clipboard.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a3eff3adfa3d1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetPrimarySelectionText](https://wiki.libsdl.org/SDL3/SDL_SetPrimarySelectionText) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-tray"></a>
## Notification area

An icon and menu connect the application with the desktop notification area.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `entry` | The system tray-menu entry to activate or remove. |
| `menu`, `pos`, `label`, `flags` | Menu is the new entry’s destination; pos is its insertion index, with -1 appending. Label is UTF-8 text or NULL for a separator; flags selects entry kind and state. |

- [`ui\ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11189)

  Simulate a click on a tray entry.

  **Call shape [`SDL_ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11189):**

  ```lm2
  ui\sdl\ClickTrayEntry(input_entry)
  ```

  <a id="worked-capi_230a5b09d3b76da9"></a>
  **LMX example · `SDL_ClickTrayEntry`**

  Count calls to `ClickTrayEntry` while processing the next item.

  ```lm2
  if: hasItem
      ui\sdl\ClickTrayEntry(entry)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-117) · [unix/SDL_tray.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-690) · [windows/SDL_tray.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-677)

  Source: [SDL_tray.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L443) · [SDL_tray.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_230a5b09d3b76da9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ClickTrayEntry](https://wiki.libsdl.org/SDL3/SDL_ClickTrayEntry) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L10952)

  Insert a tray entry at a given position.

  **Result:** the newly created entry, or NULL if pos is out of bounds.

  **Call shape [`SDL_InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L10952):**

  ```lm2
  ui\sdl\InsertTrayEntryAt(input_menu input_pos input_label input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If label is NULL, the entry will be a separator. Many functions won't work
  for an entry that is a separator.

  An entry does not need to be destroyed; it will be destroyed with the tray.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_TrayEntryFlags
  sa: SDL_GetTrayEntries
  sa: SDL_RemoveTrayEntry
  sa: SDL_GetTrayEntryParent

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-79) · [unix/SDL_tray.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-502) · [windows/SDL_tray.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-478)

  Source: [SDL_tray.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L284) · [SDL_tray.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_308f7972024f983d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_InsertTrayEntryAt](https://wiki.libsdl.org/SDL3/SDL_InsertTrayEntryAt) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11195)

  Removes a tray entry.

  **Call shape [`SDL_RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11195):**

  ```lm2
  ui\sdl\RemoveTrayEntry(input_entry)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTrayEntries
  sa: SDL_InsertTrayEntryAt

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-75) · [unix/SDL_tray.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-462) · [windows/SDL_tray.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-438)

  Source: [SDL_tray.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L269) · [SDL_tray.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa29e6af81bb8d3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RemoveTrayEntry](https://wiki.libsdl.org/SDL3/SDL_RemoveTrayEntry) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L11097)

  Update the trays.

  **Call shape [`SDL_UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L11097):**

  ```lm2
  ui\sdl\UpdateTrays()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is called automatically by the event loop and is only needed if you're
  using trays but aren't handling SDL events.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-28) · [unix/SDL_tray.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-235) · [windows/SDL_tray.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-221)

  Source: [SDL_tray.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L526) · [SDL_tray.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c1910ac07e6f653).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateTrays](https://wiki.libsdl.org/SDL3/SDL_UpdateTrays) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `icon`, `tooltip` | The image and tooltip for a new system-tray icon. |
| `tray`, `entry` | Tray owns the root menu; entry owns the new submenu. |

- [`ui\CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L10884)

  Create an icon to be placed in the operating system's tray, or equivalent.

  **Result:** The newly created system tray icon.

  **Call shape [`SDL_CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L10884):**

  ```lm2
  ui\sdl\CreateTray(input_icon input_tooltip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Many platforms advise not using a system tray unless persistence is a
  necessary feature. Avoid needlessly creating a tray icon, as the user may
  feel like it clutters their interface.

  Using tray icons require the video subsystem.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateTrayMenu
  sa: SDL_GetTrayMenu
  sa: SDL_DestroyTray

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-32) · [unix/SDL_tray.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-242) · [windows/SDL_tray.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-270)

  Source: [SDL_tray.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L99) · [SDL_tray.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a15d25fef74406e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateTray](https://wiki.libsdl.org/SDL3/SDL_CreateTray) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L11109)

  Create a menu for a system tray.

  **Result:** the newly created menu.

  **Call shape [`SDL_CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L11109):**

  ```lm2
  ui\sdl\CreateTrayMenu(input_tray)
  ```

  <a id="worked-capi_edf31518af32e891"></a>
  **LMX example · `SDL_CreateTrayMenu`**

  Save the address returned by `CreateTrayMenu` and check it before accessing the data.

  ```lm2
  @ui\sdl\SDL_TrayMenu: address ui\sdl\CreateTrayMenu(tray)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  This should be called at most once per tray icon.

  This function does the same thing as SDL_CreateTraySubmenu(), except that
  it takes a SDL_Tray instead of a SDL_TrayEntry.

  A menu does not need to be destroyed; it will be destroyed with the tray.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateTray
  sa: SDL_GetTrayMenu
  sa: SDL_GetTrayMenuParentTray

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-46) · [unix/SDL_tray.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-359) · [windows/SDL_tray.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-370)

  Source: [SDL_tray.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L153) · [SDL_tray.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edf31518af32e891).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateTrayMenu](https://wiki.libsdl.org/SDL3/SDL_CreateTrayMenu) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11166)

  Create a submenu for a system tray entry.

  **Result:** the newly created menu.

  **Call shape [`SDL_CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11166):**

  ```lm2
  ui\sdl\CreateTraySubmenu(input_entry)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called at most once per tray entry.

  This function does the same thing as SDL_CreateTrayMenu, except that it
  takes a SDL_TrayEntry instead of a SDL_Tray.

  A menu does not need to be destroyed; it will be destroyed with the tray.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_InsertTrayEntryAt
  sa: SDL_GetTraySubmenu
  sa: SDL_GetTrayMenuParentEntry

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-58) · [unix/SDL_tray.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-398) · [windows/SDL_tray.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-400)

  Source: [SDL_tray.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L177) · [SDL_tray.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a61631a186ff30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateTraySubmenu](https://wiki.libsdl.org/SDL3/SDL_CreateTraySubmenu) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Tray is the system-tray icon; DestroyTray releases it together with its menus and entries.

- [`ui\DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L11125)

  Destroys a tray object.

  **Call shape [`SDL_DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L11125):**

  ```lm2
  ui\sdl\DestroyTray(input_tray)
  ```

  <a id="worked-capi_3799887095b125bf"></a>
  **LMX example · `SDL_DestroyTray`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      ui\sdl\DestroyTray(tray)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `DestroyTray`.

  <details>
  <summary>Details from the library documentation</summary>

  This also destroys all associated menus and entries.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateTray

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-139) · [unix/SDL_tray.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-730) · [windows/SDL_tray.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-722)

  Source: [SDL_tray.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L455) · [SDL_tray.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3799887095b125bf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyTray](https://wiki.libsdl.org/SDL3/SDL_DestroyTray) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `menu`, `entry`, `tray` | The object whose label, state, parent or nested menu is queried. |
| `count` | The output entry count of the array returned by GetTrayEntries. |

- [`ui\GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L10967)

  Returns a list of entries in the menu, in order.

  **Result:** a NULL-terminated list of entries within the given menu. The
  pointer becomes invalid when any function that inserts or deletes
  entries in the menu is called.

  **Call shape [`SDL_GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L10967):**

  ```lm2
  ui\sdl\GetTrayEntries(input_menu input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RemoveTrayEntry
  sa: SDL_InsertTrayEntryAt

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-69) · [unix/SDL_tray.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-449) · [windows/SDL_tray.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-425)

  Source: [SDL_tray.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L249) · [SDL_tray.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52d5000c1990d9ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayEntries](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntries) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L11148)

  Gets whether or not an entry is checked.

  **Result:** true if the entry is checked; false otherwise.

  **Call shape [`SDL_GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L11148):**

  ```lm2
  ui\sdl\GetTrayEntryChecked(input_entry)
  ```

  <a id="worked-capi_0a2d477ff57362d6"></a>
  **LMX example · `SDL_GetTrayEntryChecked`**

  Record the answer from `GetTrayEntryChecked` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag ui\sdl\GetTrayEntryChecked(entry)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  The entry must have been created with the SDL_TRAYENTRY_CHECKBOX flag.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTrayEntries
  sa: SDL_InsertTrayEntryAt
  sa: SDL_SetTrayEntryChecked

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-99) · [unix/SDL_tray.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-633) · [windows/SDL_tray.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-628)

  Source: [SDL_tray.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L372) · [SDL_tray.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a2d477ff57362d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayEntryChecked](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryChecked) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L11155)

  Gets whether or not an entry is enabled.

  **Result:** true if the entry is enabled; false otherwise.

  **Call shape [`SDL_GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L11155):**

  ```lm2
  ui\sdl\GetTrayEntryEnabled(input_entry)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTrayEntries
  sa: SDL_InsertTrayEntryAt
  sa: SDL_SetTrayEntryEnabled

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-108) · [unix/SDL_tray.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-663) · [windows/SDL_tray.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-652)

  Source: [SDL_tray.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L408) · [SDL_tray.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40961cf49c36b7c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayEntryEnabled](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L11137)

  Gets the label of an entry.

  **Result:** the label of the entry in UTF-8 encoding.

  **Call shape [`SDL_GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L11137):**

  ```lm2
  ui\sdl\GetTrayEntryLabel(input_entry)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the returned value is NULL, the entry is a separator.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTrayEntries
  sa: SDL_InsertTrayEntryAt
  sa: SDL_SetTrayEntryLabel

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-89) · [unix/SDL_tray.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-600) · [windows/SDL_tray.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-609)

  Source: [SDL_tray.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L334) · [SDL_tray.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dca80692455025f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayEntryLabel](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryLabel) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L11173)

  Gets the menu containing a certain tray entry.

  **Result:** the parent menu.

  **Call shape [`SDL_GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L11173):**

  ```lm2
  ui\sdl\GetTrayEntryParent(input_entry)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_InsertTrayEntryAt

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-121) · [unix/SDL_tray.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-705) · [windows/SDL_tray.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-692)

  Source: [SDL_tray.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L471) · [SDL_tray.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17ab70f30e0d21c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayEntryParent](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryParent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L11116)

  Gets a previously created tray menu.

  **Result:** the newly created menu.

  **Call shape [`SDL_GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L11116):**

  ```lm2
  ui\sdl\GetTrayMenu(input_tray)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You should have called SDL_CreateTrayMenu() on the tray object. This
  function allows you to fetch it again later.

  This function does the same thing as SDL_GetTraySubmenu(), except that it
  takes a SDL_Tray instead of a SDL_TrayEntry.

  A menu does not need to be destroyed; it will be destroyed with the tray.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateTray
  sa: SDL_CreateTrayMenu

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-52) · [unix/SDL_tray.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-388) · [windows/SDL_tray.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-390)

  Source: [SDL_tray.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L201) · [SDL_tray.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb0e8ad859b8d7cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayMenu](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenu) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L11218)

  Gets the entry for which the menu is a submenu, if the current menu is a submenu.

  **Result:** the parent entry, or NULL if this menu is not a submenu.

  **Call shape [`SDL_GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L11218):**

  ```lm2
  ui\sdl\GetTrayMenuParentEntry(input_menu)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Either this function or SDL_GetTrayMenuParentTray() will return non-NULL
  for any given menu.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateTraySubmenu
  sa: SDL_GetTrayMenuParentTray

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-127) · [unix/SDL_tray.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-715) · [windows/SDL_tray.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-702)

  Source: [SDL_tray.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L486) · [SDL_tray.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ec22f6f28c236c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayMenuParentEntry](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenuParentEntry) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L11207)

  Gets the tray for which this menu is the first-level menu, if the current menu isn't a submenu.

  **Result:** the parent tray, or NULL if this menu is a submenu.

  **Call shape [`SDL_GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L11207):**

  ```lm2
  ui\sdl\GetTrayMenuParentTray(input_menu)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Either this function or SDL_GetTrayMenuParentEntry() will return non-NULL
  for any given menu.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateTrayMenu
  sa: SDL_GetTrayMenuParentEntry

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-133) · [unix/SDL_tray.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-720) · [windows/SDL_tray.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-712)

  Source: [SDL_tray.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L506) · [SDL_tray.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b669bef41cb8cf07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayMenuParentTray](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenuParentTray) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11180)

  Gets a previously created tray entry submenu.

  **Result:** the newly created menu.

  **Call shape [`SDL_GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11180):**

  ```lm2
  ui\sdl\GetTraySubmenu(input_entry)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You should have called SDL_CreateTraySubmenu() on the entry object. This
  function allows you to fetch it again later.

  This function does the same thing as SDL_GetTrayMenu(), except that it
  takes a SDL_TrayEntry instead of a SDL_Tray.

  A menu does not need to be destroyed; it will be destroyed with the tray.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_InsertTrayEntryAt
  sa: SDL_CreateTraySubmenu

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-64) · [unix/SDL_tray.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-439) · [windows/SDL_tray.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-415)

  Source: [SDL_tray.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L225) · [SDL_tray.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7490c721bb8c01b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTraySubmenu](https://wiki.libsdl.org/SDL3/SDL_GetTraySubmenu) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `entry`, `checked`, `enabled`, `label` | Entry is a tray-menu entry; setters assign its checked state, enabled state or label. |
| `callback`, `userdata` | The entry-activation handler and data passed to it. |
| `tray`, `icon`, `tooltip` | Tray is the icon to modify; icon replaces its image and tooltip its hint text. |

- [`ui\SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L10898)

  Sets a callback to be invoked when the entry is selected.

  **Call shape [`SDL_SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L10898):**

  ```lm2
  ui\sdl\SetTrayEntryCallback(input_entry input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTrayEntries
  sa: SDL_InsertTrayEntryAt

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-113) · [unix/SDL_tray.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-680) · [windows/SDL_tray.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-667)

  Source: [SDL_tray.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L425) · [SDL_tray.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d14e02d37a6d4bb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayEntryCallback](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryCallback) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10922)

  Sets whether or not an entry is checked.

  **Call shape [`SDL_SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10922):**

  ```lm2
  ui\sdl\SetTrayEntryChecked(input_entry input_checked)
  ```

  <a id="worked-capi_389d3166311dabee"></a>
  **LMX example · `SDL_SetTrayEntryChecked`**

  Call `SetTrayEntryChecked` only after a settings change.

  ```lm2
  if: settingsChanged
      ui\sdl\SetTrayEntryChecked(entry checked)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  The entry must have been created with the SDL_TRAYENTRY_CHECKBOX flag.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTrayEntries
  sa: SDL_InsertTrayEntryAt
  sa: SDL_GetTrayEntryChecked

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-95) · [unix/SDL_tray.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-618) · [windows/SDL_tray.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-619)

  Source: [SDL_tray.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L353) · [SDL_tray.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_389d3166311dabee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayEntryChecked](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryChecked) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10933)

  Sets whether or not an entry is enabled.

  **Call shape [`SDL_SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10933):**

  ```lm2
  ui\sdl\SetTrayEntryEnabled(input_entry input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTrayEntries
  sa: SDL_InsertTrayEntryAt
  sa: SDL_GetTrayEntryEnabled

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-104) · [unix/SDL_tray.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-650) · [windows/SDL_tray.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-643)

  Source: [SDL_tray.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L391) · [SDL_tray.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f4937470efccb31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayEntryEnabled](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10910)

  Sets the label of an entry.

  **Call shape [`SDL_SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10910):**

  ```lm2
  ui\sdl\SetTrayEntryLabel(input_entry input_label)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  An entry cannot change between a separator and an ordinary entry; that is,
  it is not possible to set a non-NULL label on an entry that has a NULL
  label (separators), or to set a NULL label to an entry that has a non-NULL
  label. The function will silently fail if that happens.

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTrayEntries
  sa: SDL_InsertTrayEntryAt
  sa: SDL_GetTrayEntryLabel

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-85) · [unix/SDL_tray.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-587) · [windows/SDL_tray.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-581)

  Source: [SDL_tray.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L312) · [SDL_tray.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee54994fe95c8c01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayEntryLabel](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryLabel) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L10991)

  Updates the system tray icon's icon.

  **Call shape [`SDL_SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L10991):**

  ```lm2
  ui\sdl\SetTrayIcon(input_tray input_icon)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateTray

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-38) · [unix/SDL_tray.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-330) · [windows/SDL_tray.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-327)

  Source: [SDL_tray.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L123) · [SDL_tray.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_18d42047e0c17b7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayIcon](https://wiki.libsdl.org/SDL3/SDL_SetTrayIcon) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L10979)

  Updates the system tray icon's tooltip.

  **Call shape [`SDL_SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L10979):**

  ```lm2
  ui\sdl\SetTrayTooltip(input_tray input_tooltip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should be called on the thread that created the
  tray.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateTray

  </details>

  **C implementation — source variants:** [dummy/SDL_tray.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=en#line-42) · [unix/SDL_tray.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=en#line-354) · [windows/SDL_tray.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=en#line-353)

  Source: [SDL_tray.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L138) · [SDL_tray.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80281af0ef82c1a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayTooltip](https://wiki.libsdl.org/SDL3/SDL_SetTrayTooltip) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md)
