# Program testing

Program testing — the SDL 3 library.

[All operator groups](../operators.en.md)

Group: `code\test`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Contents

- [Assertions and comparisons](#purpose-assertions)
- [Test execution](#purpose-execution)

<a id="purpose-assertions"></a>
## Assertions and comparisons

- [`code\test\SDLTest_Assert`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4534) — Assert that logs and break execution flow on failures.
- [`code\test\SDLTest_AssertCheck`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4535) — Assert for test cases that logs but does not break execution flow on failures.
- [`code\test\SDLTest_AssertPass`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4536) — Explicitly pass without checking an assertion condition.
- [`code\test\SDLTest_AssertSummaryToTestResult`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4537)
- [`code\test\SDLTest_LogAssertSummary`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4569)
- [`code\test\SDLTest_ResetAssertSummary`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4603)

<a id="purpose-execution"></a>
## Test execution

- [`code\test\SDLTest_CleanupTextDrawing`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4538)
- [`code\test\SDLTest_CommonArg`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4539) — Process one common argument.
- [`code\test\SDLTest_CommonCreateState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4540) — Parse command line parameters and create common state.
- [`code\test\SDLTest_CommonDefaultArgs`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4541) — Easy argument handling when test app doesn't need any custom args.
- [`code\test\SDLTest_CommonDestroyState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4542) — Free the common state object.
- [`code\test\SDLTest_CommonDrawWindowInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4543) — Draws various window information (position, size, etc.) to the renderer.
- [`code\test\SDLTest_CommonEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4544) — Common event handler for test windows if you use a standard SDL_main.
- [`code\test\SDLTest_CommonEventMainCallbacks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4545) — Common event handler for test windows if you use SDL_AppEvent.
- [`code\test\SDLTest_CommonInit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4546)
- [`code\test\SDLTest_CommonLogUsage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4547) — Logs command line usage info.
- [`code\test\SDLTest_CommonQuit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4548)
- [`code\test\SDLTest_CompareMemory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4549) — Compares 2 memory blocks for equality
- [`code\test\SDLTest_CompareSurfaces`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4550) — Compares a surface and with reference image data for equality
- [`code\test\SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4551)
- [`code\test\SDLTest_Crc32Calc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4552) — calculate a crc32 from a data block
- [`code\test\SDLTest_Crc32CalcBuffer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4553)
- [`code\test\SDLTest_Crc32CalcEnd`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4554)
- [`code\test\SDLTest_Crc32CalcStart`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4555)
- [`code\test\SDLTest_Crc32Done`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4556) — clean up CRC context
- [`code\test\SDLTest_Crc32Init`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4557) — Initialize the CRC context
- [`code\test\SDLTest_CreateTestSuiteRunner`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4558) — Create a new test suite runner, that will execute the given test suites.
- [`code\test\SDLTest_DestroyTestSuiteRunner`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4559) — Destroy a test suite runner.
- [`code\test\SDLTest_DrawCharacter`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4560) — Draw a character in the currently selected font.
- [`code\test\SDLTest_DrawString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4561) — Draw a UTF-8 string in the currently set font.
- [`code\test\SDLTest_ExecuteTestSuiteRunner`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4562) — Execute a test suite, using the configured run seed, execution key, filter, etc.
- [`code\test\SDLTest_FuzzerInit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4564) — Initializes the fuzzer for a test
- [`code\test\SDLTest_GenerateRunSeed`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4565) — Generates a random run seed string for the harness.
- [`code\test\SDLTest_GetFuzzerInvocationCount`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4566) — Get the invocation count for the fuzzer since last ...FuzzerInit.
- [`code\test\SDLTest_Log`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4567) — Prints given message with a timestamp in the TEST category and INFO priority.
- [`code\test\SDLTest_LogAllocations`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4568) — Print a log of any outstanding allocations
- [`code\test\SDLTest_LogError`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4570) — Prints given message with a timestamp in the TEST category and the ERROR priority.
- [`code\test\SDLTest_LogEscapedString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4571) — Prints given prefix and buffer.
- [`code\test\SDLTest_LogMessage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4572) — Prints given message with a timestamp in the TEST category and given priority.
- [`code\test\SDLTest_Md5Final`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4573)
- [`code\test\SDLTest_Md5Init`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4574)
- [`code\test\SDLTest_Md5Update`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4575) — update digest from variable length data
- [`code\test\SDLTest_PrintEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4577) — Print the details of an event.
- [`code\test\SDLTest_RandFillAllocations`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4578) — Fill allocations with random data
- [`code\test\SDLTest_RandomAsciiString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4579) — Generates random null-terminated string.
- [`code\test\SDLTest_RandomAsciiStringOfSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4580) — Generates random null-terminated string.
- [`code\test\SDLTest_RandomAsciiStringWithMaximumLength`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4581) — Generates random null-terminated string.
- [`code\test\SDLTest_RandomDouble`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4582)
- [`code\test\SDLTest_RandomFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4583)
- [`code\test\SDLTest_RandomIntegerInRange`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4584)
- [`code\test\SDLTest_RandomSint16`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4585)
- [`code\test\SDLTest_RandomSint16BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4586)
- [`code\test\SDLTest_RandomSint32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4587)
- [`code\test\SDLTest_RandomSint32BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4588)
- [`code\test\SDLTest_RandomSint64`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4589)
- [`code\test\SDLTest_RandomSint64BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4590)
- [`code\test\SDLTest_RandomSint8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4591)
- [`code\test\SDLTest_RandomSint8BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4592)
- [`code\test\SDLTest_RandomUint16`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4593)
- [`code\test\SDLTest_RandomUint16BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4594)
- [`code\test\SDLTest_RandomUint32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4595)
- [`code\test\SDLTest_RandomUint32BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4596)
- [`code\test\SDLTest_RandomUint64`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4597)
- [`code\test\SDLTest_RandomUint64BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4598)
- [`code\test\SDLTest_RandomUint8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4599)
- [`code\test\SDLTest_RandomUint8BoundaryValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4600)
- [`code\test\SDLTest_RandomUnitDouble`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4601)
- [`code\test\SDLTest_RandomUnitFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4602)
- [`code\test\SDLTest_TextWindowAddText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4607) — Add text to a multi-line text output window
- [`code\test\SDLTest_TextWindowAddTextWithLength`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4608) — Add text to a multi-line text output window
- [`code\test\SDLTest_TextWindowClear`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4609) — Clear the text in a multi-line text output window
- [`code\test\SDLTest_TextWindowCreate`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4610) — Create a multi-line text output window
- [`code\test\SDLTest_TextWindowDestroy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4611) — Free the storage associated with a multi-line text output window
- [`code\test\SDLTest_TextWindowDisplay`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4612) — Display a multi-line text output window
- [`code\test\SDLTest_TrackAllocations`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4613) — Start tracking SDL memory allocations

[All operator groups](../operators.en.md)
