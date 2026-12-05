# Program testing

Program testing — the SDL 3 library.

[All operator groups](../operators.en.md)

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

- `code\test\SDLTest_Assert` — Assert that logs and break execution flow on failures.
- `code\test\SDLTest_AssertCheck` — Assert for test cases that logs but does not break execution flow on failures.
- `code\test\SDLTest_AssertPass` — Explicitly pass without checking an assertion condition.
- `code\test\SDLTest_AssertSummaryToTestResult`
- `code\test\SDLTest_LogAssertSummary`
- `code\test\SDLTest_ResetAssertSummary`

<a id="purpose-execution"></a>
## Test execution

A runner connects setup, individual assertions and the run result.

### Test windows and output

Supporting methods display results and information in a test application.

- `code\test\SDLTest_CleanupTextDrawing`
- `code\test\SDLTest_CommonDrawWindowInfo` — Draws various window information (position, size, etc.) to the renderer.
- `code\test\SDLTest_DrawCharacter` — Draw a character in the currently selected font.
- `code\test\SDLTest_DrawString` — Draw a UTF-8 string in the currently set font.
- `code\test\SDLTest_TextWindowAddText` — Add text to a multi-line text output window
- `code\test\SDLTest_TextWindowAddTextWithLength` — Add text to a multi-line text output window
- `code\test\SDLTest_TextWindowClear` — Clear the text in a multi-line text output window
- `code\test\SDLTest_TextWindowCreate` — Create a multi-line text output window
- `code\test\SDLTest_TextWindowDestroy` — Free the storage associated with a multi-line text output window
- `code\test\SDLTest_TextWindowDisplay` — Display a multi-line text output window

### Test execution organization

A runner defines the start, execution and completion of a set of checks.

- `code\test\SDLTest_CommonArg` — Process one common argument.
- `code\test\SDLTest_CommonCreateState` — Parse command line parameters and create common state.
- `code\test\SDLTest_CommonDefaultArgs` — Easy argument handling when test app doesn't need any custom args.
- `code\test\SDLTest_CommonDestroyState` — Free the common state object.
- `code\test\SDLTest_CommonEvent` — Common event handler for test windows if you use a standard SDL_main.
- `code\test\SDLTest_CommonEventMainCallbacks` — Common event handler for test windows if you use SDL_AppEvent.
- `code\test\SDLTest_CommonInit`
- `code\test\SDLTest_CommonLogUsage` — Logs command line usage info.
- `code\test\SDLTest_CommonQuit`
- `code\test\SDLTest_CompareMemory` — Compares 2 memory blocks for equality
- `code\test\SDLTest_CompareSurfaces` — Compares a surface and with reference image data for equality
- `code\test\SDLTest_CompareSurfacesIgnoreTransparentPixels`
- `code\test\SDLTest_Crc32Calc` — calculate a crc32 from a data block
- `code\test\SDLTest_Crc32CalcBuffer`
- `code\test\SDLTest_Crc32CalcEnd`
- `code\test\SDLTest_Crc32CalcStart`
- `code\test\SDLTest_Crc32Done` — clean up CRC context
- `code\test\SDLTest_Crc32Init` — Initialize the CRC context
- `code\test\SDLTest_CreateTestSuiteRunner` — Create a new test suite runner, that will execute the given test suites.
- `code\test\SDLTest_DestroyTestSuiteRunner` — Destroy a test suite runner.
- `code\test\SDLTest_ExecuteTestSuiteRunner` — Execute a test suite, using the configured run seed, execution key, filter, etc.
- `code\test\SDLTest_GenerateRunSeed` — Generates a random run seed string for the harness.
- `code\test\SDLTest_Log` — Prints given message with a timestamp in the TEST category and INFO priority.
- `code\test\SDLTest_LogAllocations` — Print a log of any outstanding allocations
- `code\test\SDLTest_LogError` — Prints given message with a timestamp in the TEST category and the ERROR priority.
- `code\test\SDLTest_LogEscapedString` — Prints given prefix and buffer.
- `code\test\SDLTest_LogMessage` — Prints given message with a timestamp in the TEST category and given priority.
- `code\test\SDLTest_Md5Final`
- `code\test\SDLTest_Md5Init`
- `code\test\SDLTest_Md5Update` — update digest from variable length data
- `code\test\SDLTest_PrintEvent` — Print the details of an event.
- `code\test\SDLTest_RandFillAllocations` — Fill allocations with random data
- `code\test\SDLTest_TrackAllocations` — Start tracking SDL memory allocations

### Test data and randomized inputs

Generators prepare assertion values and exercise different input cases.

- `code\test\SDLTest_FuzzerInit` — Initializes the fuzzer for a test
- `code\test\SDLTest_GetFuzzerInvocationCount` — Get the invocation count for the fuzzer since last ...FuzzerInit.
- `code\test\SDLTest_RandomAsciiString` — Generates random null-terminated string.
- `code\test\SDLTest_RandomAsciiStringOfSize` — Generates random null-terminated string.
- `code\test\SDLTest_RandomAsciiStringWithMaximumLength` — Generates random null-terminated string.
- `code\test\SDLTest_RandomDouble`
- `code\test\SDLTest_RandomFloat`
- `code\test\SDLTest_RandomIntegerInRange`
- `code\test\SDLTest_RandomSint16`
- `code\test\SDLTest_RandomSint16BoundaryValue`
- `code\test\SDLTest_RandomSint32`
- `code\test\SDLTest_RandomSint32BoundaryValue`
- `code\test\SDLTest_RandomSint64`
- `code\test\SDLTest_RandomSint64BoundaryValue`
- `code\test\SDLTest_RandomSint8`
- `code\test\SDLTest_RandomSint8BoundaryValue`
- `code\test\SDLTest_RandomUint16`
- `code\test\SDLTest_RandomUint16BoundaryValue`
- `code\test\SDLTest_RandomUint32`
- `code\test\SDLTest_RandomUint32BoundaryValue`
- `code\test\SDLTest_RandomUint64`
- `code\test\SDLTest_RandomUint64BoundaryValue`
- `code\test\SDLTest_RandomUint8`
- `code\test\SDLTest_RandomUint8BoundaryValue`
- `code\test\SDLTest_RandomUnitDouble`
- `code\test\SDLTest_RandomUnitFloat`

[All operator groups](../operators.en.md)
