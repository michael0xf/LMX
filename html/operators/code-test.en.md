# Program testing

Program testing — the SDL 3 library.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `code.test`.

An assertion compares an observed value with an expectation and records a mismatch. Choose the comparison for the data: numbers, strings, memory and arrays need different checks; a runner combines checks into a test run.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/code.lm2#L2610) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`code.test\SDLTest_Assert`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a163052d2ec9dc)

  Assert that logs and break execution flow on failures.

  **Call form `SDLTest_Assert`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_assert.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-57)

  Source: [SDL_test_assert.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-51) · [LMX description: platform_extra_sdl3.lmx:4534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4534) · [SDL_test_assert.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-57) · [LMX description: platform_extra_sdl3.lmx:4534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4534)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a163052d2ec9dc).

  <a id="reading-method-capi_d8a163052d2ec9dc"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_AssertCheck`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3c360ed11dedcd)

  Assert for test cases that logs but does not break execution flow on failures. Updates assertion counters.

  **Result:** the assertCondition so it can be used to externally to break execution flow if desired.

  **Call form `SDLTest_AssertCheck`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_assert.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-75)

  Source: [SDL_test_assert.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-59) · [LMX description: platform_extra_sdl3.lmx:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4535) · [SDL_test_assert.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-67) · [LMX description: platform_extra_sdl3.lmx:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4535)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3c360ed11dedcd).

  <a id="reading-method-capi_8d3c360ed11dedcd"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_AssertPass`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_878c41950e712463)

  Explicitly pass without checking an assertion condition. Updates assertion counter.

  **Call form `SDLTest_AssertPass`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_assert.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-101)

  Source: [SDL_test_assert.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-69) · [LMX description: platform_extra_sdl3.lmx:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4536) · [SDL_test_assert.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-74) · [LMX description: platform_extra_sdl3.lmx:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_878c41950e712463).

  <a id="reading-method-capi_878c41950e712463"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/code.lm2#L3486)

  Converts the current assert summary state to a test result.

  **Result:** TEST_RESULT_PASSED, TEST_RESULT_FAILED, or TEST_RESULT_NO_ASSERT

  **Call shape [`SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/code.lm2#L3486):**

  ```lm2
  code.test\sdl\SDLTest_AssertSummaryToTestResult()
  ```

  <a id="worked-capi_032d2e792e125afa"></a>
  **LMX example · `SDLTest_AssertSummaryToTestResult`**

  Compare the result of `SDLTest_AssertSummaryToTestResult` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := code.test\sdl\SDLTest_AssertSummaryToTestResult()
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Converts the current assert state into a test result

  </details>

  **C implementation:** [SDL_test_assert.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-144)

  Source: [SDL_test_assert.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-141) · [SDL_test_assert.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-86) · [LMX adapter: code.lm2:3479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3479)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_032d2e792e125afa).

  <a id="reading-method-capi_032d2e792e125afa"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3524)

  Logs summary of all assertions (total, pass, fail) since last reset as INFO or ERROR.

  **Call shape [`SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3524):**

  ```lm2
  code.test\sdl\SDLTest_LogAssertSummary()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Logs summary of all assertions (total, pass, fail) since last reset
  as INFO (failed==0) or ERROR (failed > 0).

  </details>

  **C implementation:** [SDL_test_assert.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-130)

  Source: [SDL_test_assert.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-126) · [SDL_test_assert.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-81) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fd6a6eee46c1162).

  <a id="reading-method-capi_5fd6a6eee46c1162"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3536)

  Resets the assert summary counters to zero.

  **Call shape [`SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/code.lm2#L3536):**

  ```lm2
  code.test\sdl\SDLTest_ResetAssertSummary()
  ```

  **C implementation:** [SDL_test_assert.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_assert.c&lang=en#line-120)

  Source: [SDL_test_assert.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-76) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3507) · [SDL_test_assert.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_assert.h&lang=en#line-79) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_231e6af9d127d00e).

  <a id="reading-method-capi_231e6af9d127d00e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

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

- [`code.test\SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/code.lm2#L3512)

  Cleanup textures used by font drawing functions.

  **Call shape [`SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/code.lm2#L3512):**

  ```lm2
  code.test\sdl\SDLTest_CleanupTextDrawing()
  ```

  **C implementation:** [SDL_test_font.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-157)

  Source: [SDL_test_font.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-158) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3507) · [SDL_test_font.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-161) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2e7cf43a401cc8f).

  <a id="reading-method-capi_b2e7cf43a401cc8f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/code.lm2#L3309)

  Draws various window information (position, size, etc.) to the renderer.

  **Call shape [`SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/code.lm2#L3309):**

  ```lm2
  code.test\sdl\SDLTest_CommonDrawWindowInfo(input_renderer input_window input_usedHeight)
  ```

  **C implementation:** [SDL_test_common.c:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-2792)

  Source: [SDL_test_common.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-277) · [LMX adapter: code.lm2:3300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3300) · [SDL_test_common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-285) · [LMX adapter: code.lm2:3300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3300)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dff39573fe2b6e2e).

  <a id="reading-method-capi_dff39573fe2b6e2e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/code.lm2#L3278)

  Draw a string in the currently set font.

  **Result:** true on success, false on failure.

  **Call shape [`SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/code.lm2#L3278):**

  ```lm2
  code.test\sdl\SDLTest_DrawCharacter(input_renderer input_x input_y input_c)
  ```

  **C implementation:** [SDL_test_font.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-27)

  Source: [SDL_test_font.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-47) · [LMX adapter: code.lm2:3266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3266) · [SDL_test_font.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-57) · [LMX adapter: code.lm2:3266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3266)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55df08411ca6dffc).

  <a id="reading-method-capi_55df08411ca6dffc"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_DrawString`](../../docs/core_catalog/bindings/code.lm2#L3295)

  Draw a UTF-8 string in the currently set font.

  **Result:** true on success, false on failure.

  **Call shape [`SDLTest_DrawString`](../../docs/core_catalog/bindings/code.lm2#L3295):**

  ```lm2
  code.test\sdl\SDLTest_DrawString(input_renderer input_x input_y input_s)
  ```

  <a id="worked-capi_052cd529e09f7567"></a>
  **LMX example · `SDLTest_DrawString`**

  Record the answer from `SDLTest_DrawString` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool code.test\sdl\SDLTest_DrawString(renderer x y s)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  The font currently only supports characters in the Basic Latin and Latin-1 Supplement sets.

  </details>

  **C implementation:** [SDL_test_font.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-35)

  Source: [SDL_test_font.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-59) · [LMX adapter: code.lm2:3283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3283) · [SDL_test_font.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-71) · [LMX adapter: code.lm2:3283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_052cd529e09f7567).

  <a id="reading-method-capi_052cd529e09f7567"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_TextWindowAddText`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_534eff25bb3d12b2)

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

  <a id="reading-method-capi_534eff25bb3d12b2"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/code.lm2#L3249)

  Add text to a multi-line text output window

  **Call shape [`SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/code.lm2#L3249):**

  ```lm2
  code.test\sdl\SDLTest_TextWindowAddTextWithLength(input_textwin input_text input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Adds UTF-8 text to the end of the current text. The newline character starts a
  new line of text. The backspace character deletes the last character or, if the
  line is empty, deletes the line and goes to the end of the previous line.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_font.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-86)

  Source: [SDL_test_font.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-125) · [LMX adapter: code.lm2:3240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3240) · [SDL_test_font.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-138) · [LMX adapter: code.lm2:3240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3240)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27141d3aae5d8b44).

  <a id="reading-method-capi_27141d3aae5d8b44"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/code.lm2#L3639)

  Clear the text in a multi-line text output window

  **Call shape [`SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/code.lm2#L3639):**

  ```lm2
  code.test\sdl\SDLTest_TextWindowClear(input_textwin)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_font.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-135)

  Source: [SDL_test_font.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-140) · [LMX adapter: code.lm2:3634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3634) · [SDL_test_font.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-147) · [LMX adapter: code.lm2:3634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3634)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5714a2aea1dc11d9).

  <a id="reading-method-capi_5714a2aea1dc11d9"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/code.lm2#L2888)

  Create a multi-line text output window

  **Result:** the new window, or NULL on failure.

  **Call shape [`SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/code.lm2#L2888):**

  ```lm2
  code.test\sdl\SDLTest_TextWindowCreate(input_x input_y input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_font.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-40)

  Source: [SDL_test_font.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-84) · [LMX adapter: code.lm2:2878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2878) · [SDL_test_font.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-96) · [LMX adapter: code.lm2:2878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2878)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e3e961b3cd4aa7d).

  <a id="reading-method-capi_8e3e961b3cd4aa7d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/code.lm2#L3645)

  Free the storage associated with a multi-line text output window

  **Call shape [`SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/code.lm2#L3645):**

  ```lm2
  code.test\sdl\SDLTest_TextWindowDestroy(input_textwin)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_font.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-148)

  Source: [SDL_test_font.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-149) · [LMX adapter: code.lm2:3634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3634) · [SDL_test_font.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-156) · [LMX adapter: code.lm2:3634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3634)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ad38e5d8dd34961).

  <a id="reading-method-capi_8ad38e5d8dd34961"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/code.lm2#L3261)

  Display a multi-line text output window

  **Call shape [`SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/code.lm2#L3261):**

  ```lm2
  code.test\sdl\SDLTest_TextWindowDisplay(input_textwin input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function should be called every frame to display the text

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_font.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_font.c&lang=en#line-62)

  Source: [SDL_test_font.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-98) · [LMX adapter: code.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3254) · [SDL_test_font.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_font.h&lang=en#line-108) · [LMX adapter: code.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1bc7e26e18f91b3).

  <a id="reading-method-capi_e1bc7e26e18f91b3"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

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

- [`code.test\SDLTest_CommonArg`](../../docs/core_catalog/bindings/code.lm2#L3126)

  Process one common argument.

  **Result:** the number of arguments processed (i.e. 1 for --fullscreen, 2 for --video [videodriver], or -1 on error.

  **Call shape [`SDLTest_CommonArg`](../../docs/core_catalog/bindings/code.lm2#L3126):**

  ```lm2
  code.test\sdl\SDLTest_CommonArg(input_state input_index)
  ```

  **C implementation:** [SDL_test_common.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-784)

  Source: [SDL_test_common.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-195) · [LMX adapter: code.lm2:3117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3117) · [SDL_test_common.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-203) · [LMX adapter: code.lm2:3117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0eb5d86c8958a162).

  <a id="reading-method-capi_0eb5d86c8958a162"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/code.lm2#L3365)

  Parse command line parameters and create common state.

  **Result:** a newly allocated common state object.

  **Call shape [`SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/code.lm2#L3365):**

  ```lm2
  code.test\sdl\SDLTest_CommonCreateState(input_argv input_flags)
  ```

  **C implementation:** [SDL_test_common.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-701)

  Source: [SDL_test_common.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-176) · [LMX adapter: code.lm2:3356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3356) · [SDL_test_common.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-184) · [LMX adapter: code.lm2:3356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3356)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a2388622c76a21d).

  <a id="reading-method-capi_6a2388622c76a21d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/code.lm2#L3142)

  Easy argument handling when test app doesn't need any custom args.

  **Result:** false if app should quit, true otherwise.

  **Call shape [`SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/code.lm2#L3142):**

  ```lm2
  code.test\sdl\SDLTest_CommonDefaultArgs(input_state input_argc input_argv)
  ```

  **C implementation:** [SDL_test_common.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-826)

  Source: [SDL_test_common.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-229) · [LMX adapter: code.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3131) · [SDL_test_common.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-238) · [LMX adapter: code.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d7806a67602cdc3).

  <a id="reading-method-capi_4d7806a67602cdc3"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/code.lm2#L3563)

  Free the common state object.

  **Call shape [`SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/code.lm2#L3563):**

  ```lm2
  code.test\sdl\SDLTest_CommonDestroyState(input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You should call SDL_Quit() before calling this function.

  </details>

  **C implementation:** [SDL_test_common.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-779)

  Source: [SDL_test_common.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-186) · [LMX adapter: code.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3558) · [SDL_test_common.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-193) · [LMX adapter: code.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3558)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2eb3a577b3c01e02).

  <a id="reading-method-capi_2eb3a577b3c01e02"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CommonEvent`](../../docs/core_catalog/bindings/code.lm2#L3156)

  Common event handler for test windows if you use a standard SDL_main.

  **Call shape [`SDLTest_CommonEvent`](../../docs/core_catalog/bindings/code.lm2#L3156):**

  ```lm2
  code.test\sdl\SDLTest_CommonEvent(input_state input_event input_done)
  ```

  **C implementation:** [SDL_test_common.c:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-2749)

  Source: [SDL_test_common.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-249) · [LMX adapter: code.lm2:3147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3147) · [SDL_test_common.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-256) · [LMX adapter: code.lm2:3147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9efc560d4197637).

  <a id="reading-method-capi_d9efc560d4197637"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/code.lm2#L3170)

  Common event handler for test windows if you use SDL_AppEvent.

  **Result:** Value suitable for returning from SDL_AppEvent().

  **Call shape [`SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/code.lm2#L3170):**

  ```lm2
  code.test\sdl\SDLTest_CommonEventMainCallbacks(input_state input_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does _not_ free anything in `event`.

  </details>

  **C implementation:** [SDL_test_common.c:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-2284)

  Source: [SDL_test_common.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-258) · [LMX adapter: code.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3161) · [SDL_test_common.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-267) · [LMX adapter: code.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4aacf60c815bd8c6).

  <a id="reading-method-capi_4aacf60c815bd8c6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CommonInit`](../../docs/core_catalog/bindings/code.lm2#L3554)

  Open test window.

  **Result:** true if initialization succeeded, false otherwise

  **Call shape [`SDLTest_CommonInit`](../../docs/core_catalog/bindings/code.lm2#L3554):**

  ```lm2
  code.test\sdl\SDLTest_CommonInit(input_state)
  ```

  **C implementation:** [SDL_test_common.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-1224)

  Source: [SDL_test_common.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-220) · [LMX adapter: code.lm2:3547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3547) · [SDL_test_common.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-227) · [LMX adapter: code.lm2:3547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3547)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc8631eacfd90776).

  <a id="reading-method-capi_dc8631eacfd90776"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/code.lm2#L3112)

  Logs command line usage info.

  **Call shape [`SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/code.lm2#L3112):**

  ```lm2
  code.test\sdl\SDLTest_CommonLogUsage(input_state input_argv0 input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This logs the appropriate command line options for the subsystems in use
  plus other common options, and then any application-specific options.
  This uses the SDL_Log() function and splits up output to be friendly to
  80-character-wide terminals.

  </details>

  **C implementation:** [SDL_test_common.c:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-801)

  Source: [SDL_test_common.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-206) · [LMX adapter: code.lm2:3102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3102) · [SDL_test_common.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-218) · [LMX adapter: code.lm2:3102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3102)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d44d51384f1df75d).

  <a id="reading-method-capi_d44d51384f1df75d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CommonQuit`](../../docs/core_catalog/bindings/code.lm2#L3569)

  Close test window.

  **Call shape [`SDLTest_CommonQuit`](../../docs/core_catalog/bindings/code.lm2#L3569):**

  ```lm2
  code.test\sdl\SDLTest_CommonQuit(input_state)
  ```

  **C implementation:** [SDL_test_common.c:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-2756)

  Source: [SDL_test_common.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-269) · [LMX adapter: code.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3558) · [SDL_test_common.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-275) · [LMX adapter: code.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3558)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bf716d27bc91e1e).

  <a id="reading-method-capi_1bf716d27bc91e1e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CompareMemory`](../../docs/core_catalog/bindings/code.lm2#L3082)

  Compares 2 memory blocks for equality

  **Result:** 0 if the left and right memory block are equal, non-zero if they are non-equal.

  **Call shape [`SDLTest_CompareMemory`](../../docs/core_catalog/bindings/code.lm2#L3082):**

  ```lm2
  code.test\sdl\SDLTest_CompareMemory(input_actual input_size_actual input_reference input_size_reference)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_test_compare.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=en#line-250)

  Source: [SDL_test_compare.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=en#line-57) · [LMX adapter: code.lm2:3069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3069) · [SDL_test_compare.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=en#line-69) · [LMX adapter: code.lm2:3069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3069)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9df95b6f10054b30).

  <a id="reading-method-capi_9df95b6f10054b30"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/code.lm2#L3326)

  Compares a surface and with reference image data for equality

  **Result:** 0 if comparison succeeded, >0 (=number of pixels for which the comparison failed) if comparison failed, -1 if any of the surfaces were NULL, -2 if the surface sizes differ.

  **Call shape [`SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/code.lm2#L3326):**

  ```lm2
  code.test\sdl\SDLTest_CompareSurfaces(input_surface input_referenceSurface input_allowable_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compare surfaces

  </details>

  **C implementation:** [SDL_test_compare.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=en#line-37)

  Source: [SDL_test_compare.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=en#line-36) · [SDL_test_compare.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=en#line-45) · [LMX adapter: code.lm2:3314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29618459b4e77723).

  <a id="reading-method-capi_29618459b4e77723"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/code.lm2#L3335)

  **Call shape [`SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/code.lm2#L3335):**

  ```lm2
  code.test\sdl\SDLTest_CompareSurfacesIgnoreTransparentPixels(input_surface input_referenceSurface input_allowable_error)
  ```

  **C implementation:** [SDL_test_compare.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=en#line-142)

  Source: [SDL_test_compare.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_compare.h&lang=en#line-55) · [LMX adapter: code.lm2:3314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3314) · [SDL_test_compare.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_compare.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5334caecdb104eb2).

  <a id="reading-method-capi_5334caecdb104eb2"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/code.lm2#L3210)

  calculate a crc32 from a data block

  **Result:** true on success or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/code.lm2#L3210):**

  ```lm2
  code.test\sdl\SDLTest_Crc32Calc(input_crcContext input_inBuf input_inLen input_crc32)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Complete CRC32 calculation on a memory block

  </details>

  **C implementation:** [SDL_test_crc32.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-68)

  Source: [SDL_test_crc32.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-67) · [SDL_test_crc32.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-84) · [LMX adapter: code.lm2:3197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3197)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f67edca75a42f74a).

  <a id="reading-method-capi_f67edca75a42f74a"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/code.lm2#L3219)

  Include memory block in crc

  **Call shape [`SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/code.lm2#L3219):**

  ```lm2
  code.test\sdl\SDLTest_Crc32CalcBuffer(input_crcContext input_inBuf input_inLen input_crc32)
  ```

  **C implementation:** [SDL_test_crc32.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-123)

  Source: [SDL_test_crc32.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-121) · [SDL_test_crc32.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-101) · [LMX adapter: code.lm2:3197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3197)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dba0018fdad40a93).

  <a id="reading-method-capi_dba0018fdad40a93"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/code.lm2#L3184)

  Finish crc calculation

  **Call shape [`SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/code.lm2#L3184):**

  ```lm2
  code.test\sdl\SDLTest_Crc32CalcEnd(input_crcContext input_crc32)
  ```

  **C implementation:** [SDL_test_crc32.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-105)

  Source: [SDL_test_crc32.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-103) · [SDL_test_crc32.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-100) · [LMX adapter: code.lm2:3175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5bede672c19dfef).

  <a id="reading-method-capi_f5bede672c19dfef"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/code.lm2#L3192)

  Same routine broken down into three steps

  **Call shape [`SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/code.lm2#L3192):**

  ```lm2
  code.test\sdl\SDLTest_Crc32CalcStart(input_crcContext input_crc32)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Start crc calculation

  </details>

  **C implementation:** [SDL_test_crc32.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-87)

  Source: [SDL_test_crc32.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-85) · [SDL_test_crc32.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-98) · [LMX adapter: code.lm2:3175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ad3821105a8651e).

  <a id="reading-method-capi_6ad3821105a8651e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_Crc32Done`](../../docs/core_catalog/bindings/code.lm2#L3581)

  clean up CRC context

  **Result:** true on success or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDLTest_Crc32Done`](../../docs/core_catalog/bindings/code.lm2#L3581):**

  ```lm2
  code.test\sdl\SDLTest_Crc32Done(input_crcContext)
  ```

  <a id="worked-capi_b7e4be03eb413e17"></a>
  **LMX example · `SDLTest_Crc32Done`**

  Record the answer from `SDLTest_Crc32Done` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool code.test\sdl\SDLTest_Crc32Done(crcContext)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [SDL_test_crc32.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-153)

  Source: [SDL_test_crc32.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-103) · [LMX adapter: code.lm2:3574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3574) · [SDL_test_crc32.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-113) · [LMX adapter: code.lm2:3574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3574)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7e4be03eb413e17).

  <a id="reading-method-capi_b7e4be03eb413e17"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_Crc32Init`](../../docs/core_catalog/bindings/code.lm2#L3588)

  Initialize the CRC context

  **Result:** true on success or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDLTest_Crc32Init`](../../docs/core_catalog/bindings/code.lm2#L3588):**

  ```lm2
  code.test\sdl\SDLTest_Crc32Init(input_crcContext)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: The function initializes the crc table required for all crc calculations.

  Used by the test execution component.
  Original source code contributed by A. Schiffler for GSOC project.

  </details>

  **C implementation:** [SDL_test_crc32.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-30)

  Source: [SDL_test_crc32.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_crc32.c&lang=en#line-22) · [SDL_test_crc32.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_crc32.h&lang=en#line-71) · [LMX adapter: code.lm2:3574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3574)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94bbf4b3f87526f3).

  <a id="reading-method-capi_94bbf4b3f87526f3"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3097)

  Create a new test suite runner, that will execute the given test suites. It will register the harness cli arguments to the common SDL state.

  **Result:** the test run result: 0 when all tests passed, 1 if any tests failed.

  **Call shape [`SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3097):**

  ```lm2
  code.test\sdl\SDLTest_CreateTestSuiteRunner(input_state input_testSuites)
  ```

  **C implementation:** [SDL_test_harness.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=en#line-821)

  Source: [SDL_test_harness.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-117) · [LMX adapter: code.lm2:3087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3087) · [SDL_test_harness.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-126) · [LMX adapter: code.lm2:3087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3087)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78dc7a18ef3c421a).

  <a id="reading-method-capi_78dc7a18ef3c421a"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3629)

  Destroy a test suite runner. It will unregister the harness cli arguments to the common SDL state.

  **Call shape [`SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3629):**

  ```lm2
  code.test\sdl\SDLTest_DestroyTestSuiteRunner(input_runner)
  ```

  **C implementation:** [SDL_test_harness.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=en#line-856)

  Source: [SDL_test_harness.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-128) · [LMX adapter: code.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3624) · [SDL_test_harness.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-134) · [LMX adapter: code.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3624)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87eaf041a0d1cdba).

  <a id="reading-method-capi_87eaf041a0d1cdba"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3620)

  Execute a test suite, using the configured run seed, execution key, filter, etc.

  **Result:** the test run result: 0 when all tests passed, 1 if any tests failed.

  Test run result; 0 when all tests passed, 1 if any tests failed.

  **Call shape [`SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/code.lm2#L3620):**

  ```lm2
  code.test\sdl\SDLTest_ExecuteTestSuiteRunner(input_runner)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute a test suite using the given run seed and execution key.

  The filter string is matched to the suite name (full comparison) to select a single suite,
  or if no suite matches, it is matched to the test names (full comparison) to select a single test.

  </details>

  **C implementation:** [SDL_test_harness.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=en#line-357)

  Source: [SDL_test_harness.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=en#line-347) · [SDL_test_harness.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-136) · [LMX adapter: code.lm2:3612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_235cfe5d075ccde0).

  <a id="reading-method-capi_235cfe5d075ccde0"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/code.lm2#L3351)

  Generates a random run seed string for the harness. The generated seed will contain alphanumeric characters (0-9A-Z).

  **Result:** A null-terminated seed string and equal to the in put buffer on success, NULL on failure

  **Call shape [`SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/code.lm2#L3351):**

  ```lm2
  code.test\sdl\SDLTest_GenerateRunSeed(input_buffer input_length)
  ```

  **C implementation:** [SDL_test_harness.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_harness.c&lang=en#line-68)

  Source: [SDL_test_harness.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-101) · [LMX adapter: code.lm2:3340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3340) · [SDL_test_harness.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_harness.h&lang=en#line-110) · [LMX adapter: code.lm2:3340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3340)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d531324085bc83c).

  <a id="reading-method-capi_1d531324085bc83c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_Log`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87075ec1a955b8e4)

  Prints given message with a timestamp in the TEST category and INFO priority.

  **Call form `SDLTest_Log`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_log.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=en#line-109)

  Source: [SDL_test_log.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-53) · [LMX description: platform_extra_sdl3.lmx:4567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4567) · [SDL_test_log.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-58) · [LMX description: platform_extra_sdl3.lmx:4567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4567)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87075ec1a955b8e4).

  <a id="reading-method-capi_87075ec1a955b8e4"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_LogAllocations`](../../docs/core_catalog/bindings/code.lm2#L3518)

  Print a log of any outstanding allocations

  **Call shape [`SDLTest_LogAllocations`](../../docs/core_catalog/bindings/code.lm2#L3518):**

  ```lm2
  code.test\sdl\SDLTest_LogAllocations()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This can be called after SDL_Quit()

  </details>

  **C implementation:** [SDL_test_memory.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=en#line-359)

  Source: [SDL_test_memory.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-53) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3507) · [SDL_test_memory.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-58) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2db9bcc188efc32).

  <a id="reading-method-capi_c2db9bcc188efc32"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_LogError`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b0fb5171c651842)

  Prints given message with a timestamp in the TEST category and the ERROR priority.

  **Call form `SDLTest_LogError`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_log.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=en#line-121)

  Source: [SDL_test_log.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-70) · [LMX description: platform_extra_sdl3.lmx:4570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4570) · [SDL_test_log.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-75) · [LMX description: platform_extra_sdl3.lmx:4570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4570)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b0fb5171c651842).

  <a id="reading-method-capi_3b0fb5171c651842"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/code.lm2#L3064)

  Prints given prefix and buffer. Non-printible characters in the raw data are substituted by printible alternatives.

  **Call shape [`SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/code.lm2#L3064):**

  ```lm2
  code.test\sdl\SDLTest_LogEscapedString(input_prefix input_buffer input_size)
  ```

  **C implementation:** [SDL_test_log.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=en#line-139)

  Source: [SDL_test_log.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-60) · [LMX adapter: code.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3054) · [SDL_test_log.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-68) · [LMX adapter: code.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_972012bd5d51e978).

  <a id="reading-method-capi_972012bd5d51e978"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_LogMessage`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0125dc42f7663f47)

  Prints given message with a timestamp in the TEST category and given priority.

  **Call form `SDLTest_LogMessage`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_test_log.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_log.c&lang=en#line-97)

  Source: [SDL_test_log.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-45) · [LMX description: platform_extra_sdl3.lmx:4572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4572) · [SDL_test_log.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_log.h&lang=en#line-51) · [LMX description: platform_extra_sdl3.lmx:4572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-4572)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0125dc42f7663f47).

  <a id="reading-method-capi_0125dc42f7663f47"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_Md5Final`](../../docs/core_catalog/bindings/code.lm2#L3600)

  complete digest computation

  **Call shape [`SDLTest_Md5Final`](../../docs/core_catalog/bindings/code.lm2#L3600):**

  ```lm2
  code.test\sdl\SDLTest_Md5Final(input_mdContext)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The routine MD5Final terminates the message-digest computation and
  ends with the desired message digest in mdContext->digest[0...15].

  </details>

  **C implementation:** [SDL_test_md5.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-186)

  Source: [SDL_test_md5.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-181) · [SDL_test_md5.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_md5.h&lang=en#line-105) · [LMX adapter: code.lm2:3593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd210fd4eb079d50).

  <a id="reading-method-capi_bd210fd4eb079d50"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_Md5Init`](../../docs/core_catalog/bindings/code.lm2#L3607)

  initialize the context

  **Call shape [`SDLTest_Md5Init`](../../docs/core_catalog/bindings/code.lm2#L3607):**

  ```lm2
  code.test\sdl\SDLTest_Md5Init(input_mdContext)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The routine MD5Init initializes the message-digest context
  mdContext. All fields are set to zero.

  </details>

  **C implementation:** [SDL_test_md5.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-111)

  Source: [SDL_test_md5.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-106) · [SDL_test_md5.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_md5.h&lang=en#line-80) · [LMX adapter: code.lm2:3593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7a46637a19e82b9).

  <a id="reading-method-capi_b7a46637a19e82b9"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_Md5Update`](../../docs/core_catalog/bindings/code.lm2#L3235)

  update digest from variable length data

  **Call shape [`SDLTest_Md5Update`](../../docs/core_catalog/bindings/code.lm2#L3235):**

  ```lm2
  code.test\sdl\SDLTest_Md5Update(input_mdContext input_inBuf input_inLen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The routine MD5Update updates the message-digest context to
  account for the presence of each of the characters inBuf[0..inLen-1]
  in the message whose digest is being computed.

  </details>

  **C implementation:** [SDL_test_md5.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-134)

  Source: [SDL_test_md5.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_md5.c&lang=en#line-128) · [SDL_test_md5.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_md5.h&lang=en#line-91) · [LMX adapter: code.lm2:3224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3224)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4414471d7655621c).

  <a id="reading-method-capi_4414471d7655621c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_PrintEvent`](../../docs/core_catalog/bindings/code.lm2#L3655)

  Print the details of an event.

  **Call shape [`SDLTest_PrintEvent`](../../docs/core_catalog/bindings/code.lm2#L3655):**

  ```lm2
  code.test\sdl\SDLTest_PrintEvent(input_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is automatically called by SDLTest_CommonEvent() as needed.

  </details>

  **C implementation:** [SDL_test_common.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_common.c&lang=en#line-1656)

  Source: [SDL_test_common.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-240) · [LMX adapter: code.lm2:3650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3650) · [SDL_test_common.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_common.h&lang=en#line-247) · [LMX adapter: code.lm2:3650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3650)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7410e463c123a179).

  <a id="reading-method-capi_7410e463c123a179"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/code.lm2#L3530)

  Fill allocations with random data

  **Call shape [`SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/code.lm2#L3530):**

  ```lm2
  code.test\sdl\SDLTest_RandFillAllocations()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This implicitly calls SDLTest_TrackAllocations()

  </details>

  **C implementation:** [SDL_test_memory.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=en#line-352)

  Source: [SDL_test_memory.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-46) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3507) · [SDL_test_memory.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-51) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce71b6d798558c19).

  <a id="reading-method-capi_ce71b6d798558c19"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/code.lm2#L3542)

  Start tracking SDL memory allocations

  **Call shape [`SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/code.lm2#L3542):**

  ```lm2
  code.test\sdl\SDLTest_TrackAllocations()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This should be called before any other SDL functions for complete tracking coverage

  </details>

  **C implementation:** [SDL_test_memory.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_memory.c&lang=en#line-289)

  Source: [SDL_test_memory.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-39) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3507) · [SDL_test_memory.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_memory.h&lang=en#line-44) · [LMX adapter: code.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a37389a2b736f927).

  <a id="reading-method-capi_a37389a2b736f927"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

### Test data and randomized inputs

Generators prepare assertion values and exercise different input cases.

| Arguments | Meaning and use |
| --- | --- |
| `execKey` | Generator seed for reproducible test inputs. |
| `size`, `maxLength` | Exact or maximum generated ASCII-string length. |
| `min`, `max`, `boundary1`, `boundary2`, `validDomain` | Numeric bounds. `validDomain` selects boundary values inside the interval or adjacent values outside it. |

- [`code.test\SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/code.lm2#L2873)

  Initializes the fuzzer for a test

  **Call shape [`SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/code.lm2#L2873):**

  ```lm2
  code.test\sdl\SDLTest_FuzzerInit(input_execKey)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: doxygen documentation markup for functions is in the header file.

  </details>

  **C implementation:** [SDL_test_fuzzer.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-46)

  Source: [SDL_test_fuzzer.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-42) · [SDL_test_fuzzer.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-54) · [LMX adapter: code.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2868)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7eb5d3177373864c).

  <a id="reading-method-capi_7eb5d3177373864c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/code.lm2#L3493)

  Get the invocation count for the fuzzer since last ...FuzzerInit.

  **Result:** the invocation count.

  **Call shape [`SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/code.lm2#L3493):**

  ```lm2
  code.test\sdl\SDLTest_GetFuzzerInvocationCount()
  ```

  **C implementation:** [SDL_test_fuzzer.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-52)

  Source: [SDL_test_fuzzer.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-358) · [LMX adapter: code.lm2:3479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3479) · [SDL_test_fuzzer.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-363) · [LMX adapter: code.lm2:3479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3479)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19643ae878f58e1d).

  <a id="reading-method-capi_19643ae878f58e1d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/code.lm2#L3504)

  Generates random null-terminated string. The minimum length for the string is 1 character, maximum length for the string is 255 characters and it can contain ASCII characters from 32 to 126.

  **Result:** a newly allocated random string; or NULL if length was invalid or string could not be allocated.

  **Call shape [`SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/code.lm2#L3504):**

  ```lm2
  code.test\sdl\SDLTest_RandomAsciiString()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: Returned string needs to be deallocated.

  </details>

  **C implementation:** [SDL_test_fuzzer.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-449)

  Source: [SDL_test_fuzzer.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-321) · [LMX adapter: code.lm2:3496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3496) · [SDL_test_fuzzer.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-330) · [LMX adapter: code.lm2:3496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3496)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7d2a7726f9edcfb).

  <a id="reading-method-capi_b7d2a7726f9edcfb"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/code.lm2#L2913)

  Generates random null-terminated string. The length for the string is defined by the size parameter. String can contain ASCII characters from 32 to 126.

  **Result:** a newly allocated random string; or NULL if size was invalid or string could not be allocated.

  **Call shape [`SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/code.lm2#L2913):**

  ```lm2
  code.test\sdl\SDLTest_RandomAsciiStringOfSize(input_size)
  ```

  <a id="worked-capi_95221ea3ce7337ef"></a>
  **LMX example · `SDLTest_RandomAsciiStringOfSize`**

  Save the address returned by `SDLTest_RandomAsciiStringOfSize` and check it before accessing the data.

  ```lm2
  address :@char code.test\sdl\SDLTest_RandomAsciiStringOfSize(size)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Note: Returned string needs to be deallocated.

  </details>

  **C implementation:** [SDL_test_fuzzer.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-470)

  Source: [SDL_test_fuzzer.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-345) · [LMX adapter: code.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2905) · [SDL_test_fuzzer.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-356) · [LMX adapter: code.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2905)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95221ea3ce7337ef).

  <a id="reading-method-capi_95221ea3ce7337ef"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/code.lm2#L2901)

  Generates random null-terminated string. The maximum length for the string is defined by the maxLength parameter. String can contain ASCII characters from 32 to 126.

  **Result:** a newly allocated random string; or NULL if maxLength was invalid or string could not be allocated.

  **Call shape [`SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/code.lm2#L2901):**

  ```lm2
  code.test\sdl\SDLTest_RandomAsciiStringWithMaximumLength(input_maxLength)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: Returned string needs to be deallocated.

  </details>

  **C implementation:** [SDL_test_fuzzer.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-454)

  Source: [SDL_test_fuzzer.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-332) · [LMX adapter: code.lm2:2893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2893) · [SDL_test_fuzzer.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-343) · [LMX adapter: code.lm2:2893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2893)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c24a04c3f96b517).

  <a id="reading-method-capi_7c24a04c3f96b517"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomDouble`](../../docs/core_catalog/bindings/code.lm2#L3455)

  **Result:** a random double.

  **Call shape [`SDLTest_RandomDouble`](../../docs/core_catalog/bindings/code.lm2#L3455):**

  ```lm2
  code.test\sdl\SDLTest_RandomDouble()
  ```

  **C implementation:** [SDL_test_fuzzer.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-434)

  Source: [SDL_test_fuzzer.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-134) · [LMX adapter: code.lm2:3449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3449) · [SDL_test_fuzzer.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-138) · [LMX adapter: code.lm2:3449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3449)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d58ec776a8b0d227).

  <a id="reading-method-capi_d58ec776a8b0d227"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomFloat`](../../docs/core_catalog/bindings/code.lm2#L3470)

  **Result:** a random float.

  **Call shape [`SDLTest_RandomFloat`](../../docs/core_catalog/bindings/code.lm2#L3470):**

  ```lm2
  code.test\sdl\SDLTest_RandomFloat()
  ```

  **C implementation:** [SDL_test_fuzzer.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-414)

  Source: [SDL_test_fuzzer.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-128) · [LMX adapter: code.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3464) · [SDL_test_fuzzer.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-132) · [LMX adapter: code.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3464)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ccc9bdd03e0af11).

  <a id="reading-method-capi_5ccc9bdd03e0af11"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/code.lm2#L2863)

  Returns integer in range [min, max] (inclusive). Min and max values can be negative values. If Max in smaller than min, then the values are swapped. Min and max are the same value, that value will be returned.

  **Result:** a generated random integer in range

  **Call shape [`SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/code.lm2#L2863):**

  ```lm2
  code.test\sdl\SDLTest_RandomIntegerInRange(input_min input_max)
  ```

  **C implementation:** [SDL_test_fuzzer.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-131)

  Source: [SDL_test_fuzzer.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-308) · [LMX adapter: code.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2854) · [SDL_test_fuzzer.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-319) · [LMX adapter: code.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2854)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e01639aad3e018a8).

  <a id="reading-method-capi_e01639aad3e018a8"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomSint16`](../../docs/core_catalog/bindings/code.lm2#L3376)

  Returns a random Sint16

  **Result:** a generated signed integer

  **Call shape [`SDLTest_RandomSint16`](../../docs/core_catalog/bindings/code.lm2#L3376):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint16()
  ```

  **C implementation:** [SDL_test_fuzzer.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-78)

  Source: [SDL_test_fuzzer.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-83) · [LMX adapter: code.lm2:3369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3369) · [SDL_test_fuzzer.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-88) · [LMX adapter: code.lm2:3369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_991ede5a172d6200).

  <a id="reading-method-capi_991ede5a172d6200"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2930)

  Returns a random boundary value for Sint16 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or SINT16_MIN with error set

  **Call shape [`SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2930):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint16BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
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

  Source: [SDL_test_fuzzer.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-245) · [LMX adapter: code.lm2:2918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2918) · [SDL_test_fuzzer.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-264) · [LMX adapter: code.lm2:2918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2918)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3f94c7abdc0e565).

  <a id="reading-method-capi_c3f94c7abdc0e565"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomSint32`](../../docs/core_catalog/bindings/code.lm2#L3386)

  Returns a random integer

  **Result:** a generated integer

  **Call shape [`SDLTest_RandomSint32`](../../docs/core_catalog/bindings/code.lm2#L3386):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint32()
  ```

  **C implementation:** [SDL_test_fuzzer.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-92)

  Source: [SDL_test_fuzzer.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-90) · [LMX adapter: code.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3379) · [SDL_test_fuzzer.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-95) · [LMX adapter: code.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3379)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82260a6eff307f9b).

  <a id="reading-method-capi_82260a6eff307f9b"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2947)

  Returns a random boundary value for Sint32 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or SINT32_MIN with error set

  **Call shape [`SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2947):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint32BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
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

  Source: [SDL_test_fuzzer.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-266) · [LMX adapter: code.lm2:2935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2935) · [SDL_test_fuzzer.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-285) · [LMX adapter: code.lm2:2935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2935)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22c6750471a01a2a).

  <a id="reading-method-capi_22c6750471a01a2a"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomSint64`](../../docs/core_catalog/bindings/code.lm2#L3396)

  Returns random Sint64.

  **Result:** a generated signed integer

  **Call shape [`SDLTest_RandomSint64`](../../docs/core_catalog/bindings/code.lm2#L3396):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint64()
  ```

  **C implementation:** [SDL_test_fuzzer.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-115)

  Source: [SDL_test_fuzzer.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-111) · [LMX adapter: code.lm2:3389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3389) · [SDL_test_fuzzer.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-116) · [LMX adapter: code.lm2:3389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3389)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03b36cf3170d0916).

  <a id="reading-method-capi_03b36cf3170d0916"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2964)

  Returns a random boundary value for Sint64 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or SINT64_MIN with error set

  **Call shape [`SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2964):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint64BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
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

  Source: [SDL_test_fuzzer.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-287) · [LMX adapter: code.lm2:2952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2952) · [SDL_test_fuzzer.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-306) · [LMX adapter: code.lm2:2952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2952)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b63dffe26f94270).

  <a id="reading-method-capi_7b63dffe26f94270"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomSint8`](../../docs/core_catalog/bindings/code.lm2#L3406)

  Returns a random Sint8

  **Result:** a generated signed integer

  **Call shape [`SDLTest_RandomSint8`](../../docs/core_catalog/bindings/code.lm2#L3406):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint8()
  ```

  **C implementation:** [SDL_test_fuzzer.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-64)

  Source: [SDL_test_fuzzer.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-69) · [LMX adapter: code.lm2:3399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3399) · [SDL_test_fuzzer.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-74) · [LMX adapter: code.lm2:3399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c10a893abba7a8b).

  <a id="reading-method-capi_2c10a893abba7a8b"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2981)

  Returns a random boundary value for Sint8 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or SINT8_MIN with error set

  **Call shape [`SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2981):**

  ```lm2
  code.test\sdl\SDLTest_RandomSint8BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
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

  Source: [SDL_test_fuzzer.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-224) · [LMX adapter: code.lm2:2969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2969) · [SDL_test_fuzzer.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-243) · [LMX adapter: code.lm2:2969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2969)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff07f46909ec47c8).

  <a id="reading-method-capi_ff07f46909ec47c8"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomUint16`](../../docs/core_catalog/bindings/code.lm2#L3416)

  Returns a random Uint16

  **Result:** a generated integer

  **Call shape [`SDLTest_RandomUint16`](../../docs/core_catalog/bindings/code.lm2#L3416):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint16()
  ```

  **C implementation:** [SDL_test_fuzzer.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-71)

  Source: [SDL_test_fuzzer.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-76) · [LMX adapter: code.lm2:3409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3409) · [SDL_test_fuzzer.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-81) · [LMX adapter: code.lm2:3409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3409)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af4c621b2151c65b).

  <a id="reading-method-capi_af4c621b2151c65b"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2998)

  Returns a random boundary value for Uint16 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or 0 with error set

  **Call shape [`SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L2998):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint16BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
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

  Source: [SDL_test_fuzzer.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-161) · [LMX adapter: code.lm2:2986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2986) · [SDL_test_fuzzer.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-180) · [LMX adapter: code.lm2:2986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2986)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b10f5e269c7614f9).

  <a id="reading-method-capi_b10f5e269c7614f9"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomUint32`](../../docs/core_catalog/bindings/code.lm2#L3426)

  Returns a random positive integer

  **Result:** a generated integer

  **Call shape [`SDLTest_RandomUint32`](../../docs/core_catalog/bindings/code.lm2#L3426):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint32()
  ```

  **C implementation:** [SDL_test_fuzzer.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-85)

  Source: [SDL_test_fuzzer.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-97) · [LMX adapter: code.lm2:3419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3419) · [SDL_test_fuzzer.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-102) · [LMX adapter: code.lm2:3419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3419)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86b08295347e6758).

  <a id="reading-method-capi_86b08295347e6758"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3015)

  Returns a random boundary value for Uint32 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or 0 with error set

  **Call shape [`SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3015):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint32BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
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

  Source: [SDL_test_fuzzer.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-182) · [LMX adapter: code.lm2:3003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3003) · [SDL_test_fuzzer.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-201) · [LMX adapter: code.lm2:3003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3003)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f55a76a879b4d4f4).

  <a id="reading-method-capi_f55a76a879b4d4f4"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomUint64`](../../docs/core_catalog/bindings/code.lm2#L3436)

  Returns random Uint64.

  **Result:** a generated integer

  **Call shape [`SDLTest_RandomUint64`](../../docs/core_catalog/bindings/code.lm2#L3436):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint64()
  ```

  **C implementation:** [SDL_test_fuzzer.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-99)

  Source: [SDL_test_fuzzer.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-104) · [LMX adapter: code.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3429) · [SDL_test_fuzzer.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-109) · [LMX adapter: code.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3429)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1521680e07816c9d).

  <a id="reading-method-capi_1521680e07816c9d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3032)

  Returns a random boundary value for Uint64 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or 0 with error set

  **Call shape [`SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3032):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint64BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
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

  Source: [SDL_test_fuzzer.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-203) · [LMX adapter: code.lm2:3020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3020) · [SDL_test_fuzzer.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-222) · [LMX adapter: code.lm2:3020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3020)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f00ff95009c82561).

  <a id="reading-method-capi_f00ff95009c82561"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomUint8`](../../docs/core_catalog/bindings/code.lm2#L3446)

  Returns a random Uint8

  **Result:** a generated integer

  **Call shape [`SDLTest_RandomUint8`](../../docs/core_catalog/bindings/code.lm2#L3446):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint8()
  ```

  **C implementation:** [SDL_test_fuzzer.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-57)

  Source: [SDL_test_fuzzer.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-62) · [LMX adapter: code.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3439) · [SDL_test_fuzzer.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-67) · [LMX adapter: code.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3439)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23a1e0bdd04f3111).

  <a id="reading-method-capi_23a1e0bdd04f3111"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3049)

  Returns a random boundary value for Uint8 within the given boundaries. Boundaries are inclusive, see the usage examples below. If validDomain is true, the function will only return valid boundaries, otherwise non-valid boundaries are also possible. If boundary1 > boundary2, the values are swapped

  **Result:** a random boundary value for the given range and domain or 0 with error set

  **Call shape [`SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/code.lm2#L3049):**

  ```lm2
  code.test\sdl\SDLTest_RandomUint8BoundaryValue(input_boundary1 input_boundary2 input_validDomain)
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

  Source: [SDL_test_fuzzer.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-140) · [LMX adapter: code.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3037) · [SDL_test_fuzzer.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-159) · [LMX adapter: code.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3037)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24ddb31b7e992bc5).

  <a id="reading-method-capi_24ddb31b7e992bc5"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/code.lm2#L3461)

  **Result:** a random double in range [0.0 - 1.0]

  **Call shape [`SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/code.lm2#L3461):**

  ```lm2
  code.test\sdl\SDLTest_RandomUnitDouble()
  ```

  **C implementation:** [SDL_test_fuzzer.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-429)

  Source: [SDL_test_fuzzer.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-123) · [LMX adapter: code.lm2:3449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3449) · [SDL_test_fuzzer.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-126) · [LMX adapter: code.lm2:3449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3449)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34208470aff74081).

  <a id="reading-method-capi_34208470aff74081"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`code.test\SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/code.lm2#L3476)

  **Result:** a random float in range [0.0 - 1.0]

  **Call shape [`SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/code.lm2#L3476):**

  ```lm2
  code.test\sdl\SDLTest_RandomUnitFloat()
  ```

  **C implementation:** [SDL_test_fuzzer.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftest%2FSDL_test_fuzzer.c&lang=en#line-409)

  Source: [SDL_test_fuzzer.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-118) · [LMX adapter: code.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3464) · [SDL_test_fuzzer.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_test_fuzzer.h&lang=en#line-121) · [LMX adapter: code.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-3464)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cddbab3691860360).

  <a id="reading-method-capi_cddbab3691860360"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

[All operator groups](../operators.en.md)
