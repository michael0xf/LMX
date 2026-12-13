# User interfaces

User interfaces — the microui, Nuklear, SDL 3 and tinyfiledialogs libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

An interface combines windows, layout and widgets. Each frame receives input, builds the needed widgets and produces drawing commands; dialogs and clipboard operations connect it to the user’s environment.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| tinyfiledialogs | [Help](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L13656) | System dialogs for messages and file, folder and color selection. |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_microui.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nuklear.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L916) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L10316) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`ui\GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11074)

  Get the current assertion handler.

  **Result:** the SDL_AssertionHandler that is called when an assert triggers.

  **Call shape [`SDL_GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11074):**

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

  Source: [SDL_assert.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-627) · [LMX adapter: ui.lm2:11066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11066) · [SDL_assert.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-650) · [LMX adapter: ui.lm2:11066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11066)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73664eb88905c6fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_GetAssertionHandler) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10926)

  Get a list of all assertion failures.

  **Result:** a list of all failed assertions or NULL if the list is empty. This
  memory should not be modified or freed by the application. This
  pointer remains valid until the next call to SDL_Quit() or
  SDL_ResetAssertionReport().

  **Call shape [`SDL_GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10926):**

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

  Source: [SDL_assert.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-652) · [LMX adapter: ui.lm2:10917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10917) · [SDL_assert.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-684) · [LMX adapter: ui.lm2:10917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10917)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_544d63b3f2934987).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAssertionReport](https://wiki.libsdl.org/SDL3/SDL_GetAssertionReport) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10860)

  Get the default assertion handler.

  **Result:** the default SDL_AssertionHandler that is called when an assert
  triggers.

  **Call shape [`SDL_GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10860):**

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

  Source: [SDL_assert.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-608) · [LMX adapter: ui.lm2:10853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10853) · [SDL_assert.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-625) · [LMX adapter: ui.lm2:10853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10853)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ccf9af9e3080c93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDefaultAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_GetDefaultAssertionHandler) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L10871)

  Get the name of the platform.

  **Result:** the name of the platform. If the correct platform name is not
  available, returns a string beginning with the text "Unknown".

  **Call shape [`SDL_GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L10871):**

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

  Source: [SDL.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=en#line-760) · [SDL_platform.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_platform.h&lang=en#line-40) · [LMX adapter: ui.lm2:10863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10863)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3160bae6e7be0a26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPlatform](https://wiki.libsdl.org/SDL3/SDL_GetPlatform) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L214)

  **Call shape [`mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L214):**

  ```lm2
  ui\microui\mu_get_id(input_ctx input_data input_size)
  ```

  **C implementation:** [microui.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-230)

  Source: [microui.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-224) · [LMX adapter: ui.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-205) · [microui.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-224) · [LMX adapter: ui.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_e77b5d299ed23b20).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:224 (microui: mu_get_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-224) · [LMX adapter: ui.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-205)

- [`ui\mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L563)

  **Call shape [`mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L563):**

  ```lm2
  ui\microui\mu_pool_get(input_ctx input_items input_len input_id)
  ```

  **C implementation:** [microui.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-361)

  Source: [microui.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-236) · [LMX adapter: ui.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-552) · [microui.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-236) · [LMX adapter: ui.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-552)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_8ba51ec2cbb04ab7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:236 (microui: mu_pool_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-236) · [LMX adapter: ui.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-552)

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

- [`ui\OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L10535)

  Open a URL/URI in the browser or other appropriate external application.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L10535):**

  ```lm2
  ui\sdl\OpenURL(input_url)
  ```

  <a id="worked-capi_b3a20e04451eefcd"></a>
  **LMX example · `SDL_OpenURL`**

  Record the answer from `OpenURL` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\sdl\OpenURL(url)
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

  Source: [SDL_misc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_misc.h&lang=en#line-41) · [LMX adapter: ui.lm2:10528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10528) · [SDL_misc.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_misc.h&lang=en#line-72) · [LMX adapter: ui.lm2:10528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10528)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3a20e04451eefcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenURL](https://wiki.libsdl.org/SDL3/SDL_OpenURL) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L10712)

  Never call this directly.

  **Result:** assert state.

  **Call shape [`SDL_ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L10712):**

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

  Source: [SDL_assert.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-348) · [LMX adapter: ui.lm2:10699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10699) · [SDL_assert.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-363) · [LMX adapter: ui.lm2:10699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10699)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c59cc7769ad5c05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReportAssertion](https://wiki.libsdl.org/SDL3/SDL_ReportAssertion) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L625)

  **Call shape [`mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L625):**

  ```lm2
  ui\microui\mu_next_command(input_ctx input_cmd)
  ```

  **C implementation:** [microui.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-437)

  Source: [microui.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-248) · [LMX adapter: ui.lm2:618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-618) · [microui.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-248) · [LMX adapter: ui.lm2:618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-618)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_9f68b93aeeb0db4e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:248 (microui: mu_next_command)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-248) · [LMX adapter: ui.lm2:618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-618)

- [`ui\mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L547)

  **Call shape [`mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L547):**

  ```lm2
  ui\microui\mu_pool_update(input_ctx input_items input_idx)
  ```

  **C implementation:** [microui.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-371)

  Source: [microui.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-237) · [LMX adapter: ui.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-539) · [microui.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-237) · [LMX adapter: ui.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-539)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_0345c61b95e44f04).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:237 (microui: mu_pool_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-237) · [LMX adapter: ui.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-539)

- [`ui\mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L807)

  **Call shape [`mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L807):**

  ```lm2
  ui\microui\mu_pop_id(input_ctx)
  ```

  **C implementation:** [microui.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-244)

  Source: [microui.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-226) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_2b3284adfe27f1ea).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:226 (microui: mu_pop_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-226) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

- [`ui\mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L294)

  ============================================================================ * commandlist *============================================================================

  **Call shape [`mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L294):**

  ```lm2
  ui\microui\mu_push_command(input_ctx input_type input_size)
  ```

  **C implementation:** [microui.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-427)

  Source: [microui.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-423) · [microui.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-247) · [LMX adapter: ui.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_07cc2a8d0a5d8757).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:247 (microui: mu_push_command)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-247) · [LMX adapter: ui.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-283)

- [`ui\mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L226)

  **Call shape [`mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L226):**

  ```lm2
  ui\microui\mu_push_id(input_ctx input_data input_size)
  ```

  **C implementation:** [microui.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-239)

  Source: [microui.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-225) · [LMX adapter: ui.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-218) · [microui.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-225) · [LMX adapter: ui.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-218)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_7665d6b05cc96eb8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:225 (microui: mu_push_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-225) · [LMX adapter: ui.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-218)

- [`ui\mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L34)

  **Call shape [`mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L34):**

  ```lm2
  ui\microui\mu_vec2(input_x input_y)
  ```

  **C implementation:** [microui.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-76)

  Source: [microui.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-216) · [LMX adapter: ui.lm2:27](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-27) · [microui.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-216) · [LMX adapter: ui.lm2:27](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-27)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_1b7eb576f0330764).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:216 (microui: mu_vec2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-216) · [LMX adapter: ui.lm2:27](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-27)

- [`ui\nk__next`](../../docs/core_catalog/bindings/ui.lm2#L6091)

  Returns draw command pointer pointing to the next command inside the draw command list

  **Result:** draw command pointer pointing to the next command inside the draw command list

  **Call shape [`nk__next`](../../docs/core_catalog/bindings/ui.lm2#L6091):**

  ```lm2
  ui\nuklear\nk__next(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  const struct nk_command* nk__next(struct nk_context*, const struct nk_command*);
  ```

  </details>

  **Implementation in header:** [nuklear.h:19924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19924) · [LMX adapter: ui.lm2:6080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6080)

  Source: [nuklear.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1241) · [LMX adapter: ui.lm2:6080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6080) · [nuklear.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1254) · [LMX adapter: ui.lm2:6080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6080)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e1d2945d4acfb543).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1254 (nuklear: nk__next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1254) · [LMX adapter: ui.lm2:6080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6080)

- [`ui\nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L8472)

  **Call shape [`nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L8472):**

  ```lm2
  ui\nuklear\nk_buffer_clear(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8792) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467)

  Source: [nuklear.h:4466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4466) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4445) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e76474596bd4cfc3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4466 (nuklear: nk_buffer_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4466) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467)

- [`ui\nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L7501)

  **Call shape [`nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L7501):**

  ```lm2
  ui\nuklear\nk_buffer_info(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8812) · [LMX adapter: ui.lm2:7494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7494)

  Source: [nuklear.h:4462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4462) · [LMX adapter: ui.lm2:7494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7494) · [nuklear.h:4462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4462) · [LMX adapter: ui.lm2:7494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7494)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_99edc7a4026c9623).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4462 (nuklear: nk_buffer_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4462) · [LMX adapter: ui.lm2:7494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7494)

- [`ui\nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2706)

  **Call shape [`nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2706):**

  ```lm2
  ui\nuklear\nk_buffer_mark(input_arg1 input_type)
  ```

  **Implementation in header:** [nuklear.h:8761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8761) · [LMX adapter: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2699)

  Source: [nuklear.h:4464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4464) · [LMX adapter: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2699) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4445) · [LMX adapter: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2699)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_89300d788921dd2e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4464 (nuklear: nk_buffer_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4464) · [LMX adapter: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2699)

- [`ui\nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L8463)

  **Call shape [`nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L8463):**

  ```lm2
  ui\nuklear\nk_buffer_memory(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8824) · [LMX adapter: ui.lm2:8457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8457)

  Source: [nuklear.h:4468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4468) · [LMX adapter: ui.lm2:8457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8457) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4445) · [LMX adapter: ui.lm2:8457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_13e4844b579162fe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4468 (nuklear: nk_buffer_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4468) · [LMX adapter: ui.lm2:8457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8457)

- [`ui\nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L8165)

  **Call shape [`nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L8165):**

  ```lm2
  ui\nuklear\nk_buffer_memory_const(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8831) · [LMX adapter: ui.lm2:8159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8159)

  Source: [nuklear.h:4469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4469) · [LMX adapter: ui.lm2:8159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8159) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4445) · [LMX adapter: ui.lm2:8159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8159)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_64ee602cbaa3f5d6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4469 (nuklear: nk_buffer_memory_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4469) · [LMX adapter: ui.lm2:8159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8159)

- [`ui\nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2731)

  **Call shape [`nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2731):**

  ```lm2
  ui\nuklear\nk_buffer_push(input_arg1 input_type input_memory input_size input_align)
  ```

  **Implementation in header:** [nuklear.h:8753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8753) · [LMX adapter: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2718)

  Source: [nuklear.h:4463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4463) · [LMX adapter: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2718) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4445) · [LMX adapter: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2718)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fea6a344238ea4a7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4463 (nuklear: nk_buffer_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4463) · [LMX adapter: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2718)

- [`ui\nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L8175)

  **Call shape [`nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L8175):**

  ```lm2
  ui\nuklear\nk_buffer_total(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8838) · [LMX adapter: ui.lm2:8169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8169)

  Source: [nuklear.h:4470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4470) · [LMX adapter: ui.lm2:8169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8169) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4445) · [LMX adapter: ui.lm2:8169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8169)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e0d237b60e208c44).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4470 (nuklear: nk_buffer_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4470) · [LMX adapter: ui.lm2:8169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8169)

- [`ui\nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L8558)

  Resets the context state at the end of the frame.

  **Call shape [`nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L8558):**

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

  **Implementation in header:** [nuklear.h:19702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19702) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-667) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [nuklear.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-680) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_51d1989995c3a660).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:680 (nuklear: nk_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-680) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L6450)

  Converts all internal draw commands into vertex draw commands and fills three buffers with vertices, vertex draw commands and vertex indices.

  **Result:** one of enum nk_convert_result error codes

  Parameter                       | Description
  --------------------------------|-----------------------------------------------------------
  NK_CONVERT_SUCCESS              | Signals a successful draw command to vertex buffer conversion
  NK_CONVERT_INVALID_PARAM        | An invalid argument was passed in the function call
  NK_CONVERT_COMMAND_BUFFER_FULL  | The provided buffer for storing draw commands is full or failed to allocate more memory
  NK_CONVERT_VERTEX_BUFFER_FULL   | The provided buffer for storing vertices is full or failed to allocate more memory
  NK_CONVERT_ELEMENT_BUFFER_FULL  | The provided buffer for storing indices is full or failed to allocate more memory

  **Call shape [`nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L6450):**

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

  **Implementation in header:** [nuklear.h:11031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-11031) · [LMX adapter: ui.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6423)

  Source: [nuklear.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1270) · [LMX adapter: ui.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6423) · [nuklear.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1299) · [LMX adapter: ui.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6423)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1b1696673d6f64fd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1299 (nuklear: nk_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1299) · [LMX adapter: ui.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6423)

- [`ui\nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1426)

  **Call shape [`nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1426):**

  ```lm2
  ui\nuklear\nk_handle_id(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:24625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24625) · [LMX adapter: ui.lm2:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1421)

  Source: [nuklear.h:4022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4022) · [LMX adapter: ui.lm2:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1421) · [nuklear.h:4022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4022) · [LMX adapter: ui.lm2:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1421)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ac516eef22e79533).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4022 (nuklear: nk_handle_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4022) · [LMX adapter: ui.lm2:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1421)

- [`ui\nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8108)

  **Call shape [`nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8108):**

  ```lm2
  ui\nuklear\nk_handle_ptr(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:24618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24618) · [LMX adapter: ui.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8103)

  Source: [nuklear.h:4021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4021) · [LMX adapter: ui.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8103) · [nuklear.h:4021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4021) · [LMX adapter: ui.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8103)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e63e7ddb46512735).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4021 (nuklear: nk_handle_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4021) · [LMX adapter: ui.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8103)

- [`ui\nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L1653)

  **Call shape [`nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L1653):**

  ```lm2
  ui\nuklear\nk_murmur_hash(input_key input_len input_seed)
  ```

  **Implementation in header:** [nuklear.h:7788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7788) · [LMX adapter: ui.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1644)

  Source: [nuklear.h:4047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4047) · [LMX adapter: ui.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1644) · [nuklear.h:4047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4047) · [LMX adapter: ui.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1644)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ab616455116cd9c1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4047 (nuklear: nk_murmur_hash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4047) · [LMX adapter: ui.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1644)

- [`ui\nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1401)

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

  **Call shape [`nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1401):**

  ```lm2
  ui\nuklear\nk_vec2(input_x input_y)
  ```

  **Implementation in header:** [nuklear.h:6792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6792) · [LMX adapter: ui.lm2:1394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1394)

  Source: [nuklear.h:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4050) · [LMX adapter: ui.lm2:1394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1394) · [canvas.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b428487a7d4e1d0f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4050 (nuklear: nk_vec2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4050) · [LMX adapter: ui.lm2:1394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1394)

- [`ui\nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L1502)

  **Call shape [`nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L1502):**

  ```lm2
  ui\nuklear\nk_vec2i(input_x input_y)
  ```

  **Implementation in header:** [nuklear.h:6799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6799) · [LMX adapter: ui.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1495)

  Source: [nuklear.h:4051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4051) · [LMX adapter: ui.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1495) · [nuklear.h:4051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4051) · [LMX adapter: ui.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1495)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_26d1a063be19cc6d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4051 (nuklear: nk_vec2i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4051) · [LMX adapter: ui.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1495)

- [`ui\nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L1080)

  **Call shape [`nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L1080):**

  ```lm2
  ui\nuklear\nk_vec2iv(input_xy)
  ```

  **Implementation in header:** [nuklear.h:6812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6812) · [LMX adapter: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1075)

  Source: [nuklear.h:4053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4053) · [LMX adapter: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1075) · [nuklear.h:4053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4053) · [LMX adapter: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1075)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fa456cd26b908126).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4053 (nuklear: nk_vec2iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4053) · [LMX adapter: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1075)

- [`ui\nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L1025)

  **Call shape [`nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L1025):**

  ```lm2
  ui\nuklear\nk_vec2v(input_xy)
  ```

  **Implementation in header:** [nuklear.h:6807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6807) · [LMX adapter: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1020)

  Source: [nuklear.h:4052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4052) · [LMX adapter: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1020) · [nuklear.h:4052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4052) · [LMX adapter: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1020)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_90960ed95cbdea23).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4052 (nuklear: nk_vec2v)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4052) · [LMX adapter: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1020)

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

- [`ui\ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10934)

  Clear the list of all assertion failures.

  **Call shape [`SDL_ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10934):**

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

  Source: [SDL_assert.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-686) · [LMX adapter: ui.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10929) · [SDL_assert.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-702) · [LMX adapter: ui.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10929)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86308883e385fc95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ResetAssertionReport](https://wiki.libsdl.org/SDL3/SDL_ResetAssertionReport) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_init`](../../docs/core_catalog/bindings/ui.lm2#L787)

  **Call shape [`mu_init`](../../docs/core_catalog/bindings/ui.lm2#L787):**

  ```lm2
  ui\microui\mu_init(input_ctx)
  ```

  **C implementation:** [microui.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-130)

  Source: [microui.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-220) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_1369b8d08ade99f6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:220 (microui: mu_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-220) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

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

  Source: [microui.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-342) · [microui.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-235) · [LMX adapter: ui.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-552)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_6e65f834d74a240c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:235 (microui: mu_pool_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-235) · [LMX adapter: ui.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-552)

- [`ui\nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L2760)

  **Call shape [`nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L2760):**

  ```lm2
  ui\nuklear\nk_buffer_init(input_arg1 input_arg2 input_size)
  ```

  **Implementation in header:** [nuklear.h:8602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8602) · [LMX adapter: ui.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2750)

  Source: [nuklear.h:4460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4460) · [LMX adapter: ui.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2750) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4445) · [LMX adapter: ui.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2750)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_02a7b11c0ca4fdf3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4460 (nuklear: nk_buffer_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4460) · [LMX adapter: ui.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2750)

- [`ui\nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8484)

  **Call shape [`nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8484):**

  ```lm2
  ui\nuklear\nk_buffer_init_default(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8591) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467)

  Source: [nuklear.h:4458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4458) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4445) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5896db6b37bc2a1c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4458 (nuklear: nk_buffer_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4458) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467)

- [`ui\nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L2745)

  **Call shape [`nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L2745):**

  ```lm2
  ui\nuklear\nk_buffer_init_fixed(input_arg1 input_memory input_size)
  ```

  **Implementation in header:** [nuklear.h:8619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8619) · [LMX adapter: ui.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2736)

  Source: [nuklear.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4461) · [LMX adapter: ui.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2736) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4445) · [LMX adapter: ui.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2736)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_46ccd7f699686cfc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4461 (nuklear: nk_buffer_init_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4461) · [LMX adapter: ui.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2736)

- [`ui\nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2713)

  **Call shape [`nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2713):**

  ```lm2
  ui\nuklear\nk_buffer_reset(input_arg1 input_type)
  ```

  **Implementation in header:** [nuklear.h:8771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8771) · [LMX adapter: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2699)

  Source: [nuklear.h:4465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4465) · [LMX adapter: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2699) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4445) · [LMX adapter: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2699)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_73b1e58aecc9daae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4465 (nuklear: nk_buffer_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4465) · [LMX adapter: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2699)

- [`ui\nk_init`](../../docs/core_catalog/bindings/ui.lm2#L6062)

  # nk_init Initializes a `nk_context` struct with memory allocation callbacks for nuklear to allocate memory from. Used internally for `nk_init_default` and provides a kitchen sink allocation interface to nuklear. Can be useful for cases like monitoring memory consumption.

  **Result:** either `false(0)` on failure or `true(1)` on success.

  **Call shape [`nk_init`](../../docs/core_catalog/bindings/ui.lm2#L6062):**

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

  **Implementation in header:** [nuklear.h:19658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19658) · [LMX adapter: ui.lm2:6048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6048)

  Source: [nuklear.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-627) · [LMX adapter: ui.lm2:6048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6048) · [nuklear.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-645) · [LMX adapter: ui.lm2:6048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6048)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_49f6b38ad3558d85).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:645 (nuklear: nk_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-645) · [LMX adapter: ui.lm2:6048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6048)

- [`ui\nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6418)

  Initializes a `nk_context` struct from two different either fixed or growing buffers.

  **Result:** either `false(0)` on failure or `true(1)` on success.

  **Call shape [`nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6418):**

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

  **Implementation in header:** [nuklear.h:19637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19637) · [LMX adapter: ui.lm2:6402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6402)

  Source: [nuklear.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-647) · [LMX adapter: ui.lm2:6402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6402) · [nuklear.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-665) · [LMX adapter: ui.lm2:6402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6402)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0d577a8be5aa08e0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:665 (nuklear: nk_init_custom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-665) · [LMX adapter: ui.lm2:6402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6402)

- [`ui\nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6307)

  # nk_init_default Initializes a `nk_context` struct with a default standard library allocator. Should be used if you don't want to be bothered with memory management in nuklear.

  **Result:** either `false(0)` on failure or `true(1)` on success.

  **Call shape [`nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6307):**

  ```lm2
  ui\nuklear\nk_init_default(input_arg1 input_arg2)
  ```

  <a id="worked-capi_24bfb7f80e50d418"></a>
  **LMX example · `nk_init_default`**

  Record the answer from `nk_init_default` and count true results.

  ```lm2
  int: matches := 0
  ui\nuklear\nk_bool: flag := ui\nuklear\nk_init_default(inputStructNkContext1 inputStructNkUserFont2)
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

  **Implementation in header:** [nuklear.h:19616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19616) · [LMX adapter: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6296)

  Source: [nuklear.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-584) · [LMX adapter: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6296) · [nuklear.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-600) · [LMX adapter: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6296)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_24bfb7f80e50d418).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:600 (nuklear: nk_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-600) · [LMX adapter: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6296)

- [`ui\nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L6043)

  # nk_init_fixed Initializes a `nk_context` struct from single fixed size memory block Should be used if you want complete control over nuklear's memory management. Especially recommended for system with little memory or systems with virtual memory. For the later case you can just allocate for example 16MB of virtual memory and only the required amount of memory will actually be committed.

  **Result:** either `false(0)` on failure or `true(1)` on success.

  **Call shape [`nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L6043):**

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

  **Implementation in header:** [nuklear.h:19626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19626) · [LMX adapter: ui.lm2:6026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6026)

  Source: [nuklear.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-602) · [LMX adapter: ui.lm2:6026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6026) · [nuklear.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-625) · [LMX adapter: ui.lm2:6026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6026)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_08f70698b1f2d195).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:625 (nuklear: nk_init_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-625) · [LMX adapter: ui.lm2:6026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6026)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `handler`, `userdata` | SDL takes a new assertion handler and data to pass to it. |
| `arg1` (`ctx`), `handle` | Nk_set_user_data stores handle in the Nuklear context for subsequent drawing commands. |

- [`ui\SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10548)

  Set an application-defined assertion handler.

  **Call shape [`SDL_SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10548):**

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

  Source: [SDL_assert.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-581) · [LMX adapter: ui.lm2:10540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10540) · [SDL_assert.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=en#line-604) · [LMX adapter: ui.lm2:10540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10540)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea4710800147be40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_SetAssertionHandler) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L5942)

  Sets the currently passed userdata passed down into each draw command.

  **Call shape [`nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L5942):**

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

  **Implementation in header:** [nuklear.h:19671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19671) · [LMX adapter: ui.lm2:5935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5935)

  Source: [nuklear.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-695) · [LMX adapter: ui.lm2:5935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5935) · [nuklear.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-706) · [LMX adapter: ui.lm2:5935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5935)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a6ec798f94be84f4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:706 (nuklear: nk_set_user_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-706) · [LMX adapter: ui.lm2:5935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5935)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Arg1 is buffer b for nk_buffer_free or context ctx for nk_free. The corresponding function releases memory owned by that object.

- [`ui\nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L8478)

  **Call shape [`nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L8478):**

  ```lm2
  ui\nuklear\nk_buffer_free(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8802) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467)

  Source: [nuklear.h:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4467) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4445) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_62b3da4a532fcdc9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4467 (nuklear: nk_buffer_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4467) · [LMX adapter: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8467)

- [`ui\nk_free`](../../docs/core_catalog/bindings/ui.lm2#L8594)

  Frees all memory allocated by nuklear; Not needed if context was initialized with `nk_init_fixed`.

  **Call shape [`nk_free`](../../docs/core_catalog/bindings/ui.lm2#L8594):**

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

  **Implementation in header:** [nuklear.h:19680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19680) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-682) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [nuklear.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-692) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8d121012a0f9d66e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:692 (nuklear: nk_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-692) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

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

  Source: [microui.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-221) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_cd5612ad9db98577).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:221 (microui: mu_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-221) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

- [`ui\mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L61)

  **Call shape [`mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L61):**

  ```lm2
  ui\microui\mu_begin_popup(input_ctx input_name)
  ```

  **C implementation:** [microui.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1179)

  Source: [microui.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-291) · [LMX adapter: ui.lm2:54](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-54) · [microui.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-291) · [LMX adapter: ui.lm2:54](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_7f2c7a678beb9097).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:291 (microui: mu_begin_popup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-291) · [LMX adapter: ui.lm2:54](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-54)

- [`ui\mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L169)

  **Call shape [`mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L169):**

  ```lm2
  ui\microui\mu_begin_window_ex(input_ctx input_title input_rect input_opt)
  ```

  **C implementation:** [microui.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1083)

  Source: [microui.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-288) · [LMX adapter: ui.lm2:158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-158) · [microui.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-288) · [LMX adapter: ui.lm2:158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-158)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_b96ef646545a947b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:288 (microui: mu_begin_window_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-288) · [LMX adapter: ui.lm2:158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-158)

- [`ui\mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L534)

  **Call shape [`mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L534):**

  ```lm2
  ui\microui\mu_bring_to_front(input_ctx input_cnt)
  ```

  **C implementation:** [microui.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-337)

  Source: [microui.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-233) · [LMX adapter: ui.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-528) · [microui.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-233) · [LMX adapter: ui.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-528)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_b37e0f4a1dcce090).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:233 (microui: mu_bring_to_front)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-233) · [LMX adapter: ui.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-528)

- [`ui\mu_end`](../../docs/core_catalog/bindings/ui.lm2#L762)

  **Call shape [`mu_end`](../../docs/core_catalog/bindings/ui.lm2#L762):**

  ```lm2
  ui\microui\mu_end(input_ctx)
  ```

  **C implementation:** [microui.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-156)

  Source: [microui.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-222) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_5aec43c5e9520547).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:222 (microui: mu_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-222) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

- [`ui\mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L772)

  **Call shape [`mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L772):**

  ```lm2
  ui\microui\mu_end_popup(input_ctx)
  ```

  **C implementation:** [microui.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1186)

  Source: [microui.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-292) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_78bd37124d0e84ff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:292 (microui: mu_end_popup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-292) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

- [`ui\mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L782)

  **Call shape [`mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L782):**

  ```lm2
  ui\microui\mu_end_window(input_ctx)
  ```

  **C implementation:** [microui.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1162)

  Source: [microui.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-289) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_4c3ba45c0ba43af6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:289 (microui: mu_end_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-289) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

- [`ui\mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L82)

  **Call shape [`mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L82):**

  ```lm2
  ui\microui\mu_open_popup(input_ctx input_name)
  ```

  **C implementation:** [microui.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1168)

  Source: [microui.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-290) · [LMX adapter: ui.lm2:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-76) · [microui.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-290) · [LMX adapter: ui.lm2:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_bacfa7b7bef63452).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:290 (microui: mu_open_popup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-290) · [LMX adapter: ui.lm2:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-76)

- [`ui\nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L8543)

  Returns a draw command list iterator to iterate all draw commands accumulated over one frame.

  **Result:** draw command pointer pointing to the first command inside the draw command list

  **Call shape [`nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L8543):**

  ```lm2
  ui\nuklear\nk__begin(input_arg1)
  ```

  <a id="worked-capi_4751e2be561dd940"></a>
  **LMX example · `nk__begin`**

  Save the address returned by `nk__begin` and check it before accessing the data.

  ```lm2
  const: @ui\nuklear\struct_nk_command: address := ui\nuklear\nk__begin(inputStructNkContext1)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  const struct nk_command* nk__begin(struct nk_context*);
  ```

  </details>

  **Implementation in header:** [nuklear.h:19902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19902) · [LMX adapter: ui.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8535)

  Source: [nuklear.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1226) · [LMX adapter: ui.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8535) · [nuklear.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1239) · [LMX adapter: ui.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8535)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4751e2be561dd940).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1239 (nuklear: nk__begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1239) · [LMX adapter: ui.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8535)

- [`ui\nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L4679)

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

  **Call shape [`nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L4679):**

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

  **Implementation in header:** [nuklear.h:20913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-20913) · [LMX adapter: ui.lm2:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4661)

  Source: [nuklear.h:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1539) · [LMX adapter: ui.lm2:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4661) · [nuklear.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1559) · [LMX adapter: ui.lm2:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4661)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1781e192a863ac77).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1559 (nuklear: nk_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1559) · [LMX adapter: ui.lm2:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4661)

- [`ui\nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3235)

  # # nk_begin_titled Extended window start with separated title and identifier to allow multiple windows with same title but not name

  **Result:** `true(1)` if the window can be filled up with widgets from this point
  until `nk_end` or `false(0)` otherwise for example if minimized

  **Call shape [`nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3235):**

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

  **Implementation in header:** [nuklear.h:20919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-20919) · [LMX adapter: ui.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3215)

  Source: [nuklear.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1561) · [LMX adapter: ui.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3215) · [nuklear.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1582) · [LMX adapter: ui.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3215)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_401c05d6bc0b40fc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1582 (nuklear: nk_begin_titled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1582) · [LMX adapter: ui.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3215)

- [`ui\nk_end`](../../docs/core_catalog/bindings/ui.lm2#L8752)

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

  **Call shape [`nk_end`](../../docs/core_catalog/bindings/ui.lm2#L8752):**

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

  **Implementation in header:** [nuklear.h:21074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21074) · [LMX adapter: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8746)

  Source: [nuklear.h:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1584) · [LMX adapter: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8746) · [nuklear.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1598) · [LMX adapter: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8746)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_497ecf63b66acc89).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1598 (nuklear: nk_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1598) · [LMX adapter: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8746)

- [`ui\nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L4287)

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

  **Call shape [`nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L4287):**

  ```lm2
  ui\nuklear\nk_group_begin(input_arg1 input_title input_arg3)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23535) · [LMX adapter: ui.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4273)

  Source: [nuklear.h:2889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2889) · [LMX adapter: ui.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4273) · [nuklear.h:2903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2903) · [LMX adapter: ui.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4273)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cb04848447116e60).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2903 (nuklear: nk_group_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2903) · [LMX adapter: ui.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4273)

- [`ui\nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3210)

  Starts a new widget group. Requires a previous layouting function to specify a pos/size. ```c nk_bool nk_group_begin_titled(struct nk_context*, const char *name, const char *title, nk_flags); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3210):**

  ```lm2
  ui\nuklear\nk_group_begin_titled(input_arg1 input_name input_title input_arg4)
  ```

  **Implementation in header:** [nuklear.h:23496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23496) · [LMX adapter: ui.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3195)

  Source: [nuklear.h:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2905) · [LMX adapter: ui.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3195) · [nuklear.h:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2918) · [LMX adapter: ui.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3195)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e0cdf75283f456e4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2918 (nuklear: nk_group_begin_titled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2918) · [LMX adapter: ui.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3195)

- [`ui\nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L8601)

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

  **Call shape [`nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L8601):**

  ```lm2
  ui\nuklear\nk_group_end(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23540) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2920) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [nuklear.h:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2931) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e72ff9a24cc37db1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2931 (nuklear: nk_group_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2931) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L8617)

  Begins the input mirroring process by resetting text, scroll mouse, previous mouse position and movement as well as key state transitions.

  **Call shape [`nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L8617):**

  ```lm2
  ui\nuklear\nk_input_begin(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_input_begin(struct nk_context*);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18290) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-835) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [nuklear.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-846) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ed63e76093658728).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:846 (nuklear: nk_input_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-846) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L8624)

  End the input mirroring process by resetting mouse grabbing state to ensure the mouse cursor is not grabbed indefinitely.

  **Call shape [`nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L8624):**

  ```lm2
  ui\nuklear\nk_input_end(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_input_end(struct nk_context *ctx);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18310) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-957) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [nuklear.h:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-968) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_21e730ebd98c38d0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:968 (nuklear: nk_input_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-968) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L6501)

  **Call shape [`nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L6501):**

  ```lm2
  ui\nuklear\nk_list_view_begin(input_arg1 input_out input_id input_arg4 input_row_height input_row_count)
  ```

  **Implementation in header:** [nuklear.h:23631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23631) · [LMX adapter: ui.lm2:6485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6485)

  Source: [nuklear.h:3302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3302) · [LMX adapter: ui.lm2:6485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6485) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6485)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8351092d0cc2791f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3302 (nuklear: nk_list_view_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3302) · [LMX adapter: ui.lm2:6485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6485)

- [`ui\nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L8828)

  **Call shape [`nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L8828):**

  ```lm2
  ui\nuklear\nk_list_view_end(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:23689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23689) · [LMX adapter: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8824)

  Source: [nuklear.h:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3303) · [LMX adapter: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8824) · [nuklear.h:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3303) · [LMX adapter: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8824)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1a59149d7f1a8fbd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3303 (nuklear: nk_list_view_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3303) · [LMX adapter: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8824)

- [`ui\nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L5049)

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

  **Call shape [`nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L5049):**

  ```lm2
  ui\nuklear\nk_popup_begin(input_arg1 input_arg2 input_arg3 input_arg4 input_bounds)
  ```

  **Implementation in header:** [nuklear.h:21468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21468) · [LMX adapter: ui.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5035)

  Source: [nuklear.h:3780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3780) · [LMX adapter: ui.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5035) · [overview.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-125)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cb19a20e33be4fe6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3780 (nuklear: nk_popup_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3780) · [LMX adapter: ui.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5035)

- [`ui\nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L8698)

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

  **Call shape [`nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L8698):**

  ```lm2
  ui\nuklear\nk_popup_end(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:21660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21660) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3782) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [overview.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-131)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ac5885985bc8ee3e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3782 (nuklear: nk_popup_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3782) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8710)

  **Call shape [`nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8710):**

  ```lm2
  ui\nuklear\nk_style_hide_cursor(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:19566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19566) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3937) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c5a0c684f76a5114).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3937 (nuklear: nk_style_hide_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3937) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L8098)

  **Call shape [`nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L8098):**

  ```lm2
  ui\nuklear\nk_style_item_hide()
  ```

  **Implementation in header:** [nuklear.h:18790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18790) · [LMX adapter: ui.lm2:8093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8093)

  Source: [nuklear.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5654) · [LMX adapter: ui.lm2:8093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8093)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7db956857cc70ed3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5654 (nuklear: nk_style_item_hide)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5654) · [LMX adapter: ui.lm2:8093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8093)

- [`ui\nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8716)

  **Call shape [`nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8716):**

  ```lm2
  ui\nuklear\nk_style_show_cursor(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:19561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19561) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3936) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2442a1e628b1408d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3936 (nuklear: nk_style_show_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3936) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L3342)

  # # nk_window_collapse Updates collapse state of a window with given name ```c void nk_window_collapse(struct nk_context*, const char *name, enum nk_collapse_states state); ```

  **Call shape [`nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L3342):**

  ```lm2
  ui\nuklear\nk_window_collapse(input_ctx input_name input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21380) · [LMX adapter: ui.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3332)

  Source: [nuklear.h:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2086) · [LMX adapter: ui.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3332) · [nuklear.h:2100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2100) · [LMX adapter: ui.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3332)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_01b1405ed6a0267e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2100 (nuklear: nk_window_collapse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2100) · [LMX adapter: ui.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3332)

- [`ui\nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L3359)

  # # nk_window_collapse_if Updates collapse state of a window with given name if given condition is met ```c void nk_window_collapse_if(struct nk_context*, const char *name, enum nk_collapse_states, int cond); ```

  **Call shape [`nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L3359):**

  ```lm2
  ui\nuklear\nk_window_collapse_if(input_ctx input_name input_state input_cond)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21398) · [LMX adapter: ui.lm2:3347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3347)

  Source: [nuklear.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2102) · [LMX adapter: ui.lm2:3347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3347) · [nuklear.h:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2117) · [LMX adapter: ui.lm2:3347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3347)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b3372cc955e56e13).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2117 (nuklear: nk_window_collapse_if)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2117) · [LMX adapter: ui.lm2:3347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3347)

- [`ui\nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L1920)

  # # nk_window_find Finds and returns a window from passed name

  **Result:** a `nk_window` struct pointing to the identified window or NULL if
  no window with the given name was found

  **Call shape [`nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L1920):**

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

  **Implementation in header:** [nuklear.h:21317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21317) · [LMX adapter: ui.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1910)

  Source: [nuklear.h:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1600) · [LMX adapter: ui.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1910) · [nuklear.h:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1616) · [LMX adapter: ui.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1910)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_39b2c246ebed4243).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1616 (nuklear: nk_window_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1616) · [LMX adapter: ui.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1910)

- [`ui\nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L3374)

  # # nk_window_show updates visibility state of a window with given name ```c void nk_window_show(struct nk_context*, const char *name, enum nk_show_states); ```

  **Call shape [`nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L3374):**

  ```lm2
  ui\nuklear\nk_window_show(input_ctx input_name input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21406) · [LMX adapter: ui.lm2:3364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3364)

  Source: [nuklear.h:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2119) · [LMX adapter: ui.lm2:3364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3364) · [nuklear.h:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2132) · [LMX adapter: ui.lm2:3364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3364)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_025f17053cb97ace).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2132 (nuklear: nk_window_show)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2132) · [LMX adapter: ui.lm2:3364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3364)

- [`ui\nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L3391)

  # # nk_window_show_if Updates visibility state of a window with given name if a given condition is met ```c void nk_window_show_if(struct nk_context*, const char *name, enum nk_show_states, int cond); ```

  **Call shape [`nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L3391):**

  ```lm2
  ui\nuklear\nk_window_show_if(input_ctx input_name input_state input_cond)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21423) · [LMX adapter: ui.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3379)

  Source: [nuklear.h:2134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2134) · [LMX adapter: ui.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3379) · [nuklear.h:2149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2149) · [LMX adapter: ui.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3379)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5d38556863a2f341).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2149 (nuklear: nk_window_show_if)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2149) · [LMX adapter: ui.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3379)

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

  Source: [microui.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-232) · [LMX adapter: ui.lm2:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-65) · [microui.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-232) · [LMX adapter: ui.lm2:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-65)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_d263b1f54cb7ebdf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:232 (microui: mu_get_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-232) · [LMX adapter: ui.lm2:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-65)

- [`ui\mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L749)

  **Call shape [`mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L749):**

  ```lm2
  ui\microui\mu_get_current_container(input_ctx)
  ```

  **C implementation:** [microui.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-304)

  Source: [microui.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-231) · [LMX adapter: ui.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-744)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_f3759cab1bd9548c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:231 (microui: mu_get_current_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-231) · [LMX adapter: ui.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-744)

- [`ui\nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L8261)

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

  **Call shape [`nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L8261):**

  ```lm2
  ui\nuklear\nk_item_is_any_active(input_ctx)
  ```

  **Implementation in header:** [nuklear.h:21250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21250) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

  Source: [nuklear.h:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1972) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250) · [nuklear.h:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1988) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c39c3e6581821802).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1988 (nuklear: nk_item_is_any_active)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1988) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

- [`ui\nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L8347)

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

  **Call shape [`nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L8347):**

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

  **Implementation in header:** [nuklear.h:21132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21132) · [LMX adapter: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8313)

  Source: [nuklear.h:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1733) · [LMX adapter: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8313) · [nuklear.h:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1752) · [LMX adapter: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8313)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2ff381b020e1590f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1752 (nuklear: nk_window_get_content_region)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1752) · [LMX adapter: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8313)

- [`ui\nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L8360)

  # # nk_window_get_content_region_max

  **Result:** the lower right screen position of the currently visible and
  non-clipped space inside the currently processed window.

  `nk_vec2` struct with lower right screen position (no scrollbar offset)
  of the visible space inside the current window

  **Call shape [`nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L8360):**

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

  **Implementation in header:** [nuklear.h:21149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21149) · [LMX adapter: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8351)

  Source: [nuklear.h:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1775) · [LMX adapter: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8351) · [nuklear.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1794) · [LMX adapter: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8351)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9cc8bcbc39b46d05).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1794 (nuklear: nk_window_get_content_region_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1794) · [LMX adapter: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8351)

- [`ui\nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L8370)

  # # nk_window_get_content_region_min

  **Result:** the upper left position of the currently visible and non-clipped
  space inside the currently processed window.

  **Call shape [`nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L8370):**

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

  **Implementation in header:** [nuklear.h:21140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21140) · [LMX adapter: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8351)

  Source: [nuklear.h:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1754) · [LMX adapter: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8351) · [nuklear.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1773) · [LMX adapter: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8351)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f57870da2e627d6c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1773 (nuklear: nk_window_get_content_region_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1773) · [LMX adapter: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8351)

- [`ui\nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L8239)

  # # nk_window_get_height

  **Result:** the height of the currently processed window.

  the current window height

  **Call shape [`nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L8239):**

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

  **Implementation in header:** [nuklear.h:21124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21124) · [LMX adapter: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8232)

  Source: [nuklear.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1693) · [LMX adapter: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8232) · [nuklear.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1710) · [LMX adapter: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8232)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bdfa85cb93b0793e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1710 (nuklear: nk_window_get_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1710) · [LMX adapter: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8232)

- [`ui\nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L8246)

  nk_window_get_width

  **Result:** the width of the currently processed window.

  the current window width

  **Call shape [`nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L8246):**

  ```lm2
  ui\nuklear\nk_window_get_width(input_ctx)
  ```

  <a id="worked-capi_7bec1053f7d2c881"></a>
  **LMX example · `nk_window_get_width`**

  Measure how far the result of `nk_window_get_width` lies from `reference`.

  ```lm2
  float: observed := ui\nuklear\nk_window_get_width(ctx)
  float: difference := observed - reference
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

  **Implementation in header:** [nuklear.h:21116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21116) · [LMX adapter: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8232)

  Source: [nuklear.h:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1675) · [LMX adapter: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8232) · [nuklear.h:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1691) · [LMX adapter: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8232)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7bec1053f7d2c881).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1691 (nuklear: nk_window_get_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1691) · [LMX adapter: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8232)

- [`ui\nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L8269)

  # # nk_window_has_focus

  **Result:** if the currently processed window is currently active
  `false(0)` if current window is not active or `true(1)` if it is

  **Call shape [`nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L8269):**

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

  **Implementation in header:** [nuklear.h:21199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21199) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

  Source: [nuklear.h:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1853) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250) · [nuklear.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1869) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_22bbcc1e9c6fa228).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1869 (nuklear: nk_window_has_focus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1869) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

- [`ui\nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L1873)

  # # nk_window_is_active Same as nk_window_has_focus for some reason ```c nk_bool nk_window_is_active(struct nk_context *ctx, const char *name); ```

  **Result:** `true(1)` if current window is active or `false(0)` window not found or not active

  **Call shape [`nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L1873):**

  ```lm2
  ui\nuklear\nk_window_is_active(input_ctx input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21302) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

  Source: [nuklear.h:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1941) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863) · [nuklear.h:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1955) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_14f0c6c51a7d24c8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1955 (nuklear: nk_window_is_active)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1955) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

- [`ui\nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8278)

  # # nk_window_is_any_hovered

  **Result:** if the any window is being hovered
  ```c
  nk_bool nk_window_is_any_hovered(struct nk_context*);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if any window is hovered or `false(0)` otherwise

  **Call shape [`nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8278):**

  ```lm2
  ui\nuklear\nk_window_is_any_hovered(input_ctx)
  ```

  **Implementation in header:** [nuklear.h:21223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21223) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

  Source: [nuklear.h:1957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1957) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250) · [nuklear.h:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1970) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c15626a7b4bdf484).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1970 (nuklear: nk_window_is_any_hovered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1970) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

- [`ui\nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L1895)

  # # nk_window_is_collapsed

  **Result:** if the window with given name is currently minimized/collapsed
  ```c
  nk_bool nk_window_is_collapsed(struct nk_context *ctx, const char *name);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if current window is minimized and `false(0)` if window not
  found or is not minimized

  **Call shape [`nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L1895):**

  ```lm2
  ui\nuklear\nk_window_is_collapsed(input_ctx input_name)
  ```

  **Implementation in header:** [nuklear.h:21257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21257) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

  Source: [nuklear.h:1889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1889) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863) · [nuklear.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1905) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_46cda6dda97548c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1905 (nuklear: nk_window_is_collapsed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1905) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

- [`ui\nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L1906)

  # # nk_window_is_hidden

  **Result:** if the window with given name is hidden
  ```c
  nk_bool nk_window_is_hidden(struct nk_context *ctx, const char *name);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if current window is hidden or `false(0)` window not found or visible

  **Call shape [`nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L1906):**

  ```lm2
  ui\nuklear\nk_window_is_hidden(input_ctx input_name)
  ```

  **Implementation in header:** [nuklear.h:21287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21287) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

  Source: [nuklear.h:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1924) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863) · [nuklear.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1939) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a5c0017a31a4ea13).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1939 (nuklear: nk_window_is_hidden)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1939) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

- [`ui\nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8285)

  # # nk_window_is_hovered Return if the current window is being hovered

  **Result:** `true(1)` if current window is hovered or `false(0)` otherwise

  **Call shape [`nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8285):**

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

  **Implementation in header:** [nuklear.h:21208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21208) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

  Source: [nuklear.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1871) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250) · [nuklear.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1887) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d1653c6c04ea3c32).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1887 (nuklear: nk_window_is_hovered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1887) · [LMX adapter: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8250)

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

  Source: [microui.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-223) · [LMX adapter: ui.lm2:377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-377) · [microui.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-223) · [LMX adapter: ui.lm2:377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-377)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_df77cc2472027e23).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:223 (microui: mu_set_focus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-223) · [LMX adapter: ui.lm2:377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-377)

- [`ui\nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L3190)

  # # nk_window_set_focus Sets the window with given name as active ```c void nk_window_set_focus(struct nk_context*, const char *name); ```

  **Call shape [`nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L3190):**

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

  **Implementation in header:** [nuklear.h:21432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21432) · [LMX adapter: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3174)

  Source: [nuklear.h:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2038) · [LMX adapter: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3174) · [nuklear.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2051) · [LMX adapter: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3174)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8ffda1c85d951b9d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2051 (nuklear: nk_window_set_focus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2051) · [LMX adapter: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3174)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `ctx` | The context of the current popup or containing named windows. |
| `name` | The window name to close or query with is_closed. |

- [`ui\nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L8692)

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

  **Call shape [`nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L8692):**

  ```lm2
  ui\nuklear\nk_popup_close(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:21648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21648) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3781) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [overview.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-867)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f25c3740b48aa74f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3781 (nuklear: nk_popup_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3781) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L3182)

  # # nk_window_close Closes a window and marks it for being freed at the end of the frame ```c void nk_window_close(struct nk_context *ctx, const char *name); ```

  **Call shape [`nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L3182):**

  ```lm2
  ui\nuklear\nk_window_close(input_ctx input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21326) · [LMX adapter: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3174)

  Source: [nuklear.h:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2071) · [LMX adapter: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3174) · [nuklear.h:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2084) · [LMX adapter: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3174)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_81682c171170f2e5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2084 (nuklear: nk_window_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2084) · [LMX adapter: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3174)

- [`ui\nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L1884)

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

  **Call shape [`nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L1884):**

  ```lm2
  ui\nuklear\nk_window_is_closed(input_ctx input_name)
  ```

  <a id="worked-capi_76a3eaa3ba1ebda7"></a>
  **LMX example · `nk_window_is_closed`**

  Record the answer from `nk_window_is_closed` and count true results.

  ```lm2
  int: matches := 0
  ui\nuklear\nk_bool: flag := ui\nuklear\nk_window_is_closed(ctx name)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:21272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21272) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

  Source: [nuklear.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1907) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863) · [nuklear.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1922) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_76a3eaa3ba1ebda7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1922 (nuklear: nk_window_is_closed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1922) · [LMX adapter: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1863)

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

  Source: [microui.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-243) · [LMX adapter: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241) · [microui.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-243) · [LMX adapter: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_eedd50edf66365f2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:243 (microui: mu_input_keydown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-243) · [LMX adapter: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241)

- [`ui\mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L253)

  **Call shape [`mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L253):**

  ```lm2
  ui\microui\mu_input_keyup(input_ctx input_key)
  ```

  **C implementation:** [microui.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-410)

  Source: [microui.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-244) · [LMX adapter: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241) · [microui.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-244) · [LMX adapter: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_042c8cf174be87d0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:244 (microui: mu_input_keyup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-244) · [LMX adapter: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241)

- [`ui\mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L330)

  **Call shape [`mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L330):**

  ```lm2
  ui\microui\mu_input_mousedown(input_ctx input_x input_y input_btn)
  ```

  **C implementation:** [microui.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-385)

  Source: [microui.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-240) · [LMX adapter: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320) · [microui.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-240) · [LMX adapter: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_8613e02d94caf006).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:240 (microui: mu_input_mousedown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-240) · [LMX adapter: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320)

- [`ui\mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L308)

  ============================================================================ * input handlers *============================================================================

  **Call shape [`mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L308):**

  ```lm2
  ui\microui\mu_input_mousemove(input_ctx input_x input_y)
  ```

  **C implementation:** [microui.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-380)

  Source: [microui.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-376) · [microui.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-239) · [LMX adapter: ui.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-298)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_1d0c0b2ac3a89ace).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:239 (microui: mu_input_mousemove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-239) · [LMX adapter: ui.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-298)

- [`ui\mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L338)

  **Call shape [`mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L338):**

  ```lm2
  ui\microui\mu_input_mouseup(input_ctx input_x input_y input_btn)
  ```

  **C implementation:** [microui.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-392)

  Source: [microui.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-241) · [LMX adapter: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320) · [microui.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-241) · [LMX adapter: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_82c3ed0e056e3cf9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:241 (microui: mu_input_mouseup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-241) · [LMX adapter: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320)

- [`ui\mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L438)

  **Call shape [`mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L438):**

  ```lm2
  ui\microui\mu_mouse_over(input_ctx input_rect)
  ```

  **C implementation:** [microui.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-672)

  Source: [microui.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-265) · [LMX adapter: ui.lm2:431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-431) · [microui.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-265) · [LMX adapter: ui.lm2:431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-431)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_c0803dc311e54d6c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:265 (microui: mu_mouse_over)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-265) · [LMX adapter: ui.lm2:431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-431)

- [`ui\nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L3139)

  Copies a single ASCII character into an internal text buffer

  **Call shape [`nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L3139):**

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

  **Implementation in header:** [nuklear.h:18405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18405) · [LMX adapter: ui.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3132)

  Source: [nuklear.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-908) · [LMX adapter: ui.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3132) · [nuklear.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-924) · [LMX adapter: ui.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3132)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_97c6f2dfbb6c9b56).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:924 (nuklear: nk_input_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-924) · [LMX adapter: ui.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3132)

- [`ui\nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L4975)

  Mirrors the state of a specific key to nuklear

  **Call shape [`nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L4975):**

  ```lm2
  ui\nuklear\nk_input_key(input_arg1 input_arg2 input_down)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_input_key(struct nk_context*, enum nk_keys key, nk_bool down);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18337) · [LMX adapter: ui.lm2:4964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4964)

  Source: [nuklear.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-862) · [LMX adapter: ui.lm2:4964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4964) · [nuklear.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-874) · [LMX adapter: ui.lm2:4964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4964)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9aa49e8dcd45ec22).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:874 (nuklear: nk_input_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-874) · [LMX adapter: ui.lm2:4964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4964)

- [`ui\nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L5701)

  Mirrors current mouse position to nuklear

  **Call shape [`nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L5701):**

  ```lm2
  ui\nuklear\nk_input_motion(input_arg1 input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_input_motion(struct nk_context *ctx, int x, int y);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18325) · [LMX adapter: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5692)

  Source: [nuklear.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-848) · [LMX adapter: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5692) · [nuklear.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-860) · [LMX adapter: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5692)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4c23222a9cbe76be).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:860 (nuklear: nk_input_motion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-860) · [LMX adapter: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5692)

- [`ui\nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2260)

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

  **Call shape [`nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2260):**

  ```lm2
  ui\nuklear\nk_input_mouse_clicked(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:18640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18640) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226)

  Source: [nuklear.h:4974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4974) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226) · [node_editor.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=en#line-197)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c75069b08a92e28c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4974 (nuklear: nk_input_mouse_clicked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4974) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226)

- [`ui\nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L5955)

  Converts a unicode rune into UTF-8 and copies the result into an internal text buffer.

  **Call shape [`nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L5955):**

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

  **Implementation in header:** [nuklear.h:18414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18414) · [LMX adapter: ui.lm2:5947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5947)

  Source: [nuklear.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-941) · [LMX adapter: ui.lm2:5947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5947) · [nuklear.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-955) · [LMX adapter: ui.lm2:5947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5947)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_588a399f23546598).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:955 (nuklear: nk_input_unicode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-955) · [LMX adapter: ui.lm2:5947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5947)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`i`) | The recorded Nuklear input state read by the queries. |
| `arg2` (`id`), `arg2` (`key`) | Id selects a mouse button; key selects a key. Pressed/released checks a state transition, while down checks the current press. |

- [`ui\nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L2200)

  **Call shape [`nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L2200):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click(input_arg1 input_arg2)
  ```

  <a id="worked-capi_f583d75d667aab78"></a>
  **LMX example · `nk_input_has_mouse_click`**

  Record the answer from `nk_input_has_mouse_click` and count true results.

  ```lm2
  int: matches := 0
  ui\nuklear\nk_bool: flag := ui\nuklear\nk_input_has_mouse_click(inputStructNkInput1 inputEnumNkButtons2)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:18423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18423) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192)

  Source: [nuklear.h:4960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4960) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f583d75d667aab78).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4960 (nuklear: nk_input_has_mouse_click)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4960) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192)

- [`ui\nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2306)

  **Call shape [`nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2306):**

  ```lm2
  ui\nuklear\nk_input_is_key_down(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18695) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298)

  Source: [nuklear.h:4980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4980) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4e8dd2f6a89c5a4a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4980 (nuklear: nk_input_is_key_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4980) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298)

- [`ui\nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2313)

  **Call shape [`nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2313):**

  ```lm2
  ui\nuklear\nk_input_is_key_pressed(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18675) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298)

  Source: [nuklear.h:4978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4978) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9e704cbe91da003f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4978 (nuklear: nk_input_is_key_pressed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4978) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298)

- [`ui\nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2320)

  **Call shape [`nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2320):**

  ```lm2
  ui\nuklear\nk_input_is_key_released(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18685) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298)

  Source: [nuklear.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4979) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9d2de3c33ee982fd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4979 (nuklear: nk_input_is_key_released)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4979) · [LMX adapter: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2298)

- [`ui\nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L2207)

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

  **Call shape [`nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L2207):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_down(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18647) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192)

  Source: [nuklear.h:4975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4975) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192) · [node_editor.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=en#line-335)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_74362c17943e7200).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4975 (nuklear: nk_input_is_mouse_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4975) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192)

- [`ui\nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L8415)

  **Call shape [`nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L8415):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_moved(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:18669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18669) · [LMX adapter: ui.lm2:8409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8409)

  Source: [nuklear.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4973) · [LMX adapter: ui.lm2:8409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8409) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:8409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8409)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_528c2ca2d5124a46).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4973 (nuklear: nk_input_is_mouse_moved)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4973) · [LMX adapter: ui.lm2:8409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8409)

- [`ui\nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2214)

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

  **Call shape [`nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2214):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_pressed(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18653) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192)

  Source: [nuklear.h:4976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4976) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192) · [overview.c:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-1498)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_68c2fd4c63cab2fa).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4976 (nuklear: nk_input_is_mouse_pressed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4976) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192)

- [`ui\nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L2221)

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

  **Call shape [`nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L2221):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_released(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18663) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192)

  Source: [nuklear.h:4977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4977) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192) · [node_editor.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=en#line-259)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6c29172f4ff28a2b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4977 (nuklear: nk_input_is_mouse_released)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4977) · [LMX adapter: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2192)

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

- [`ui\ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L10661)

  Create and launch a file dialog with the specified properties.

  **Call shape [`SDL_ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L10661):**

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

  Source: [SDL_dialog.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=en#line-279) · [LMX adapter: ui.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10649) · [SDL_dialog.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=en#line-326) · [LMX adapter: ui.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10649)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8badd6c6b18d578).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowFileDialogWithProperties](https://wiki.libsdl.org/SDL3/SDL_ShowFileDialogWithProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10849)

  Create a modal message box.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10849):**

  ```lm2
  ui\sdl\ShowMessageBox(input_messageboxdata input_buttonid)
  ```

  <a id="worked-capi_02c36f684424171f"></a>
  **LMX example · `SDL_ShowMessageBox`**

  Record the answer from `ShowMessageBox` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\sdl\ShowMessageBox(messageboxdata buttonid)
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

  Source: [SDL_messagebox.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=en#line-141) · [LMX adapter: ui.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10839) · [SDL_messagebox.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=en#line-177) · [LMX adapter: ui.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10839)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02c36f684424171f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowMessageBox](https://wiki.libsdl.org/SDL3/SDL_ShowMessageBox) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10644)

  Displays a dialog that lets the user select a file on their filesystem.

  **Call shape [`SDL_ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10644):**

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

  Source: [SDL_dialog.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=en#line-115) · [LMX adapter: ui.lm2:10620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10620) · [SDL_dialog.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=en#line-166) · [LMX adapter: ui.lm2:10620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10620)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2287105fb45b2c39).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowOpenFileDialog](https://wiki.libsdl.org/SDL3/SDL_ShowOpenFileDialog) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L10590)

  Displays a dialog that lets the user select a folder on their filesystem.

  **Call shape [`SDL_ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L10590):**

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

  Source: [SDL_dialog.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=en#line-217) · [LMX adapter: ui.lm2:10573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10573) · [SDL_dialog.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=en#line-260) · [LMX adapter: ui.lm2:10573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10573)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d1bdfdf185259ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowOpenFolderDialog](https://wiki.libsdl.org/SDL3/SDL_ShowOpenFolderDialog) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10615)

  Displays a dialog that lets the user choose a new or existing file on their filesystem.

  **Call shape [`SDL_ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10615):**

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

  Source: [SDL_dialog.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=en#line-168) · [LMX adapter: ui.lm2:10595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10595) · [SDL_dialog.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=en#line-215) · [LMX adapter: ui.lm2:10595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10595)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d899c41dee1cde08).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowSaveFileDialog](https://wiki.libsdl.org/SDL3/SDL_ShowSaveFileDialog) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10679)

  Display a simple modal message box.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10679):**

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

  Source: [SDL_messagebox.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=en#line-179) · [LMX adapter: ui.lm2:10666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10666) · [SDL_messagebox.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=en#line-221) · [LMX adapter: ui.lm2:10666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faab0f52fdcc3ee2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowSimpleMessageBox](https://wiki.libsdl.org/SDL3/SDL_ShowSimpleMessageBox) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L14025)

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

  **Call shape [`tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L14025):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_beep()
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-738) · [tinyfiledialogs.c:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-4713)

  Source: [tinyfiledialogs.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-120) · [LMX adapter: ui.lm2:14017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14017) · [tinyfiledialogs.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-132) · [LMX adapter: ui.lm2:14017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14017)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_b0dfe54c34813926).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L13859)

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

  **Call shape [`tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L13859):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_colorChooser(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3572) · [tinyfiledialogs.c:8063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-8063)

  Source: [tinyfiledialogs.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-175) · [LMX adapter: ui.lm2:13843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13843) · [tinyfiledialogs.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-177) · [LMX adapter: ui.lm2:13843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13843)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_e09d422fd0a1f36f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L13943)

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

  **Call shape [`tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L13943):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_colorChooserW(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
  ```

  **C implementation:** [tinyfiledialogs.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-2234)

  Source: [tinyfiledialogs.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-239) · [LMX adapter: ui.lm2:13927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13927) · [tinyfiledialogs.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-240) · [LMX adapter: ui.lm2:13927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13927)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_21a08e64e3f97f8b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L13724)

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

  **Call shape [`tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L13724):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_inputBox(input_aTitle input_aMessage input_aDefaultInput)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3249) · [tinyfiledialogs.c:6074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-6074)

  Source: [tinyfiledialogs.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-146) · [LMX adapter: ui.lm2:13712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13712) · [tinyfiledialogs.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-148) · [LMX adapter: ui.lm2:13712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13712)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_bcc1bd1be52c7ed5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13788)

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

  **Call shape [`tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13788):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_inputBoxW(input_aTitle input_aMessage input_aDefaultInput)
  ```

  **C implementation:** [tinyfiledialogs.c:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1734)

  Source: [tinyfiledialogs.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-207) · [LMX adapter: ui.lm2:13776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13776) · [tinyfiledialogs.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-208) · [LMX adapter: ui.lm2:13776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13776)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_4353dd9aa618a7a4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L13695)

  **Call shape [`tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L13695):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_mbcsTo16(input_aMbcsString)
  ```

  **C implementation:** [tinyfiledialogs.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-644)

  Source: [tinyfiledialogs.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-81) · [LMX adapter: ui.lm2:13690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13690) · [tinyfiledialogs.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-644)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_20fbeff760ac15fe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L13686)

  **Call shape [`tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L13686):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_mbcsTo8(input_aMbcsString)
  ```

  **C implementation:** [tinyfiledialogs.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-730)

  Source: [tinyfiledialogs.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-82) · [LMX adapter: ui.lm2:13681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13681) · [tinyfiledialogs.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-730)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_2c675eb71d39ace1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L13838)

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

  **Call shape [`tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L13838):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_messageBox(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3108) · [tinyfiledialogs.c:4784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-4784)

  Source: [tinyfiledialogs.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-138) · [LMX adapter: ui.lm2:13822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13822) · [tinyfiledialogs.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-140) · [LMX adapter: ui.lm2:13822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13822)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_02ea26d88014973f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13964)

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

  **Call shape [`tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13964):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_messageBoxW(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
  ```

  **C implementation:** [tinyfiledialogs.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1069)

  Source: [tinyfiledialogs.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-198) · [LMX adapter: ui.lm2:13948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13948) · [tinyfiledialogs.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-199) · [LMX adapter: ui.lm2:13948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13948)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_f5ec86f33f5034dc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L13739)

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

  **Call shape [`tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L13739):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_notifyPopup(input_aTitle input_aMessage input_aIconType)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3229) · [tinyfiledialogs.c:5819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-5819)

  Source: [tinyfiledialogs.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-134) · [LMX adapter: ui.lm2:13728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13728) · [hello.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=en#line-129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_e012504a5eed87b3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L13803)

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

  **Call shape [`tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L13803):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_notifyPopupW(input_aTitle input_aMessage input_aIconType)
  ```

  **C implementation:** [tinyfiledialogs.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1545)

  Source: [tinyfiledialogs.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-192) · [LMX adapter: ui.lm2:13792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13792) · [tinyfiledialogs.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-193) · [LMX adapter: ui.lm2:13792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13792)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_d760b37f9c1e3d0a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13908)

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

  **Call shape [`tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13908):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_openFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3457) · [tinyfiledialogs.c:7146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-7146)

  Source: [tinyfiledialogs.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-160) · [LMX adapter: ui.lm2:13887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13887) · [tinyfiledialogs.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-162) · [LMX adapter: ui.lm2:13887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13887)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_41c6386fe1198ce8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13990)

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

  **Call shape [`tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13990):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_openFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
  ```

  **C implementation:** [tinyfiledialogs.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1986)

  Source: [tinyfiledialogs.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-222) · [LMX adapter: ui.lm2:13969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13969) · [tinyfiledialogs.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-223) · [LMX adapter: ui.lm2:13969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13969)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_333133fe17df35b0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13882)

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

  **Call shape [`tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13882):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_saveFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3387) · [tinyfiledialogs.c:6672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-6672)

  Source: [tinyfiledialogs.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-152) · [LMX adapter: ui.lm2:13864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13864) · [tinyfiledialogs.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-154) · [LMX adapter: ui.lm2:13864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13864)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_e20e409a0e200ba2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14013)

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

  **Call shape [`tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14013):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_saveFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
  ```

  **C implementation:** [tinyfiledialogs.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1884)

  Source: [tinyfiledialogs.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-213) · [LMX adapter: ui.lm2:13995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13995) · [tinyfiledialogs.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-214) · [LMX adapter: ui.lm2:13995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13995)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_29af67c2bc7f1e25).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L13708)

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

  **Call shape [`tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L13708):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_selectFolderDialog(input_aTitle input_aDefaultPath)
  ```

  **C implementation — source variants:** [tinyfiledialogs.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3522) · [tinyfiledialogs.c:7736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-7736)

  Source: [tinyfiledialogs.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-170) · [LMX adapter: ui.lm2:13699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13699) · [tinyfiledialogs.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-172) · [LMX adapter: ui.lm2:13699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13699)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_b64f9f1d81d3e561).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13772)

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

  **Call shape [`tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13772):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_selectFolderDialogW(input_aTitle input_aDefaultPath)
  ```

  **C implementation:** [tinyfiledialogs.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-2183)

  Source: [tinyfiledialogs.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-233) · [LMX adapter: ui.lm2:13763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13763) · [tinyfiledialogs.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-234) · [LMX adapter: ui.lm2:13763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13763)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_36a58701e7a7ff56).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L13812)

  **Call shape [`tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L13812):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf16to8(input_aUtf16string)
  ```

  **C implementation:** [tinyfiledialogs.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-712)

  Source: [tinyfiledialogs.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-84) · [LMX adapter: ui.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13807) · [tinyfiledialogs.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-712)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_9747372ede1a9e45).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13817)

  **Call shape [`tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13817):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf16toMbcs(input_aUtf16string)
  ```

  **C implementation:** [tinyfiledialogs.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-686)

  Source: [tinyfiledialogs.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-80) · [LMX adapter: ui.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13807) · [tinyfiledialogs.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-686)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_fc4e34a691923208).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L13758)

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

  **Call shape [`tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L13758):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf8to16(input_aUtf8string)
  ```

  **C implementation:** [tinyfiledialogs.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-662)

  Source: [tinyfiledialogs.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-83) · [LMX adapter: ui.lm2:13753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13753) · [hello.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=en#line-176)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_a20e1a759424b96a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13749)

  Here are some functions to help you convert between UTF-16 UTF-8 MBSC

  **Call shape [`tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13749):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf8toMbcs(input_aUtf8string)
  ```

  **C implementation:** [tinyfiledialogs.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-704)

  Source: [tinyfiledialogs.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-78) · [LMX adapter: ui.lm2:13743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13743) · [tinyfiledialogs.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-79) · [LMX adapter: ui.lm2:13743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13743)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_a2874539e7fd246d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

ACharVariableName or aIntVariableName names the tinyfiledialogs string or integer global to query.

- [`ui\tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L13666)

  ********** 3 funtions for C# (you don't need this in C or C++) :

  **Call shape [`tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L13666):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_getGlobalChar(input_aCharVariableName)
  ```

  <a id="worked-capi_2f500e747cc363d4"></a>
  **LMX example · `tinyfd_getGlobalChar`**

  Save the address returned by `tinyfd_getGlobalChar` and check it before accessing the data.

  ```lm2
  const: @char: address := ui\tinyfiledialogs\tinyfd_getGlobalChar(aCharVariableName)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [tinyfiledialogs.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-488)

  Source: [tinyfiledialogs.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-90) · [LMX adapter: ui.lm2:13659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13659) · [tinyfiledialogs.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-91) · [LMX adapter: ui.lm2:13659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13659)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_2f500e747cc363d4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13677)

  returns -1 on error

  **Call shape [`tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13677):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_getGlobalInt(input_aIntVariableName)
  ```

  **C implementation:** [tinyfiledialogs.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-498)

  Source: [tinyfiledialogs.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-92) · [LMX adapter: ui.lm2:13670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13670) · [tinyfiledialogs.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-498)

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
          int: original := ui\tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole")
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
    const: @char: name
    return: int
    run:
        int: option := ui\tinyfiledialogs\tinyfd_getGlobalInt(name)
        return: option = -1
```

The library returns −1 for the unknown name, which distinguishes it from a setting with value 0.

[`tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_5ac89950768b6cae) · [Reference inputs](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L59)

**Practical examples**

- [Temporarily select console dialog mode](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#scenario-more_systems_tinyfd_console_settings)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

AIntVariableName names a tinyfiledialogs integer global; aValue is the new value.

- [`ui\tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13922)

  returns -1 on error

  **Call shape [`tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13922):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_setGlobalInt(input_aIntVariableName input_aValue)
  ```

  <a id="worked-capi_320c029b6afce95d"></a>
  **LMX example · `tinyfd_setGlobalInt`**

  Compare the result of `tinyfd_setGlobalInt` with a reference value `expected` of the same type.

  ```lm2
  int: observed := ui\tinyfiledialogs\tinyfd_setGlobalInt(aIntVariableName aValue)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [tinyfiledialogs.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-513)

  Source: [tinyfiledialogs.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-93) · [LMX adapter: ui.lm2:13913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13913) · [tinyfiledialogs.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-513)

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

- [`ui\ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10881)

  Clear the clipboard data.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10881):**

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

  Source: [SDL_clipboard.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-257) · [LMX adapter: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10874) · [SDL_clipboard.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-269) · [LMX adapter: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fea59071df487bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ClearClipboardData](https://wiki.libsdl.org/SDL3/SDL_ClearClipboardData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10694)

  Get the data from the clipboard for a given mime type.

  **Result:** the retrieved data buffer or NULL on failure; call SDL_GetError()
  for more information. This should be freed with SDL_free() when it
  is no longer needed.

  **Call shape [`SDL_GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10694):**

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

  Source: [SDL_clipboard.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-271) · [LMX adapter: ui.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10684) · [SDL_clipboard.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-290) · [LMX adapter: ui.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10684)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d4626bc4f00b44b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetClipboardData](https://wiki.libsdl.org/SDL3/SDL_GetClipboardData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L11087)

  Retrieve the list of mime types available in the clipboard.

  **Result:** a null-terminated array of strings with mime types, or NULL on
  failure; call SDL_GetError() for more information. This should be
  freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L11087):**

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

  Source: [SDL_clipboard.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-308) · [LMX adapter: ui.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11079) · [SDL_clipboard.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-323) · [LMX adapter: ui.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11079)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0661b3006e44e296).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetClipboardMimeTypes](https://wiki.libsdl.org/SDL3/SDL_GetClipboardMimeTypes) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10906)

  Get UTF-8 text from the clipboard.

  **Result:** the clipboard text on success or an empty string on failure; call
  SDL_GetError() for more information. This should be freed with
  SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10906):**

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

  Source: [SDL_clipboard.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-106) · [LMX adapter: ui.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10898) · [SDL_clipboard.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-123) · [LMX adapter: ui.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9544d9e73ce07f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetClipboardText](https://wiki.libsdl.org/SDL3/SDL_GetClipboardText) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10914)

  Get UTF-8 text from the primary selection.

  **Result:** the primary selection text on success or an empty string on
  failure; call SDL_GetError() for more information. This should be
  freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10914):**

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

  Source: [SDL_clipboard.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-155) · [LMX adapter: ui.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10898) · [SDL_clipboard.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-172) · [LMX adapter: ui.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ab9496296345ea8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPrimarySelectionText](https://wiki.libsdl.org/SDL3/SDL_GetPrimarySelectionText) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10506)

  Query whether there is data in the clipboard for the provided mime type.

  **Result:** true if data exists in the clipboard for the provided mime type,
  false if it does not.

  **Call shape [`SDL_HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10506):**

  ```lm2
  ui\sdl\HasClipboardData(input_mime_type)
  ```

  <a id="worked-capi_e638e5dbaeef4456"></a>
  **LMX example · `SDL_HasClipboardData`**

  Record the answer from `HasClipboardData` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\sdl\HasClipboardData(mime_type)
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

  Source: [SDL_clipboard.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-292) · [LMX adapter: ui.lm2:10499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10499) · [SDL_clipboard.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-306) · [LMX adapter: ui.lm2:10499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10499)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e638e5dbaeef4456).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasClipboardData](https://wiki.libsdl.org/SDL3/SDL_HasClipboardData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10888)

  Query whether the clipboard exists and contains a non-empty text string.

  **Result:** true if the clipboard has text, or false if it does not.

  **Call shape [`SDL_HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10888):**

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

  Source: [SDL_clipboard.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-125) · [LMX adapter: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10874) · [SDL_clipboard.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-137) · [LMX adapter: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8c0e017ed255deb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasClipboardText](https://wiki.libsdl.org/SDL3/SDL_HasClipboardText) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10895)

  Query whether the primary selection exists and contains a non-empty text string.

  **Result:** true if the primary selection has text, or false if it does not.

  **Call shape [`SDL_HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10895):**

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

  Source: [SDL_clipboard.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-174) · [LMX adapter: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10874) · [SDL_clipboard.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-187) · [LMX adapter: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b3ee6e4002f4dbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasPrimarySelectionText](https://wiki.libsdl.org/SDL3/SDL_HasPrimarySelectionText) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10568)

  Offer clipboard data to the OS.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10568):**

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

  Source: [SDL_clipboard.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-224) · [LMX adapter: ui.lm2:10553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10553) · [SDL_clipboard.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-255) · [LMX adapter: ui.lm2:10553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10553)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ada8f6ba9992000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetClipboardData](https://wiki.libsdl.org/SDL3/SDL_SetClipboardData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10517)

  Put UTF-8 text into the clipboard.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10517):**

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

  Source: [SDL_clipboard.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-90) · [LMX adapter: ui.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10510) · [SDL_clipboard.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-104) · [LMX adapter: ui.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_970dffee0f3123f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Clipboard (computing)](https://en.wikipedia.org/wiki/Clipboard_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetClipboardText](https://wiki.libsdl.org/SDL3/SDL_SetClipboardText) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10524)

  Put UTF-8 text into the primary selection.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10524):**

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

  Source: [SDL_clipboard.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=en#line-419) · [SDL_clipboard.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=en#line-139) · [LMX adapter: ui.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10510)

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

- [`ui\ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11032)

  Simulate a click on a tray entry.

  **Call shape [`SDL_ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11032):**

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

  Source: [SDL_tray.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-443) · [LMX adapter: ui.lm2:11027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11027) · [SDL_tray.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-453) · [LMX adapter: ui.lm2:11027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11027)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_230a5b09d3b76da9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ClickTrayEntry](https://wiki.libsdl.org/SDL3/SDL_ClickTrayEntry) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L10795)

  Insert a tray entry at a given position.

  **Result:** the newly created entry, or NULL if pos is out of bounds.

  **Call shape [`SDL_InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L10795):**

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

  Source: [SDL_tray.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-284) · [LMX adapter: ui.lm2:10781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10781) · [SDL_tray.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-310) · [LMX adapter: ui.lm2:10781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10781)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_308f7972024f983d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_InsertTrayEntryAt](https://wiki.libsdl.org/SDL3/SDL_InsertTrayEntryAt) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11038)

  Removes a tray entry.

  **Call shape [`SDL_RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11038):**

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

  Source: [SDL_tray.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-269) · [LMX adapter: ui.lm2:11027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11027) · [SDL_tray.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-282) · [LMX adapter: ui.lm2:11027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11027)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa29e6af81bb8d3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RemoveTrayEntry](https://wiki.libsdl.org/SDL3/SDL_RemoveTrayEntry) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L10940)

  Update the trays.

  **Call shape [`SDL_UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L10940):**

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

  Source: [SDL_tray.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-526) · [LMX adapter: ui.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10929) · [SDL_tray.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-536) · [LMX adapter: ui.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10929)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c1910ac07e6f653).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateTrays](https://wiki.libsdl.org/SDL3/SDL_UpdateTrays) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `icon`, `tooltip` | The image and tooltip for a new system-tray icon. |
| `tray`, `entry` | Tray owns the root menu; entry owns the new submenu. |

- [`ui\CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L10727)

  Create an icon to be placed in the operating system's tray, or equivalent.

  **Result:** The newly created system tray icon.

  **Call shape [`SDL_CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L10727):**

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

  Source: [SDL_tray.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-99) · [LMX adapter: ui.lm2:10717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10717) · [SDL_tray.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-121) · [LMX adapter: ui.lm2:10717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10717)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a15d25fef74406e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateTray](https://wiki.libsdl.org/SDL3/SDL_CreateTray) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10952)

  Create a menu for a system tray.

  **Result:** the newly created menu.

  **Call shape [`SDL_CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10952):**

  ```lm2
  ui\sdl\CreateTrayMenu(input_tray)
  ```

  <a id="worked-capi_edf31518af32e891"></a>
  **LMX example · `SDL_CreateTrayMenu`**

  Save the address returned by `CreateTrayMenu` and check it before accessing the data.

  ```lm2
  @ui\sdl\SDL_TrayMenu: address := ui\sdl\CreateTrayMenu(tray)
  int: hasAddress := address != 0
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

  Source: [SDL_tray.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-153) · [LMX adapter: ui.lm2:10945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10945) · [SDL_tray.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-175) · [LMX adapter: ui.lm2:10945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10945)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edf31518af32e891).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateTrayMenu](https://wiki.libsdl.org/SDL3/SDL_CreateTrayMenu) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11009)

  Create a submenu for a system tray entry.

  **Result:** the newly created menu.

  **Call shape [`SDL_CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11009):**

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

  Source: [SDL_tray.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-177) · [LMX adapter: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11002) · [SDL_tray.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-199) · [LMX adapter: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11002)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a61631a186ff30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateTraySubmenu](https://wiki.libsdl.org/SDL3/SDL_CreateTraySubmenu) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Tray is the system-tray icon; DestroyTray releases it together with its menus and entries.

- [`ui\DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L10968)

  Destroys a tray object.

  **Call shape [`SDL_DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L10968):**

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

  Source: [SDL_tray.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-455) · [LMX adapter: ui.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10963) · [SDL_tray.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-469) · [LMX adapter: ui.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10963)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3799887095b125bf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyTray](https://wiki.libsdl.org/SDL3/SDL_DestroyTray) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `menu`, `entry`, `tray` | The object whose label, state, parent or nested menu is queried. |
| `count` | The output entry count of the array returned by GetTrayEntries. |

- [`ui\GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L10810)

  Returns a list of entries in the menu, in order.

  **Result:** a NULL-terminated list of entries within the given menu. The
  pointer becomes invalid when any function that inserts or deletes
  entries in the menu is called.

  **Call shape [`SDL_GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L10810):**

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

  Source: [SDL_tray.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-249) · [LMX adapter: ui.lm2:10800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10800) · [SDL_tray.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-267) · [LMX adapter: ui.lm2:10800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52d5000c1990d9ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayEntries](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntries) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10991)

  Gets whether or not an entry is checked.

  **Result:** true if the entry is checked; false otherwise.

  **Call shape [`SDL_GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10991):**

  ```lm2
  ui\sdl\GetTrayEntryChecked(input_entry)
  ```

  <a id="worked-capi_0a2d477ff57362d6"></a>
  **LMX example · `SDL_GetTrayEntryChecked`**

  Record the answer from `GetTrayEntryChecked` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\sdl\GetTrayEntryChecked(entry)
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

  Source: [SDL_tray.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-372) · [LMX adapter: ui.lm2:10984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10984) · [SDL_tray.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-389) · [LMX adapter: ui.lm2:10984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10984)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a2d477ff57362d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayEntryChecked](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryChecked) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10998)

  Gets whether or not an entry is enabled.

  **Result:** true if the entry is enabled; false otherwise.

  **Call shape [`SDL_GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10998):**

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

  Source: [SDL_tray.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-408) · [LMX adapter: ui.lm2:10984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10984) · [SDL_tray.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-423) · [LMX adapter: ui.lm2:10984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10984)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40961cf49c36b7c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayEntryEnabled](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10980)

  Gets the label of an entry.

  **Result:** the label of the entry in UTF-8 encoding.

  **Call shape [`SDL_GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10980):**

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

  Source: [SDL_tray.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-334) · [LMX adapter: ui.lm2:10973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10973) · [SDL_tray.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-351) · [LMX adapter: ui.lm2:10973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10973)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dca80692455025f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayEntryLabel](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryLabel) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L11016)

  Gets the menu containing a certain tray entry.

  **Result:** the parent menu.

  **Call shape [`SDL_GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L11016):**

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

  Source: [SDL_tray.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-471) · [LMX adapter: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11002) · [SDL_tray.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-484) · [LMX adapter: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11002)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17ab70f30e0d21c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayEntryParent](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryParent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10959)

  Gets a previously created tray menu.

  **Result:** the newly created menu.

  **Call shape [`SDL_GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10959):**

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

  Source: [SDL_tray.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-201) · [LMX adapter: ui.lm2:10945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10945) · [SDL_tray.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-223) · [LMX adapter: ui.lm2:10945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10945)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb0e8ad859b8d7cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayMenu](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenu) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L11061)

  Gets the entry for which the menu is a submenu, if the current menu is a submenu.

  **Result:** the parent entry, or NULL if this menu is not a submenu.

  **Call shape [`SDL_GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L11061):**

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

  Source: [SDL_tray.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-486) · [LMX adapter: ui.lm2:11054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11054) · [SDL_tray.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-504) · [LMX adapter: ui.lm2:11054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ec22f6f28c236c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayMenuParentEntry](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenuParentEntry) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L11050)

  Gets the tray for which this menu is the first-level menu, if the current menu isn't a submenu.

  **Result:** the parent tray, or NULL if this menu is a submenu.

  **Call shape [`SDL_GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L11050):**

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

  Source: [SDL_tray.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-506) · [LMX adapter: ui.lm2:11043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11043) · [SDL_tray.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-524) · [LMX adapter: ui.lm2:11043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11043)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b669bef41cb8cf07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTrayMenuParentTray](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenuParentTray) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11023)

  Gets a previously created tray entry submenu.

  **Result:** the newly created menu.

  **Call shape [`SDL_GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11023):**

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

  Source: [SDL_tray.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-225) · [LMX adapter: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11002) · [SDL_tray.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-247) · [LMX adapter: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11002)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7490c721bb8c01b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTraySubmenu](https://wiki.libsdl.org/SDL3/SDL_GetTraySubmenu) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `entry`, `checked`, `enabled`, `label` | Entry is a tray-menu entry; setters assign its checked state, enabled state or label. |
| `callback`, `userdata` | The entry-activation handler and data passed to it. |
| `tray`, `icon`, `tooltip` | Tray is the icon to modify; icon replaces its image and tooltip its hint text. |

- [`ui\SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L10741)

  Sets a callback to be invoked when the entry is selected.

  **Call shape [`SDL_SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L10741):**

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

  Source: [SDL_tray.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-425) · [LMX adapter: ui.lm2:10732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10732) · [SDL_tray.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-441) · [LMX adapter: ui.lm2:10732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10732)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d14e02d37a6d4bb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayEntryCallback](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryCallback) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10765)

  Sets whether or not an entry is checked.

  **Call shape [`SDL_SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10765):**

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

  Source: [SDL_tray.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-353) · [LMX adapter: ui.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10758) · [SDL_tray.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-370) · [LMX adapter: ui.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10758)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_389d3166311dabee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayEntryChecked](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryChecked) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10776)

  Sets whether or not an entry is enabled.

  **Call shape [`SDL_SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10776):**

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

  Source: [SDL_tray.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-391) · [LMX adapter: ui.lm2:10769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10769) · [SDL_tray.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-406) · [LMX adapter: ui.lm2:10769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10769)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f4937470efccb31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayEntryEnabled](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10753)

  Sets the label of an entry.

  **Call shape [`SDL_SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10753):**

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

  Source: [SDL_tray.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-312) · [LMX adapter: ui.lm2:10746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10746) · [SDL_tray.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-332) · [LMX adapter: ui.lm2:10746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10746)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee54994fe95c8c01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayEntryLabel](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryLabel) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L10834)

  Updates the system tray icon's icon.

  **Call shape [`SDL_SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L10834):**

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

  Source: [SDL_tray.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-123) · [LMX adapter: ui.lm2:10827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10827) · [SDL_tray.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-136) · [LMX adapter: ui.lm2:10827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10827)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_18d42047e0c17b7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayIcon](https://wiki.libsdl.org/SDL3/SDL_SetTrayIcon) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L10822)

  Updates the system tray icon's tooltip.

  **Call shape [`SDL_SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L10822):**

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

  Source: [SDL_tray.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-138) · [LMX adapter: ui.lm2:10815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10815) · [SDL_tray.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=en#line-151) · [LMX adapter: ui.lm2:10815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-10815)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80281af0ef82c1a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTrayTooltip](https://wiki.libsdl.org/SDL3/SDL_SetTrayTooltip) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md)
