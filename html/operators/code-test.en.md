# Program testing

Program testing — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `code\test`.

An assertion compares an observed value with an expectation and records a mismatch. Choose the comparison for the data: numbers, strings, memory and arrays need different checks; a runner combines checks into a test run.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`code\test\SDLTest_Assert`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42396) — Assert that logs and break execution flow on failures.
- [`code\test\SDLTest_AssertCheck`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42410) — Assert for test cases that logs but does not break execution flow on failures.
- [`code\test\SDLTest_AssertPass`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42424) — Explicitly pass without checking an assertion condition.
- [`code\test\SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42437)
- [`code\test\SDLTest_LogAssertSummary`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42840)
- [`code\test\SDLTest_ResetAssertSummary`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43245)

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

- [`code\test\SDLTest_CleanupTextDrawing`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42448)
- [`code\test\SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42511) — Draws various window information (position, size, etc.) to the renderer.
- [`code\test\SDLTest_DrawCharacter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42738) — Draw a character in the currently selected font.
- [`code\test\SDLTest_DrawString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42753) — Draw a UTF-8 string in the currently set font.
- [`code\test\SDLTest_TextWindowAddText`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43256) — Add text to a multi-line text output window
- [`code\test\SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43270) — Add text to a multi-line text output window
- [`code\test\SDLTest_TextWindowClear`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43284) — Clear the text in a multi-line text output window
- [`code\test\SDLTest_TextWindowCreate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43296) — Create a multi-line text output window
- [`code\test\SDLTest_TextWindowDestroy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43311) — Free the storage associated with a multi-line text output window
- [`code\test\SDLTest_TextWindowDisplay`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43323) — Display a multi-line text output window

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

- [`code\test\SDLTest_CommonArg`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42459) — Process one common argument.
- [`code\test\SDLTest_CommonCreateState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42472) — Parse command line parameters and create common state.
- [`code\test\SDLTest_CommonDefaultArgs`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42485) — Easy argument handling when test app doesn't need any custom args.
- [`code\test\SDLTest_CommonDestroyState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42499) — Free the common state object.
- [`code\test\SDLTest_CommonEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42525) — Common event handler for test windows if you use a standard SDL_main.
- [`code\test\SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42539) — Common event handler for test windows if you use SDL_AppEvent.
- [`code\test\SDLTest_CommonInit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42552)
- [`code\test\SDLTest_CommonLogUsage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42564) — Logs command line usage info.
- [`code\test\SDLTest_CommonQuit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42578)
- [`code\test\SDLTest_CompareMemory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42590) — Compares 2 memory blocks for equality
- [`code\test\SDLTest_CompareSurfaces`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42605) — Compares a surface and with reference image data for equality
- [`code\test\SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42619)
- [`code\test\SDLTest_Crc32Calc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42633) — calculate a crc32 from a data block
- [`code\test\SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42648)
- [`code\test\SDLTest_Crc32CalcEnd`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42663)
- [`code\test\SDLTest_Crc32CalcStart`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42676)
- [`code\test\SDLTest_Crc32Done`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42689) — clean up CRC context
- [`code\test\SDLTest_Crc32Init`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42701) — Initialize the CRC context
- [`code\test\SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42713) — Create a new test suite runner, that will execute the given test suites.
- [`code\test\SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42726) — Destroy a test suite runner.
- [`code\test\SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42768) — Execute a test suite, using the configured run seed, execution key, filter, etc.
- [`code\test\SDLTest_GenerateRunSeed`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42792) — Generates a random run seed string for the harness.
- [`code\test\SDLTest_Log`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42816) — Prints given message with a timestamp in the TEST category and INFO priority.
- [`code\test\SDLTest_LogAllocations`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42829) — Print a log of any outstanding allocations
- [`code\test\SDLTest_LogError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42851) — Prints given message with a timestamp in the TEST category and the ERROR priority.
- [`code\test\SDLTest_LogEscapedString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42864) — Prints given prefix and buffer.
- [`code\test\SDLTest_LogMessage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42878) — Prints given message with a timestamp in the TEST category and given priority.
- [`code\test\SDLTest_Md5Final`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42892)
- [`code\test\SDLTest_Md5Init`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42904)
- [`code\test\SDLTest_Md5Update`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42916) — update digest from variable length data
- [`code\test\SDLTest_PrintEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42930) — Print the details of an event.
- [`code\test\SDLTest_RandFillAllocations`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42942) — Fill allocations with random data
- [`code\test\SDLTest_TrackAllocations`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43336) — Start tracking SDL memory allocations

### Test data and randomized inputs

Generators prepare assertion values and exercise different input cases.

| Arguments | Meaning and use |
| --- | --- |
| `execKey` | Generator seed for reproducible test inputs. |
| `size`, `maxLength` | Exact or maximum generated ASCII-string length. |
| `min`, `max`, `boundary1`, `boundary2`, `validDomain` | Numeric bounds. `validDomain` selects boundary values inside the interval or adjacent values outside it. |

- [`code\test\SDLTest_FuzzerInit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42780) — Initializes the fuzzer for a test
- [`code\test\SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42805) — Get the invocation count for the fuzzer since last ...FuzzerInit.
- [`code\test\SDLTest_RandomAsciiString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42953) — Generates random null-terminated string.
- [`code\test\SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42964) — Generates random null-terminated string.
- [`code\test\SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42976) — Generates random null-terminated string.
- [`code\test\SDLTest_RandomDouble`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42988)
- [`code\test\SDLTest_RandomFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42999)
- [`code\test\SDLTest_RandomIntegerInRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43010)
- [`code\test\SDLTest_RandomSint16`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43023)
- [`code\test\SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43034)
- [`code\test\SDLTest_RandomSint32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43048)
- [`code\test\SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43059)
- [`code\test\SDLTest_RandomSint64`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43073)
- [`code\test\SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43084)
- [`code\test\SDLTest_RandomSint8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43098)
- [`code\test\SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43109)
- [`code\test\SDLTest_RandomUint16`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43123)
- [`code\test\SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43134)
- [`code\test\SDLTest_RandomUint32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43148)
- [`code\test\SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43159)
- [`code\test\SDLTest_RandomUint64`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43173)
- [`code\test\SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43184)
- [`code\test\SDLTest_RandomUint8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43198)
- [`code\test\SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43209)
- [`code\test\SDLTest_RandomUnitDouble`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43223)
- [`code\test\SDLTest_RandomUnitFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43234)

[All operator groups](../operators.en.md)
