# Program testing

Program testing — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `code\test`.

An assertion compares an observed value with an expectation and records a mismatch. Choose the comparison for the data: numbers, strings, memory and arrays need different checks; a runner combines checks into a test run.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/code.lm2#L2695) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Contents

- [Assertions and comparisons](#purpose-assertions)
- [Test execution](#purpose-execution)

<a id="purpose-assertions"></a>
## Assertions and comparisons

Assertions distinguish data types, precision and expected relationships; failure messages record the location and meaning of a mismatch.

| Arguments | Meaning and use |
| --- | --- |
| `assertCondition` | Zero means failure; a nonzero value means success. |
| `assertDescription`, `varargs` | Message text or format string and extra values. `AssertPass` records success without a condition. |

- [`code\test\SDLTest_Assert`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a163052d2ec9dc)

  Assert that logs and break execution flow on failures.

  **Call form `SDLTest_Assert`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_assert.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-57)

  Source: [SDL_test_assert.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-51) · [LMX description: platform_extra_sdl3.lmx:4534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4534) · [SDL_test_assert.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-57) · [LMX description: platform_extra_sdl3.lmx:4534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4534)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a163052d2ec9dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_AssertCheck`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3c360ed11dedcd)

  Assert for test cases that logs but does not break execution flow on failures. Updates assertion counters.

  **Result:** the assertCondition so it can be used to externally to break execution flow if desired.

  **Call form `SDLTest_AssertCheck`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_assert.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-75)

  Source: [SDL_test_assert.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-59) · [LMX description: platform_extra_sdl3.lmx:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4535) · [SDL_test_assert.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-67) · [LMX description: platform_extra_sdl3.lmx:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4535)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3c360ed11dedcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_AssertPass`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_878c41950e712463)

  Explicitly pass without checking an assertion condition. Updates assertion counter.

  **Call form `SDLTest_AssertPass`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_assert.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-101)

  Source: [SDL_test_assert.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-69) · [LMX description: platform_extra_sdl3.lmx:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4536) · [SDL_test_assert.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-74) · [LMX description: platform_extra_sdl3.lmx:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_878c41950e712463).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/code.lm2#L3618)

  Converts the current assert summary state to a test result.

  **Result:** TEST_RESULT_PASSED, TEST_RESULT_FAILED, or TEST_RESULT_NO_ASSERT

  **Call shape [`SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/code.lm2#L3618):**

  ```lm2
  code\test\sdl\SDLTest_AssertSummaryToTestResult()
  ```

  <a id="worked-capi_032d2e792e125afa"></a>
  **LMX example · `SDLTest_AssertSummaryToTestResult`**

  Compare the result of `SDLTest_AssertSummaryToTestResult` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := code\test\sdl\SDLTest_AssertSummaryToTestResult()
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Converts the current assert state into a test result

  </details>

  **C implementation:** [SDL_test_assert.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-144)

  Source: [SDL_test_assert.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-141) · [SDL_test_assert.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-86) · [LMX adapter: code.lm2:3611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3611)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_032d2e792e125afa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3656)

  Logs summary of all assertions (total, pass, fail) since last reset as INFO or ERROR.

  **Call shape [`SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3656):**

  ```lm2
  code\test\sdl\SDLTest_LogAssertSummary()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Logs summary of all assertions (total, pass, fail) since last reset
  as INFO (failed==0) or ERROR (failed > 0).

  </details>

  **C implementation:** [SDL_test_assert.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-130)

  Source: [SDL_test_assert.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-126) · [SDL_test_assert.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-81) · [LMX adapter: code.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3639)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fd6a6eee46c1162).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3668)

  Resets the assert summary counters to zero.

  **Call shape [`SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3668):**

  ```lm2
  code\test\sdl\SDLTest_ResetAssertSummary()
  ```

  **C implementation:** [SDL_test_assert.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-120)

  Source: [SDL_test_assert.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-76) · [LMX adapter: code.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3639) · [SDL_test_assert.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-79) · [LMX adapter: code.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3639)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_231e6af9d127d00e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-execution"></a>
## Test execution

A runner connects setup, individual assertions and the run result.

### Test windows and output

Supporting methods display results and information in a test application.

| Arguments | Meaning and use |
| --- | --- |
| `renderer`, `window`, `textwin` | SDL renderer/window or text-window object to create, update or destroy. |
| `x`, `y`, `w`, `h`, `usedHeight` | Output coordinates and dimensions in pixels; `usedHeight` receives the height used. |
| `c`, `s`, `text`, `len` | Character or text to draw; `len` bounds the input byte count. |
| `fmt`, `varargs` | Format string and substituted values. |

- [`code\test\SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/code.lm2#L3644)

  Cleanup textures used by font drawing functions.

  **Call shape [`SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/code.lm2#L3644):**

  ```lm2
  code\test\sdl\SDLTest_CleanupTextDrawing()
  ```

  **C implementation:** [SDL_test_font.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-157)

  Source: [SDL_test_font.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-158) · [LMX adapter: code.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3639) · [SDL_test_font.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-161) · [LMX adapter: code.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3639)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2e7cf43a401cc8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/code.lm2#L3441)

  Draws various window information (position, size, etc.) to the renderer.

  **Call shape [`SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/code.lm2#L3441):**

  ```lm2
  code\test\sdl\SDLTest_CommonDrawWindowInfo(input_renderer input_window input_usedHeight)
  ```

  **C implementation:** [SDL_test_common.c:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-2792)

  Source: [SDL_test_common.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-277) · [LMX adapter: code.lm2:3432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3432) · [SDL_test_common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-285) · [LMX adapter: code.lm2:3432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3432)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dff39573fe2b6e2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/code.lm2#L3410)

  Draw a string in the currently set font.

  **Result:** true on success, false on failure.

  **Call shape [`SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/code.lm2#L3410):**

  ```lm2
  code\test\sdl\SDLTest_DrawCharacter(input_renderer input_x input_y input_c)
  ```

  **C implementation:** [SDL_test_font.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-27)

  Source: [SDL_test_font.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-47) · [LMX adapter: code.lm2:3398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3398) · [SDL_test_font.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-57) · [LMX adapter: code.lm2:3398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3398)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55df08411ca6dffc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_DrawString`](../../docs/core_catalog/bindings/code.lm2#L3427)

  Draw a UTF-8 string in the currently set font.

  **Result:** true on success, false on failure.

  **Call shape [`SDLTest_DrawString`](../../docs/core_catalog/bindings/code.lm2#L3427):**

  ```lm2
  code\test\sdl\SDLTest_DrawString(input_renderer input_x input_y input_s)
  ```

  <a id="worked-capi_052cd529e09f7567"></a>
  **LMX example · `SDLTest_DrawString`**

  Record the answer from `SDLTest_DrawString` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := code\test\sdl\SDLTest_DrawString(renderer x y s)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  The font currently only supports characters in the Basic Latin and Latin-1 Supplement sets.

  </details>

  **C implementation:** [SDL_test_font.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-35)

  Source: [SDL_test_font.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-59) · [LMX adapter: code.lm2:3415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3415) · [SDL_test_font.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-71) · [LMX adapter: code.lm2:3415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3415)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_052cd529e09f7567).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowAddText`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_534eff25bb3d12b2)

  Add text to a multi-line text output window

  **Call form `SDLTest_TextWindowAddText`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  Adds UTF-8 text to the end of the current text. The newline character starts a
  new line of text. The backspace character deletes the last character or, if the
  line is empty, deletes the line and goes to the end of the previous line.

  ...  additional parameters matching % tokens in the `fmt` string, if any

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_font.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-74)

  Source: [SDL_test_font.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-110) · [LMX description: platform_extra_sdl3.lmx:4607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4607) · [SDL_test_font.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-123) · [LMX description: platform_extra_sdl3.lmx:4607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4607)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_534eff25bb3d12b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/code.lm2#L3381)

  Add text to a multi-line text output window

  **Call shape [`SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/code.lm2#L3381):**

  ```lm2
  code\test\sdl\SDLTest_TextWindowAddTextWithLength(input_textwin input_text input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Adds UTF-8 text to the end of the current text. The newline character starts a
  new line of text. The backspace character deletes the last character or, if the
  line is empty, deletes the line and goes to the end of the previous line.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_font.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-86)

  Source: [SDL_test_font.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-125) · [LMX adapter: code.lm2:3372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3372) · [SDL_test_font.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-138) · [LMX adapter: code.lm2:3372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3372)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27141d3aae5d8b44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/code.lm2#L3771)

  Clear the text in a multi-line text output window

  **Call shape [`SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/code.lm2#L3771):**

  ```lm2
  code\test\sdl\SDLTest_TextWindowClear(input_textwin)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_font.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-135)

  Source: [SDL_test_font.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-140) · [LMX adapter: code.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3766) · [SDL_test_font.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-147) · [LMX adapter: code.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3766)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5714a2aea1dc11d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/code.lm2#L3020)

  Create a multi-line text output window

  **Result:** the new window, or NULL on failure.

  **Call shape [`SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/code.lm2#L3020):**

  ```lm2
  code\test\sdl\SDLTest_TextWindowCreate(input_x input_y input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_font.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-40)

  Source: [SDL_test_font.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-84) · [LMX adapter: code.lm2:3010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3010) · [SDL_test_font.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-96) · [LMX adapter: code.lm2:3010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3010)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e3e961b3cd4aa7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/code.lm2#L3777)

  Free the storage associated with a multi-line text output window

  **Call shape [`SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/code.lm2#L3777):**

  ```lm2
  code\test\sdl\SDLTest_TextWindowDestroy(input_textwin)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_font.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-148)

  Source: [SDL_test_font.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-149) · [LMX adapter: code.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3766) · [SDL_test_font.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-156) · [LMX adapter: code.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3766)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ad38e5d8dd34961).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/code.lm2#L3393)

  Display a multi-line text output window

  **Call shape [`SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/code.lm2#L3393):**

  ```lm2
  code\test\sdl\SDLTest_TextWindowDisplay(input_textwin input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function should be called every frame to display the text

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_font.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-62)

  Source: [SDL_test_font.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-98) · [LMX adapter: code.lm2:3386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3386) · [SDL_test_font.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-108) · [LMX adapter: code.lm2:3386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3386)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1bc7e26e18f91b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Test execution organization

A runner defines the start, execution and completion of a set of checks.

| Arguments | Meaning and use |
| --- | --- |
| `state`, `argc`, `argv`, `argv0`, `flags`, `index`, `options` | SDLTest state, command line and run settings; `index` selects an argument, and `flags` selects SDL subsystems. |
| `runner`, `testSuites` | Created test runner and suite array used to configure it. |
| `event`, `done` | Event being processed; `done` receives the loop-completion flag. |
| `actual`, `size_actual`, `reference`, `size_reference`, `surface`, `referenceSurface`, `allowable_error` | Actual/reference data or surfaces; memory sizes are bytes, and `allowable_error` bounds pixel-comparison error. |
| `crcContext`, `mdContext`, `inBuf`, `inLen`, `crc32` | CRC32/MD5 state, an `inLen`-byte input chunk and CRC32 output. `Md5Final` writes the digest field of its context. |
| `fmt`, `varargs`, `priority`, `prefix`, `buffer`, `size`, `length` | Log format/values, message priority, prefix and input buffer. `LogEscapedString` reads `size` bytes; `GenerateRunSeed` takes requested `length`. |

- [`code\test\SDLTest_CommonArg`](../../docs/core_catalog/bindings/code.lm2#L3258)

  Process one common argument.

  **Result:** the number of arguments processed (i.e. 1 for --fullscreen, 2 for --video [videodriver], or -1 on error.

  **Call shape [`SDLTest_CommonArg`](../../docs/core_catalog/bindings/code.lm2#L3258):**

  ```lm2
  code\test\sdl\SDLTest_CommonArg(input_state input_index)
  ```

  **C implementation:** [SDL_test_common.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-784)

  Source: [SDL_test_common.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-195) · [LMX adapter: code.lm2:3249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3249) · [SDL_test_common.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-203) · [LMX adapter: code.lm2:3249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3249)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0eb5d86c8958a162).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/code.lm2#L3497)

  Parse command line parameters and create common state.

  **Result:** a newly allocated common state object.

  **Call shape [`SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/code.lm2#L3497):**

  ```lm2
  code\test\sdl\SDLTest_CommonCreateState(input_argv input_flags)
  ```

  **C implementation:** [SDL_test_common.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-701)

  Source: [SDL_test_common.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-176) · [LMX adapter: code.lm2:3488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3488) · [SDL_test_common.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-184) · [LMX adapter: code.lm2:3488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3488)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a2388622c76a21d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/code.lm2#L3274)

  Easy argument handling when test app doesn't need any custom args.

  **Result:** false if app should quit, true otherwise.

  **Call shape [`SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/code.lm2#L3274):**

  ```lm2
  code\test\sdl\SDLTest_CommonDefaultArgs(input_state input_argc input_argv)
  ```

  **C implementation:** [SDL_test_common.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-826)

  Source: [SDL_test_common.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-229) · [LMX adapter: code.lm2:3263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3263) · [SDL_test_common.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-238) · [LMX adapter: code.lm2:3263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3263)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d7806a67602cdc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/code.lm2#L3695)

  Free the common state object.

  **Call shape [`SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/code.lm2#L3695):**

  ```lm2
  code\test\sdl\SDLTest_CommonDestroyState(input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You should call SDL_Quit() before calling this function.

  </details>

  **C implementation:** [SDL_test_common.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-779)

  Source: [SDL_test_common.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-186) · [LMX adapter: code.lm2:3690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3690) · [SDL_test_common.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-193) · [LMX adapter: code.lm2:3690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3690)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2eb3a577b3c01e02).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonEvent`](../../docs/core_catalog/bindings/code.lm2#L3288)

  Common event handler for test windows if you use a standard SDL_main.

  **Call shape [`SDLTest_CommonEvent`](../../docs/core_catalog/bindings/code.lm2#L3288):**

  ```lm2
  code\test\sdl\SDLTest_CommonEvent(input_state input_event input_done)
  ```

  **C implementation:** [SDL_test_common.c:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-2749)

  Source: [SDL_test_common.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-249) · [LMX adapter: code.lm2:3279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3279) · [SDL_test_common.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-256) · [LMX adapter: code.lm2:3279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3279)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9efc560d4197637).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/code.lm2#L3302)

  Common event handler for test windows if you use SDL_AppEvent.

  **Result:** Value suitable for returning from SDL_AppEvent().

  **Call shape [`SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/code.lm2#L3302):**

  ```lm2
  code\test\sdl\SDLTest_CommonEventMainCallbacks(input_state input_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does _not_ free anything in `event`.

  </details>

  **C implementation:** [SDL_test_common.c:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-2284)

  Source: [SDL_test_common.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-258) · [LMX adapter: code.lm2:3293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3293) · [SDL_test_common.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-267) · [LMX adapter: code.lm2:3293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3293)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4aacf60c815bd8c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonInit`](../../docs/core_catalog/bindings/code.lm2#L3686)

  Open test window.

  **Result:** true if initialization succeeded, false otherwise

  **Call shape [`SDLTest_CommonInit`](../../docs/core_catalog/bindings/code.lm2#L3686):**

  ```lm2
  code\test\sdl\SDLTest_CommonInit(input_state)
  ```

  **C implementation:** [SDL_test_common.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-1224)

  Source: [SDL_test_common.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-220) · [LMX adapter: code.lm2:3679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3679) · [SDL_test_common.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-227) · [LMX adapter: code.lm2:3679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3679)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc8631eacfd90776).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/code.lm2#L3244)

  Logs command line usage info.

  **Call shape [`SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/code.lm2#L3244):**

  ```lm2
  code\test\sdl\SDLTest_CommonLogUsage(input_state input_argv0 input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This logs the appropriate command line options for the subsystems in use
  plus other common options, and then any application-specific options.
  This uses the SDL_Log() function and splits up output to be friendly to
  80-character-wide terminals.

  </details>

  **C implementation:** [SDL_test_common.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-801)

  Source: [SDL_test_common.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-206) · [LMX adapter: code.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3234) · [SDL_test_common.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-218) · [LMX adapter: code.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3234)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d44d51384f1df75d).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CommonQuit`](../../docs/core_catalog/bindings/code.lm2#L3701)

  Close test window.

  **Call shape [`SDLTest_CommonQuit`](../../docs/core_catalog/bindings/code.lm2#L3701):**

  ```lm2
  code\test\sdl\SDLTest_CommonQuit(input_state)
  ```

  **C implementation:** [SDL_test_common.c:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-2756)

  Source: [SDL_test_common.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-269) · [LMX adapter: code.lm2:3690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3690) · [SDL_test_common.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-275) · [LMX adapter: code.lm2:3690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3690)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bf716d27bc91e1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CompareMemory`](../../docs/core_catalog/bindings/code.lm2#L3214)

  Compares 2 memory blocks for equality

  **Result:** 0 if the left and right memory block are equal, non-zero if they are non-equal.

  **Call shape [`SDLTest_CompareMemory`](../../docs/core_catalog/bindings/code.lm2#L3214):**

  ```lm2
  code\test\sdl\SDLTest_CompareMemory(input_actual input_size_actual input_reference input_size_reference)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_compare.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=en#line-250)

  Source: [SDL_test_compare.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=en#line-57) · [LMX adapter: code.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3201) · [SDL_test_compare.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=en#line-69) · [LMX adapter: code.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3201)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9df95b6f10054b30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/code.lm2#L3458)

  Compares a surface and with reference image data for equality

  **Result:** 0 if comparison succeeded, >0 (=number of pixels for which the comparison failed) if comparison failed, -1 if any of the surfaces were NULL, -2 if the surface sizes differ.

  **Call shape [`SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/code.lm2#L3458):**

  ```lm2
  code\test\sdl\SDLTest_CompareSurfaces(input_surface input_referenceSurface input_allowable_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compare surfaces

  </details>

  **C implementation:** [SDL_test_compare.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=en#line-37)

  Source: [SDL_test_compare.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=en#line-36) · [SDL_test_compare.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=en#line-45) · [LMX adapter: code.lm2:3446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3446)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29618459b4e77723).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/code.lm2#L3467)

  **Call shape [`SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/code.lm2#L3467):**

  ```lm2
  code\test\sdl\SDLTest_CompareSurfacesIgnoreTransparentPixels(input_surface input_referenceSurface input_allowable_error)
  ```

  **C implementation:** [SDL_test_compare.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=en#line-142)

  Source: [SDL_test_compare.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=en#line-55) · [LMX adapter: code.lm2:3446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3446) · [SDL_test_compare.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5334caecdb104eb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/code.lm2#L3342)

  calculate a crc32 from a data block

  **Result:** true on success or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/code.lm2#L3342):**

  ```lm2
  code\test\sdl\SDLTest_Crc32Calc(input_crcContext input_inBuf input_inLen input_crc32)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Complete CRC32 calculation on a memory block

  </details>

  **C implementation:** [SDL_test_crc32.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-68)

  Source: [SDL_test_crc32.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-67) · [SDL_test_crc32.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-84) · [LMX adapter: code.lm2:3329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3329)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f67edca75a42f74a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/code.lm2#L3351)

  Include memory block in crc

  **Call shape [`SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/code.lm2#L3351):**

  ```lm2
  code\test\sdl\SDLTest_Crc32CalcBuffer(input_crcContext input_inBuf input_inLen input_crc32)
  ```

  **C implementation:** [SDL_test_crc32.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-123)

  Source: [SDL_test_crc32.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-121) · [SDL_test_crc32.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-101) · [LMX adapter: code.lm2:3329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3329)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dba0018fdad40a93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/code.lm2#L3316)

  Finish crc calculation

  **Call shape [`SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/code.lm2#L3316):**

  ```lm2
  code\test\sdl\SDLTest_Crc32CalcEnd(input_crcContext input_crc32)
  ```

  **C implementation:** [SDL_test_crc32.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-105)

  Source: [SDL_test_crc32.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-103) · [SDL_test_crc32.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-100) · [LMX adapter: code.lm2:3307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3307)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5bede672c19dfef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/code.lm2#L3324)

  Same routine broken down into three steps

  **Call shape [`SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/code.lm2#L3324):**

  ```lm2
  code\test\sdl\SDLTest_Crc32CalcStart(input_crcContext input_crc32)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start crc calculation

  </details>

  **C implementation:** [SDL_test_crc32.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-87)

  Source: [SDL_test_crc32.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-85) · [SDL_test_crc32.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-98) · [LMX adapter: code.lm2:3307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3307)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ad3821105a8651e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32Done`](../../docs/core_catalog/bindings/code.lm2#L3713)

  clean up CRC context

  **Result:** true on success or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDLTest_Crc32Done`](../../docs/core_catalog/bindings/code.lm2#L3713):**

  ```lm2
  code\test\sdl\SDLTest_Crc32Done(input_crcContext)
  ```

  <a id="worked-capi_b7e4be03eb413e17"></a>
  **LMX example · `SDLTest_Crc32Done`**

  Record the answer from `SDLTest_Crc32Done` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := code\test\sdl\SDLTest_Crc32Done(crcContext)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [SDL_test_crc32.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-153)

  Source: [SDL_test_crc32.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-103) · [LMX adapter: code.lm2:3706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3706) · [SDL_test_crc32.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-113) · [LMX adapter: code.lm2:3706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3706)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7e4be03eb413e17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Crc32Init`](../../docs/core_catalog/bindings/code.lm2#L3720)

  Initialize the CRC context

  **Result:** true on success or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDLTest_Crc32Init`](../../docs/core_catalog/bindings/code.lm2#L3720):**

  ```lm2
  code\test\sdl\SDLTest_Crc32Init(input_crcContext)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: The function initializes the crc table required for all crc calculations.

  Used by the test execution component.
  Original source code contributed by A. Schiffler for GSOC project.

  </details>

  **C implementation:** [SDL_test_crc32.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-30)

  Source: [SDL_test_crc32.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-22) · [SDL_test_crc32.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-71) · [LMX adapter: code.lm2:3706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3706)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94bbf4b3f87526f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3229)

  Create a new test suite runner, that will execute the given test suites. It will register the harness cli arguments to the common SDL state.

  **Result:** the test run result: 0 when all tests passed, 1 if any tests failed.

  **Call shape [`SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3229):**

  ```lm2
  code\test\sdl\SDLTest_CreateTestSuiteRunner(input_state input_testSuites)
  ```

  **C implementation:** [SDL_test_harness.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=en#line-821)

  Source: [SDL_test_harness.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-117) · [LMX adapter: code.lm2:3219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3219) · [SDL_test_harness.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-126) · [LMX adapter: code.lm2:3219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3219)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78dc7a18ef3c421a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3761)

  Destroy a test suite runner. It will unregister the harness cli arguments to the common SDL state.

  **Call shape [`SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3761):**

  ```lm2
  code\test\sdl\SDLTest_DestroyTestSuiteRunner(input_runner)
  ```

  **C implementation:** [SDL_test_harness.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=en#line-856)

  Source: [SDL_test_harness.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-128) · [LMX adapter: code.lm2:3756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3756) · [SDL_test_harness.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-134) · [LMX adapter: code.lm2:3756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3756)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87eaf041a0d1cdba).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3752)

  Execute a test suite, using the configured run seed, execution key, filter, etc.

  **Result:** the test run result: 0 when all tests passed, 1 if any tests failed.

  Test run result; 0 when all tests passed, 1 if any tests failed.

  **Call shape [`SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3752):**

  ```lm2
  code\test\sdl\SDLTest_ExecuteTestSuiteRunner(input_runner)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute a test suite using the given run seed and execution key.

  The filter string is matched to the suite name (full comparison) to select a single suite,
  or if no suite matches, it is matched to the test names (full comparison) to select a single test.

  </details>

  **C implementation:** [SDL_test_harness.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=en#line-357)

  Source: [SDL_test_harness.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=en#line-347) · [SDL_test_harness.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-136) · [LMX adapter: code.lm2:3744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3744)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_235cfe5d075ccde0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/code.lm2#L3483)

  Generates a random run seed string for the harness. The generated seed will contain alphanumeric characters (0-9A-Z).

  **Result:** A null-terminated seed string and equal to the in put buffer on success, NULL on failure

  **Call shape [`SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/code.lm2#L3483):**

  ```lm2
  code\test\sdl\SDLTest_GenerateRunSeed(input_buffer input_length)
  ```

  **C implementation:** [SDL_test_harness.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=en#line-68)

  Source: [SDL_test_harness.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-101) · [LMX adapter: code.lm2:3472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3472) · [SDL_test_harness.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-110) · [LMX adapter: code.lm2:3472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3472)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d531324085bc83c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Log`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87075ec1a955b8e4)

  Prints given message with a timestamp in the TEST category and INFO priority.

  **Call form `SDLTest_Log`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_log.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=en#line-109)

  Source: [SDL_test_log.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-53) · [LMX description: platform_extra_sdl3.lmx:4567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4567) · [SDL_test_log.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-58) · [LMX description: platform_extra_sdl3.lmx:4567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4567)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87075ec1a955b8e4).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_LogAllocations`](../../docs/core_catalog/bindings/code.lm2#L3650)

  Print a log of any outstanding allocations

  **Call shape [`SDLTest_LogAllocations`](../../docs/core_catalog/bindings/code.lm2#L3650):**

  ```lm2
  code\test\sdl\SDLTest_LogAllocations()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This can be called after SDL_Quit()

  </details>

  **C implementation:** [SDL_test_memory.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=en#line-359)

  Source: [SDL_test_memory.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-53) · [LMX adapter: code.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3639) · [SDL_test_memory.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-58) · [LMX adapter: code.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3639)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2db9bcc188efc32).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_LogError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b0fb5171c651842)

  Prints given message with a timestamp in the TEST category and the ERROR priority.

  **Call form `SDLTest_LogError`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_log.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=en#line-121)

  Source: [SDL_test_log.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-70) · [LMX description: platform_extra_sdl3.lmx:4570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4570) · [SDL_test_log.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-75) · [LMX description: platform_extra_sdl3.lmx:4570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4570)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b0fb5171c651842).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/code.lm2#L3196)

  Prints given prefix and buffer. Non-printible characters in the raw data are substituted by printible alternatives.

  **Call shape [`SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/code.lm2#L3196):**

  ```lm2
  code\test\sdl\SDLTest_LogEscapedString(input_prefix input_buffer input_size)
  ```

  **C implementation:** [SDL_test_log.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=en#line-139)

  Source: [SDL_test_log.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-60) · [LMX adapter: code.lm2:3186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3186) · [SDL_test_log.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-68) · [LMX adapter: code.lm2:3186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3186)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_972012bd5d51e978).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_LogMessage`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0125dc42f7663f47)

  Prints given message with a timestamp in the TEST category and given priority.

  **Call form `SDLTest_LogMessage`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_log.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=en#line-97)

  Source: [SDL_test_log.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-45) · [LMX description: platform_extra_sdl3.lmx:4572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4572) · [SDL_test_log.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-51) · [LMX description: platform_extra_sdl3.lmx:4572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4572)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0125dc42f7663f47).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Md5Final`](../../docs/core_catalog/bindings/code.lm2#L3732)

  complete digest computation

  **Call shape [`SDLTest_Md5Final`](../../docs/core_catalog/bindings/code.lm2#L3732):**

  ```lm2
  code\test\sdl\SDLTest_Md5Final(input_mdContext)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The routine MD5Final terminates the message-digest computation and
  ends with the desired message digest in mdContext->digest[0...15].

  </details>

  **C implementation:** [SDL_test_md5.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-186)

  Source: [SDL_test_md5.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-181) · [SDL_test_md5.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_md5.h&lang=en#line-105) · [LMX adapter: code.lm2:3725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3725)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd210fd4eb079d50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Md5Init`](../../docs/core_catalog/bindings/code.lm2#L3739)

  initialize the context

  **Call shape [`SDLTest_Md5Init`](../../docs/core_catalog/bindings/code.lm2#L3739):**

  ```lm2
  code\test\sdl\SDLTest_Md5Init(input_mdContext)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The routine MD5Init initializes the message-digest context
  mdContext. All fields are set to zero.

  </details>

  **C implementation:** [SDL_test_md5.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-111)

  Source: [SDL_test_md5.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-106) · [SDL_test_md5.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_md5.h&lang=en#line-80) · [LMX adapter: code.lm2:3725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3725)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7a46637a19e82b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_Md5Update`](../../docs/core_catalog/bindings/code.lm2#L3367)

  update digest from variable length data

  **Call shape [`SDLTest_Md5Update`](../../docs/core_catalog/bindings/code.lm2#L3367):**

  ```lm2
  code\test\sdl\SDLTest_Md5Update(input_mdContext input_inBuf input_inLen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The routine MD5Update updates the message-digest context to
  account for the presence of each of the characters inBuf[0..inLen-1]
  in the message whose digest is being computed.

  </details>

  **C implementation:** [SDL_test_md5.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-134)

  Source: [SDL_test_md5.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-128) · [SDL_test_md5.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_md5.h&lang=en#line-91) · [LMX adapter: code.lm2:3356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3356)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4414471d7655621c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_PrintEvent`](../../docs/core_catalog/bindings/code.lm2#L3787)

  Print the details of an event.

  **Call shape [`SDLTest_PrintEvent`](../../docs/core_catalog/bindings/code.lm2#L3787):**

  ```lm2
  code\test\sdl\SDLTest_PrintEvent(input_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is automatically called by SDLTest_CommonEvent() as needed.

  </details>

  **C implementation:** [SDL_test_common.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-1656)

  Source: [SDL_test_common.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-240) · [LMX adapter: code.lm2:3782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3782) · [SDL_test_common.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-247) · [LMX adapter: code.lm2:3782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3782)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7410e463c123a179).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/code.lm2#L3662)

  Fill allocations with random data

  **Call shape [`SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/code.lm2#L3662):**

  ```lm2
  code\test\sdl\SDLTest_RandFillAllocations()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This implicitly calls SDLTest_TrackAllocations()

  </details>

  **C implementation:** [SDL_test_memory.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=en#line-352)

  Source: [SDL_test_memory.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-46) · [LMX adapter: code.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3639) · [SDL_test_memory.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-51) · [LMX adapter: code.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3639)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce71b6d798558c19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/code.lm2#L3674)

  Start tracking SDL memory allocations

  **Call shape [`SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/code.lm2#L3674):**

  ```lm2
  code\test\sdl\SDLTest_TrackAllocations()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This should be called before any other SDL functions for complete tracking coverage

  </details>

  **C implementation:** [SDL_test_memory.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=en#line-289)

  Source: [SDL_test_memory.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-39) · [LMX adapter: code.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3639) · [SDL_test_memory.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-44) · [LMX adapter: code.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3639)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a37389a2b736f927).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Test data and randomized inputs

Generators prepare assertion values and exercise different input cases.

| Arguments | Meaning and use |
| --- | --- |
| `execKey` | Generator seed for reproducible test inputs. |
| `size`, `maxLength` | Exact or maximum generated ASCII-string length. |
| `min`, `max`, `boundary1`, `boundary2`, `validDomain` | Numeric bounds. `validDomain` selects boundary values inside the interval or adjacent values outside it. |

- [`code\test\SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/code.lm2#L2993)

  Initializes the fuzzer for a test

  **Call shape [`SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/code.lm2#L2993):**

  ```lm2
  code\test\sdl\SDLTest_FuzzerInit(input_execKey)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: doxygen documentation markup for functions is in the header file.

  </details>

  **C implementation:** [SDL_test_fuzzer.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-46)

  Source: [SDL_test_fuzzer.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-42) · [SDL_test_fuzzer.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-54) · [LMX adapter: code.lm2:2988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2988)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7eb5d3177373864c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/code.lm2#L3625)

  Get the invocation count for the fuzzer since last ...FuzzerInit.

  **Result:** the invocation count.

  **Call shape [`SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/code.lm2#L3625):**

  ```lm2
  code\test\sdl\SDLTest_GetFuzzerInvocationCount()
  ```

  **C implementation:** [SDL_test_fuzzer.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-52)

  Source: [SDL_test_fuzzer.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-358) · [LMX adapter: code.lm2:3611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3611) · [SDL_test_fuzzer.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-363) · [LMX adapter: code.lm2:3611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3611)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19643ae878f58e1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/code.lm2#L3636)

  Generates random null-terminated string. The minimum length for the string is 1 character, maximum length for the string is 255 characters and it can contain ASCII characters from 32 to 126.

  **Result:** a newly allocated random string; or NULL if length was invalid or string could not be allocated.

  **Call shape [`SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/code.lm2#L3636):**

  ```lm2
  code\test\sdl\SDLTest_RandomAsciiString()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: Returned string needs to be deallocated.

  </details>

  **C implementation:** [SDL_test_fuzzer.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-449)

  Source: [SDL_test_fuzzer.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-321) · [LMX adapter: code.lm2:3628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3628) · [SDL_test_fuzzer.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-330) · [LMX adapter: code.lm2:3628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3628)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7d2a7726f9edcfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/code.lm2#L3045)

  Generates random null-terminated string. The length for the string is defined by the size parameter. String can contain ASCII characters from 32 to 126.

  **Result:** a newly allocated random string; or NULL if size was invalid or string could not be allocated.

  **Call shape [`SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/code.lm2#L3045):**

  ```lm2
  code\test\sdl\SDLTest_RandomAsciiStringOfSize(input_size)
  ```

  <a id="worked-capi_95221ea3ce7337ef"></a>
  **LMX example · `SDLTest_RandomAsciiStringOfSize`**

  Save the address returned by `SDLTest_RandomAsciiStringOfSize` and check it before accessing the data.

  ```lm2
  @char: address := code\test\sdl\SDLTest_RandomAsciiStringOfSize(size)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Note: Returned string needs to be deallocated.

  </details>

  **C implementation:** [SDL_test_fuzzer.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-470)

  Source: [SDL_test_fuzzer.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-345) · [LMX adapter: code.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3037) · [SDL_test_fuzzer.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-356) · [LMX adapter: code.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3037)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95221ea3ce7337ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/code.lm2#L3033)

  Generates random null-terminated string. The maximum length for the string is defined by the maxLength parameter. String can contain ASCII characters from 32 to 126.

  **Result:** a newly allocated random string; or NULL if maxLength was invalid or string could not be allocated.

  **Call shape [`SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/code.lm2#L3033):**

  ```lm2
  code\test\sdl\SDLTest_RandomAsciiStringWithMaximumLength(input_maxLength)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: Returned string needs to be deallocated.

  </details>

  **C implementation:** [SDL_test_fuzzer.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-454)

  Source: [SDL_test_fuzzer.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-332) · [LMX adapter: code.lm2:3025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3025) · [SDL_test_fuzzer.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-343) · [LMX adapter: code.lm2:3025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3025)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c24a04c3f96b517).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomDouble`](../../docs/core_catalog/bindings/code.lm2#L3587)

  **Result:** a random double.

  **Call shape [`SDLTest_RandomDouble`](../../docs/core_catalog/bindings/code.lm2#L3587):**

  ```lm2
  code\test\sdl\SDLTest_RandomDouble()
  ```

  **C implementation:** [SDL_test_fuzzer.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-434)

  Source: [SDL_test_fuzzer.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-134) · [LMX adapter: code.lm2:3581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3581) · [SDL_test_fuzzer.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-138) · [LMX adapter: code.lm2:3581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3581)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d58ec776a8b0d227).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomFloat`](../../docs/core_catalog/bindings/code.lm2#L3602)

  **Result:** a random float.

  **Call shape [`SDLTest_RandomFloat`](../../docs/core_catalog/bindings/code.lm2#L3602):**

  ```lm2
  code\test\sdl\SDLTest_RandomFloat()
  ```

  **C implementation:** [SDL_test_fuzzer.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-414)

  Source: [SDL_test_fuzzer.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-128) · [LMX adapter: code.lm2:3596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3596) · [SDL_test_fuzzer.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-132) · [LMX adapter: code.lm2:3596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3596)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ccc9bdd03e0af11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/code.lm2#L2923)

  Returns integer in range [min, max] (inclusive). Min and max values can be negative values. If Max in smaller than min, then the values are swapped. Min and max are the same value, that value will be returned.

  **Result:** a generated random integer in range

  **Call shape [`SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/code.lm2#L2923):**

  ```lm2
  code\test\sdl\SDLTest_RandomIntegerInRange(input_min input_max)
  ```

  **C implementation:** [SDL_test_fuzzer.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-131)

  Source: [SDL_test_fuzzer.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-308) · [LMX adapter: code.lm2:2914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2914) · [SDL_test_fuzzer.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-319) · [LMX adapter: code.lm2:2914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2914)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e01639aad3e018a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint16`](../../docs/core_catalog/bindings/code.lm2#L3508)

  Returns a random Sint16

  **Result:** a generated signed integer

  **Call shape [`SDLTest_RandomSint16`](../../docs/core_catalog/bindings/code.lm2#L3508):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint16()
  ```

  **C implementation:** [SDL_test_fuzzer.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-78)

  Source: [SDL_test_fuzzer.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-83) · [LMX adapter: code.lm2:3501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3501) · [SDL_test_fuzzer.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-88) · [LMX adapter: code.lm2:3501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3501)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_991ede5a172d6200).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3062)

  Returns a random boundary value for Sint16 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or SINT16_MIN with error set

  **Call shape [`SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3062):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint16BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Usage examples:
  RandomSint16BoundaryValue(-10, 20, true) returns -11, -10, 19 or 20
  RandomSint16BoundaryValue(-100, -10, false) returns -101 or -9
  RandomSint16BoundaryValue(SINT16_MIN, 99, false) returns 100
  RandomSint16BoundaryValue(SINT16_MIN, SINT16_MAX, false) returns SINT16_MIN (== error value) with error set

  </details>

  **C implementation:** [SDL_test_fuzzer.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-374)

  Source: [SDL_test_fuzzer.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-245) · [LMX adapter: code.lm2:3050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3050) · [SDL_test_fuzzer.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-264) · [LMX adapter: code.lm2:3050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3050)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3f94c7abdc0e565).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint32`](../../docs/core_catalog/bindings/code.lm2#L3518)

  Returns a random integer

  **Result:** a generated integer

  **Call shape [`SDLTest_RandomSint32`](../../docs/core_catalog/bindings/code.lm2#L3518):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint32()
  ```

  **C implementation:** [SDL_test_fuzzer.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-92)

  Source: [SDL_test_fuzzer.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-90) · [LMX adapter: code.lm2:3511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3511) · [SDL_test_fuzzer.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-95) · [LMX adapter: code.lm2:3511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3511)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82260a6eff307f9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3079)

  Returns a random boundary value for Sint32 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or SINT32_MIN with error set

  **Call shape [`SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3079):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint32BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Usage examples:
  RandomSint32BoundaryValue(-10, 20, true) returns -11, -10, 19 or 20
  RandomSint32BoundaryValue(-100, -10, false) returns -101 or -9
  RandomSint32BoundaryValue(SINT32_MIN, 99, false) returns 100
  RandomSint32BoundaryValue(SINT32_MIN, SINT32_MAX, false) returns SINT32_MIN (== error value)

  </details>

  **C implementation:** [SDL_test_fuzzer.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-384)

  Source: [SDL_test_fuzzer.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-266) · [LMX adapter: code.lm2:3067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3067) · [SDL_test_fuzzer.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-285) · [LMX adapter: code.lm2:3067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3067)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22c6750471a01a2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint64`](../../docs/core_catalog/bindings/code.lm2#L3528)

  Returns random Sint64.

  **Result:** a generated signed integer

  **Call shape [`SDLTest_RandomSint64`](../../docs/core_catalog/bindings/code.lm2#L3528):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint64()
  ```

  **C implementation:** [SDL_test_fuzzer.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-115)

  Source: [SDL_test_fuzzer.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-111) · [LMX adapter: code.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3521) · [SDL_test_fuzzer.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-116) · [LMX adapter: code.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3521)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03b36cf3170d0916).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3096)

  Returns a random boundary value for Sint64 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or SINT64_MIN with error set

  **Call shape [`SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3096):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint64BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Usage examples:
  RandomSint64BoundaryValue(-10, 20, true) returns -11, -10, 19 or 20
  RandomSint64BoundaryValue(-100, -10, false) returns -101 or -9
  RandomSint64BoundaryValue(SINT64_MIN, 99, false) returns 100
  RandomSint64BoundaryValue(SINT64_MIN, SINT64_MAX, false) returns SINT64_MIN (== error value) and error set

  </details>

  **C implementation:** [SDL_test_fuzzer.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-399)

  Source: [SDL_test_fuzzer.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-287) · [LMX adapter: code.lm2:3084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3084) · [SDL_test_fuzzer.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-306) · [LMX adapter: code.lm2:3084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3084)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b63dffe26f94270).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint8`](../../docs/core_catalog/bindings/code.lm2#L3538)

  Returns a random Sint8

  **Result:** a generated signed integer

  **Call shape [`SDLTest_RandomSint8`](../../docs/core_catalog/bindings/code.lm2#L3538):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint8()
  ```

  **C implementation:** [SDL_test_fuzzer.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-64)

  Source: [SDL_test_fuzzer.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-69) · [LMX adapter: code.lm2:3531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3531) · [SDL_test_fuzzer.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-74) · [LMX adapter: code.lm2:3531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3531)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c10a893abba7a8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3113)

  Returns a random boundary value for Sint8 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or SINT8_MIN with error set

  **Call shape [`SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3113):**

  ```lm2
  code\test\sdl\SDLTest_RandomSint8BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Usage examples:
  RandomSint8BoundaryValue(-10, 20, true) returns -11, -10, 19 or 20
  RandomSint8BoundaryValue(-100, -10, false) returns -101 or -9
  RandomSint8BoundaryValue(SINT8_MIN, 99, false) returns 100
  RandomSint8BoundaryValue(SINT8_MIN, SINT8_MAX, false) returns SINT8_MIN (== error value) with error set

  </details>

  **C implementation:** [SDL_test_fuzzer.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-364)

  Source: [SDL_test_fuzzer.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-224) · [LMX adapter: code.lm2:3101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3101) · [SDL_test_fuzzer.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-243) · [LMX adapter: code.lm2:3101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff07f46909ec47c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint16`](../../docs/core_catalog/bindings/code.lm2#L3548)

  Returns a random Uint16

  **Result:** a generated integer

  **Call shape [`SDLTest_RandomUint16`](../../docs/core_catalog/bindings/code.lm2#L3548):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint16()
  ```

  **C implementation:** [SDL_test_fuzzer.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-71)

  Source: [SDL_test_fuzzer.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-76) · [LMX adapter: code.lm2:3541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3541) · [SDL_test_fuzzer.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-81) · [LMX adapter: code.lm2:3541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3541)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af4c621b2151c65b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3130)

  Returns a random boundary value for Uint16 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or 0 with error set

  **Call shape [`SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3130):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint16BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Usage examples:
  RandomUint16BoundaryValue(10, 20, true) returns 10, 11, 19 or 20
  RandomUint16BoundaryValue(1, 20, false) returns 0 or 21
  RandomUint16BoundaryValue(0, 99, false) returns 100
  RandomUint16BoundaryValue(0, 0xFFFF, false) returns 0 (error set)

  </details>

  **C implementation:** [SDL_test_fuzzer.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-247)

  Source: [SDL_test_fuzzer.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-161) · [LMX adapter: code.lm2:3118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3118) · [SDL_test_fuzzer.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-180) · [LMX adapter: code.lm2:3118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b10f5e269c7614f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint32`](../../docs/core_catalog/bindings/code.lm2#L3558)

  Returns a random positive integer

  **Result:** a generated integer

  **Call shape [`SDLTest_RandomUint32`](../../docs/core_catalog/bindings/code.lm2#L3558):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint32()
  ```

  **C implementation:** [SDL_test_fuzzer.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-85)

  Source: [SDL_test_fuzzer.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-97) · [LMX adapter: code.lm2:3551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3551) · [SDL_test_fuzzer.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-102) · [LMX adapter: code.lm2:3551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3551)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86b08295347e6758).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3147)

  Returns a random boundary value for Uint32 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or 0 with error set

  **Call shape [`SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3147):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint32BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Usage examples:
  RandomUint32BoundaryValue(10, 20, true) returns 10, 11, 19 or 20
  RandomUint32BoundaryValue(1, 20, false) returns 0 or 21
  RandomUint32BoundaryValue(0, 99, false) returns 100
  RandomUint32BoundaryValue(0, 0xFFFFFFFF, false) returns 0 (with error set)

  </details>

  **C implementation:** [SDL_test_fuzzer.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-256)

  Source: [SDL_test_fuzzer.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-182) · [LMX adapter: code.lm2:3135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3135) · [SDL_test_fuzzer.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-201) · [LMX adapter: code.lm2:3135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3135)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f55a76a879b4d4f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint64`](../../docs/core_catalog/bindings/code.lm2#L3568)

  Returns random Uint64.

  **Result:** a generated integer

  **Call shape [`SDLTest_RandomUint64`](../../docs/core_catalog/bindings/code.lm2#L3568):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint64()
  ```

  **C implementation:** [SDL_test_fuzzer.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-99)

  Source: [SDL_test_fuzzer.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-104) · [LMX adapter: code.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3561) · [SDL_test_fuzzer.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-109) · [LMX adapter: code.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3561)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1521680e07816c9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3164)

  Returns a random boundary value for Uint64 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or 0 with error set

  **Call shape [`SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3164):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint64BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Usage examples:
  RandomUint64BoundaryValue(10, 20, true) returns 10, 11, 19 or 20
  RandomUint64BoundaryValue(1, 20, false) returns 0 or 21
  RandomUint64BoundaryValue(0, 99, false) returns 100
  RandomUint64BoundaryValue(0, 0xFFFFFFFFFFFFFFFF, false) returns 0 (with error set)

  </details>

  **C implementation:** [SDL_test_fuzzer.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-269)

  Source: [SDL_test_fuzzer.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-203) · [LMX adapter: code.lm2:3152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3152) · [SDL_test_fuzzer.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-222) · [LMX adapter: code.lm2:3152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3152)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f00ff95009c82561).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint8`](../../docs/core_catalog/bindings/code.lm2#L3578)

  Returns a random Uint8

  **Result:** a generated integer

  **Call shape [`SDLTest_RandomUint8`](../../docs/core_catalog/bindings/code.lm2#L3578):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint8()
  ```

  **C implementation:** [SDL_test_fuzzer.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-57)

  Source: [SDL_test_fuzzer.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-62) · [LMX adapter: code.lm2:3571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3571) · [SDL_test_fuzzer.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-67) · [LMX adapter: code.lm2:3571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3571)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23a1e0bdd04f3111).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3181)

  Returns a random boundary value for Uint8 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or 0 with error set

  **Call shape [`SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3181):**

  ```lm2
  code\test\sdl\SDLTest_RandomUint8BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Usage examples:
  RandomUint8BoundaryValue(10, 20, true) returns 10, 11, 19 or 20
  RandomUint8BoundaryValue(1, 20, false) returns 0 or 21
  RandomUint8BoundaryValue(0, 99, false) returns 100
  RandomUint8BoundaryValue(0, 255, false) returns 0 (error set)

  </details>

  **C implementation:** [SDL_test_fuzzer.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-238)

  Source: [SDL_test_fuzzer.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-140) · [LMX adapter: code.lm2:3169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3169) · [SDL_test_fuzzer.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-159) · [LMX adapter: code.lm2:3169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3169)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24ddb31b7e992bc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/code.lm2#L3593)

  **Result:** a random double in range [0.0 - 1.0]

  **Call shape [`SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/code.lm2#L3593):**

  ```lm2
  code\test\sdl\SDLTest_RandomUnitDouble()
  ```

  **C implementation:** [SDL_test_fuzzer.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-429)

  Source: [SDL_test_fuzzer.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-123) · [LMX adapter: code.lm2:3581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3581) · [SDL_test_fuzzer.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-126) · [LMX adapter: code.lm2:3581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3581)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34208470aff74081).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`code\test\SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/code.lm2#L3608)

  **Result:** a random float in range [0.0 - 1.0]

  **Call shape [`SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/code.lm2#L3608):**

  ```lm2
  code\test\sdl\SDLTest_RandomUnitFloat()
  ```

  **C implementation:** [SDL_test_fuzzer.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-409)

  Source: [SDL_test_fuzzer.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-118) · [LMX adapter: code.lm2:3596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3596) · [SDL_test_fuzzer.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-121) · [LMX adapter: code.lm2:3596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3596)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cddbab3691860360).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md)
