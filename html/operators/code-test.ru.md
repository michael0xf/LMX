# Проверки программ

[Все группы операторов](../operators.ru.md)

Группа: `code\test`.

<a id="library-platform-extra-sdl3"></a>
## SDL3

Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `SDL3/SDL_test_assert.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\test\SDLTest_Assert`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L57) | Assert that logs and break execution flow on failures. `void SDLCALL SDLTest_Assert ( int assertCondition , SDL_PRINTF_FORMAT_STRING const char * assertDescription , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`code\test\SDLTest_AssertCheck`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L67) | Assert for test cases that logs but does not break execution flow on failures. `int SDLCALL SDLTest_AssertCheck ( int assertCondition , SDL_PRINTF_FORMAT_STRING const char * assertDescription , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`code\test\SDLTest_AssertPass`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L74) | Explicitly pass without checking an assertion condition. `void SDLCALL SDLTest_AssertPass ( SDL_PRINTF_FORMAT_STRING const char * assertDescription , ... ) SDL_PRINTF_VARARG_FUNC ( 1 )` |
| [`code\test\SDLTest_AssertSummaryToTestResult`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L91) | `int SDLCALL SDLTest_AssertSummaryToTestResult ( void )` |
| [`code\test\SDLTest_LogAssertSummary`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L84) | `void SDLCALL SDLTest_LogAssertSummary ( void )` |
| [`code\test\SDLTest_ResetAssertSummary`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_assert.h#L79) | `void SDLCALL SDLTest_ResetAssertSummary ( void )` |

#### `SDL3/SDL_test_common.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\test\SDLTest_CommonArg`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L203) | Process one common argument. `int SDLCALL SDLTest_CommonArg ( SDLTest_CommonState * state , int index )` |
| [`code\test\SDLTest_CommonCreateState`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L184) | Parse command line parameters and create common state. `SDLTest_CommonState * SDLCALL SDLTest_CommonCreateState ( char * * argv , SDL_InitFlags flags )` |
| [`code\test\SDLTest_CommonDefaultArgs`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L238) | Easy argument handling when test app doesn't need any custom args. `bool SDLCALL SDLTest_CommonDefaultArgs ( SDLTest_CommonState * state , int argc , char * * argv )` |
| [`code\test\SDLTest_CommonDestroyState`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L193) | Free the common state object. `void SDLCALL SDLTest_CommonDestroyState ( SDLTest_CommonState * state )` |
| [`code\test\SDLTest_CommonDrawWindowInfo`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L285) | Draws various window information (position, size, etc.) to the renderer. `void SDLCALL SDLTest_CommonDrawWindowInfo ( SDL_Renderer * renderer , SDL_Window * window , float * usedHeight )` |
| [`code\test\SDLTest_CommonEvent`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L256) | Common event handler for test windows if you use a standard SDL\_main. `void SDLCALL SDLTest_CommonEvent ( SDLTest_CommonState * state , SDL_Event * event , int * done )` |
| [`code\test\SDLTest_CommonEventMainCallbacks`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L267) | Common event handler for test windows if you use SDL\_AppEvent. `SDL_AppResult SDLCALL SDLTest_CommonEventMainCallbacks ( SDLTest_CommonState * state , const SDL_Event * event )` |
| [`code\test\SDLTest_CommonInit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L227) | `bool SDLCALL SDLTest_CommonInit ( SDLTest_CommonState * state )` |
| [`code\test\SDLTest_CommonLogUsage`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L218) | Logs command line usage info. `void SDLCALL SDLTest_CommonLogUsage ( SDLTest_CommonState * state , const char * argv0 , const char * * options )` |
| [`code\test\SDLTest_CommonQuit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L275) | `void SDLCALL SDLTest_CommonQuit ( SDLTest_CommonState * state )` |
| [`code\test\SDLTest_PrintEvent`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_common.h#L247) | Print the details of an event. `void SDLCALL SDLTest_PrintEvent ( const SDL_Event * event )` |

#### `SDL3/SDL_test_compare.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\test\SDLTest_CompareMemory`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_compare.h#L69) | Compares 2 memory blocks for equality `int SDLCALL SDLTest_CompareMemory ( const void * actual , size_t size_actual , const void * reference , size_t size_reference )` |
| [`code\test\SDLTest_CompareSurfaces`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_compare.h#L54) | Compares a surface and with reference image data for equality `int SDLCALL SDLTest_CompareSurfaces ( SDL_Surface * surface , SDL_Surface * referenceSurface , int allowable_error )` |
| [`code\test\SDLTest_CompareSurfacesIgnoreTransparentPixels`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_compare.h#L55) | `int SDLCALL SDLTest_CompareSurfacesIgnoreTransparentPixels ( SDL_Surface * surface , SDL_Surface * referenceSurface , int allowable_error )` |

#### `SDL3/SDL_test_crc32.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\test\SDLTest_Crc32Calc`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L96) | calculate a crc32 from a data block `bool SDLCALL SDLTest_Crc32Calc ( SDLTest_Crc32Context * crcContext , CrcUint8 * inBuf , CrcUint32 inLen , CrcUint32 * crc32 )` |
| [`code\test\SDLTest_Crc32CalcBuffer`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L101) | `bool SDLCALL SDLTest_Crc32CalcBuffer ( SDLTest_Crc32Context * crcContext , CrcUint8 * inBuf , CrcUint32 inLen , CrcUint32 * crc32 )` |
| [`code\test\SDLTest_Crc32CalcEnd`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L100) | `bool SDLCALL SDLTest_Crc32CalcEnd ( SDLTest_Crc32Context * crcContext , CrcUint32 * crc32 )` |
| [`code\test\SDLTest_Crc32CalcStart`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L99) | `bool SDLCALL SDLTest_Crc32CalcStart ( SDLTest_Crc32Context * crcContext , CrcUint32 * crc32 )` |
| [`code\test\SDLTest_Crc32Done`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L113) | clean up CRC context `bool SDLCALL SDLTest_Crc32Done ( SDLTest_Crc32Context * crcContext )` |
| [`code\test\SDLTest_Crc32Init`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_crc32.h#L82) | Initialize the CRC context `bool SDLCALL SDLTest_Crc32Init ( SDLTest_Crc32Context * crcContext )` |

#### `SDL3/SDL_test_font.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\test\SDLTest_CleanupTextDrawing`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L161) | `void SDLCALL SDLTest_CleanupTextDrawing ( void )` |
| [`code\test\SDLTest_DrawCharacter`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L57) | Draw a string in the currently set font. `bool SDLCALL SDLTest_DrawCharacter ( SDL_Renderer * renderer , float x , float y , Uint32 c )` |
| [`code\test\SDLTest_DrawString`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L71) | Draw a UTF-8 string in the currently set font. `bool SDLCALL SDLTest_DrawString ( SDL_Renderer * renderer , float x , float y , const char * s )` |
| [`code\test\SDLTest_TextWindowAddText`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L123) | Add text to a multi-line text output window `void SDLCALL SDLTest_TextWindowAddText ( SDLTest_TextWindow * textwin , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`code\test\SDLTest_TextWindowAddTextWithLength`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L138) | Add text to a multi-line text output window `void SDLCALL SDLTest_TextWindowAddTextWithLength ( SDLTest_TextWindow * textwin , const char * text , size_t len )` |
| [`code\test\SDLTest_TextWindowClear`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L147) | Clear the text in a multi-line text output window `void SDLCALL SDLTest_TextWindowClear ( SDLTest_TextWindow * textwin )` |
| [`code\test\SDLTest_TextWindowCreate`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L96) | Create a multi-line text output window `SDLTest_TextWindow * SDLCALL SDLTest_TextWindowCreate ( float x , float y , float w , float h )` |
| [`code\test\SDLTest_TextWindowDestroy`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L156) | Free the storage associated with a multi-line text output window `void SDLCALL SDLTest_TextWindowDestroy ( SDLTest_TextWindow * textwin )` |
| [`code\test\SDLTest_TextWindowDisplay`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_font.h#L108) | Display a multi-line text output window `void SDLCALL SDLTest_TextWindowDisplay ( SDLTest_TextWindow * textwin , SDL_Renderer * renderer )` |

#### `SDL3/SDL_test_fuzzer.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\test\SDLTest_FuzzerInit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L60) | Initializes the fuzzer for a test `void SDLCALL SDLTest_FuzzerInit ( Uint64 execKey )` |
| [`code\test\SDLTest_GetFuzzerInvocationCount`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L363) | Get the invocation count for the fuzzer since last ...FuzzerInit. `int SDLCALL SDLTest_GetFuzzerInvocationCount ( void )` |
| [`code\test\SDLTest_RandomAsciiString`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L330) | Generates random null-terminated string. `char * SDLCALL SDLTest_RandomAsciiString ( void )` |
| [`code\test\SDLTest_RandomAsciiStringOfSize`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L356) | Generates random null-terminated string. `char * SDLCALL SDLTest_RandomAsciiStringOfSize ( int size )` |
| [`code\test\SDLTest_RandomAsciiStringWithMaximumLength`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L343) | Generates random null-terminated string. `char * SDLCALL SDLTest_RandomAsciiStringWithMaximumLength ( int maxLength )` |
| [`code\test\SDLTest_RandomDouble`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L138) | `double SDLCALL SDLTest_RandomDouble ( void )` |
| [`code\test\SDLTest_RandomFloat`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L132) | `float SDLCALL SDLTest_RandomFloat ( void )` |
| [`code\test\SDLTest_RandomIntegerInRange`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L319) | `Sint32 SDLCALL SDLTest_RandomIntegerInRange ( Sint32 min , Sint32 max )` |
| [`code\test\SDLTest_RandomSint16`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L88) | `Sint16 SDLCALL SDLTest_RandomSint16 ( void )` |
| [`code\test\SDLTest_RandomSint16BoundaryValue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L264) | `Sint16 SDLCALL SDLTest_RandomSint16BoundaryValue ( Sint16 boundary1 , Sint16 boundary2 , bool validDomain )` |
| [`code\test\SDLTest_RandomSint32`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L95) | `Sint32 SDLCALL SDLTest_RandomSint32 ( void )` |
| [`code\test\SDLTest_RandomSint32BoundaryValue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L285) | `Sint32 SDLCALL SDLTest_RandomSint32BoundaryValue ( Sint32 boundary1 , Sint32 boundary2 , bool validDomain )` |
| [`code\test\SDLTest_RandomSint64`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L116) | `Sint64 SDLCALL SDLTest_RandomSint64 ( void )` |
| [`code\test\SDLTest_RandomSint64BoundaryValue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L306) | `Sint64 SDLCALL SDLTest_RandomSint64BoundaryValue ( Sint64 boundary1 , Sint64 boundary2 , bool validDomain )` |
| [`code\test\SDLTest_RandomSint8`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L74) | `Sint8 SDLCALL SDLTest_RandomSint8 ( void )` |
| [`code\test\SDLTest_RandomSint8BoundaryValue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L243) | `Sint8 SDLCALL SDLTest_RandomSint8BoundaryValue ( Sint8 boundary1 , Sint8 boundary2 , bool validDomain )` |
| [`code\test\SDLTest_RandomUint16`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L81) | `Uint16 SDLCALL SDLTest_RandomUint16 ( void )` |
| [`code\test\SDLTest_RandomUint16BoundaryValue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L180) | `Uint16 SDLCALL SDLTest_RandomUint16BoundaryValue ( Uint16 boundary1 , Uint16 boundary2 , bool validDomain )` |
| [`code\test\SDLTest_RandomUint32`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L102) | `Uint32 SDLCALL SDLTest_RandomUint32 ( void )` |
| [`code\test\SDLTest_RandomUint32BoundaryValue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L201) | `Uint32 SDLCALL SDLTest_RandomUint32BoundaryValue ( Uint32 boundary1 , Uint32 boundary2 , bool validDomain )` |
| [`code\test\SDLTest_RandomUint64`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L109) | `Uint64 SDLTest_RandomUint64 ( void )` |
| [`code\test\SDLTest_RandomUint64BoundaryValue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L222) | `Uint64 SDLCALL SDLTest_RandomUint64BoundaryValue ( Uint64 boundary1 , Uint64 boundary2 , bool validDomain )` |
| [`code\test\SDLTest_RandomUint8`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L67) | `Uint8 SDLCALL SDLTest_RandomUint8 ( void )` |
| [`code\test\SDLTest_RandomUint8BoundaryValue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L159) | `Uint8 SDLCALL SDLTest_RandomUint8BoundaryValue ( Uint8 boundary1 , Uint8 boundary2 , bool validDomain )` |
| [`code\test\SDLTest_RandomUnitDouble`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L126) | `double SDLCALL SDLTest_RandomUnitDouble ( void )` |
| [`code\test\SDLTest_RandomUnitFloat`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_fuzzer.h#L121) | `float SDLCALL SDLTest_RandomUnitFloat ( void )` |

#### `SDL3/SDL_test_harness.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\test\SDLTest_CreateTestSuiteRunner`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L126) | Create a new test suite runner, that will execute the given test suites. `SDLTest_TestSuiteRunner * SDLCALL SDLTest_CreateTestSuiteRunner ( SDLTest_CommonState * state , SDLTest_TestSuiteReference * testSuites [ ] )` |
| [`code\test\SDLTest_DestroyTestSuiteRunner`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L134) | Destroy a test suite runner. `void SDLCALL SDLTest_DestroyTestSuiteRunner ( SDLTest_TestSuiteRunner * runner )` |
| [`code\test\SDLTest_ExecuteTestSuiteRunner`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L143) | Execute a test suite, using the configured run seed, execution key, filter, etc. `int SDLCALL SDLTest_ExecuteTestSuiteRunner ( SDLTest_TestSuiteRunner * runner )` |
| [`code\test\SDLTest_GenerateRunSeed`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_harness.h#L110) | Generates a random run seed string for the harness. `char * SDLCALL SDLTest_GenerateRunSeed ( char * buffer , int length )` |

#### `SDL3/SDL_test_log.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\test\SDLTest_Log`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L58) | Prints given message with a timestamp in the TEST category and INFO priority. `void SDLCALL SDLTest_Log ( SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 1 )` |
| [`code\test\SDLTest_LogError`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L75) | Prints given message with a timestamp in the TEST category and the ERROR priority. `void SDLCALL SDLTest_LogError ( SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 1 )` |
| [`code\test\SDLTest_LogEscapedString`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L68) | Prints given prefix and buffer. `void SDLCALL SDLTest_LogEscapedString ( const char * prefix , const void * buffer , size_t size )` |
| [`code\test\SDLTest_LogMessage`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_log.h#L51) | Prints given message with a timestamp in the TEST category and given priority. `void SDLCALL SDLTest_LogMessage ( SDL_LogPriority priority , SDL_PRINTF_FORMAT_STRING const char * fmt , ... )` |

#### `SDL3/SDL_test_md5.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\test\SDLTest_Md5Final`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_md5.h#L114) | `void SDLCALL SDLTest_Md5Final ( SDLTest_Md5Context * mdContext )` |
| [`code\test\SDLTest_Md5Init`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_md5.h#L89) | `void SDLCALL SDLTest_Md5Init ( SDLTest_Md5Context * mdContext )` |
| [`code\test\SDLTest_Md5Update`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_md5.h#L102) | update digest from variable length data `void SDLCALL SDLTest_Md5Update ( SDLTest_Md5Context * mdContext , unsigned char * inBuf , unsigned int inLen )` |

#### `SDL3/SDL_test_memory.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\test\SDLTest_LogAllocations`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L58) | Print a log of any outstanding allocations `void SDLCALL SDLTest_LogAllocations ( void )` |
| [`code\test\SDLTest_RandFillAllocations`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L51) | Fill allocations with random data `void SDLCALL SDLTest_RandFillAllocations ( void )` |
| [`code\test\SDLTest_TrackAllocations`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_test_memory.h#L44) | Start tracking SDL memory allocations `void SDLCALL SDLTest_TrackAllocations ( void )` |

[Все группы операторов](../operators.ru.md)
