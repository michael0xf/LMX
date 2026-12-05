# decnumber — decnumber/decContext.h … decnumber/decQuad.h

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Группа: `number\decimal`.

<a id="library-base-decnumber"></a>
## decnumber

Десятичная арифметика с явными контекстами точности, округления и состояния. Сохранённые флаги состояния можно проверять без изменения текущего контекста.

[Справка библиотеки](../../docs/core_catalog/bindings/base_decnumber.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_decnumber.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_decnumber.lmx)

### Пример

Проверка наличия в сохранённом состоянии хотя бы одного бита из маски.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_decnumber\capi_29b390a260c00729(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | `5` — Saved status bitset. |
| `arg2` | `1` — Mask selecting the low bit. |

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_decnumber.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `decnumber/decContext.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\decContextClearStatus`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L237) | `extern decContext * decContextClearStatus ( decContext * , uint32_t )` |
| [`number\decimal\decContextDefault`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L238) | `extern decContext * decContextDefault ( decContext * , int32_t )` |
| [`number\decimal\decContextGetRounding`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L239) | `extern enum rounding decContextGetRounding ( decContext * )` |
| [`number\decimal\decContextGetStatus`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L240) | `extern uint32_t decContextGetStatus ( decContext * )` |
| [`number\decimal\decContextRestoreStatus`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L241) | `extern decContext * decContextRestoreStatus ( decContext * , uint32_t , uint32_t )` |
| [`number\decimal\decContextSaveStatus`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L242) | `extern uint32_t decContextSaveStatus ( decContext * , uint32_t )` |
| [`number\decimal\decContextSetRounding`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L243) | `extern decContext * decContextSetRounding ( decContext * , enum rounding )` |
| [`number\decimal\decContextSetStatus`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L244) | `extern decContext * decContextSetStatus ( decContext * , uint32_t )` |
| [`number\decimal\decContextSetStatusFromString`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L245) | `extern decContext * decContextSetStatusFromString ( decContext * , const char * )` |
| [`number\decimal\decContextSetStatusFromStringQuiet`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L246) | `extern decContext * decContextSetStatusFromStringQuiet ( decContext * , const char * )` |
| [`number\decimal\decContextSetStatusQuiet`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L247) | `extern decContext * decContextSetStatusQuiet ( decContext * , uint32_t )` |
| [`number\decimal\decContextStatusToString`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L248) | `extern const char * decContextStatusToString ( const decContext * )` |
| [`number\decimal\decContextTestEndian`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L249) | `extern int32_t decContextTestEndian ( uint8_t )` |
| [`number\decimal\decContextTestSavedStatus`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L250) | `extern uint32_t decContextTestSavedStatus ( uint32_t , uint32_t )` |
| [`number\decimal\decContextTestStatus`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L251) | `extern uint32_t decContextTestStatus ( decContext * , uint32_t )` |
| [`number\decimal\decContextZeroStatus`](../../third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L252) | `extern decContext * decContextZeroStatus ( decContext * )` |

#### `decnumber/decDouble.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\decDoubleAbs`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L83) | `extern decDouble * decDoubleAbs ( decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleAdd`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L84) | `extern decDouble * decDoubleAdd ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleAnd`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L85) | `extern decDouble * decDoubleAnd ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleCanonical`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L121) | `extern decDouble * decDoubleCanonical ( decDouble * , const decDouble * )` |
| [`number\decimal\decDoubleClass`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L128) | `extern enum decClass decDoubleClass ( const decDouble * )` |
| [`number\decimal\decDoubleClassString`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L129) | `extern const char * decDoubleClassString ( const decDouble * )` |
| [`number\decimal\decDoubleCompare`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L115) | `extern decDouble * decDoubleCompare ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleCompareSignal`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L116) | `extern decDouble * decDoubleCompareSignal ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleCompareTotal`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L117) | `extern decDouble * decDoubleCompareTotal ( decDouble * , const decDouble * , const decDouble * )` |
| [`number\decimal\decDoubleCompareTotalMag`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L118) | `extern decDouble * decDoubleCompareTotalMag ( decDouble * , const decDouble * , const decDouble * )` |
| [`number\decimal\decDoubleCopy`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L122) | `extern decDouble * decDoubleCopy ( decDouble * , const decDouble * )` |
| [`number\decimal\decDoubleCopyAbs`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L123) | `extern decDouble * decDoubleCopyAbs ( decDouble * , const decDouble * )` |
| [`number\decimal\decDoubleCopyNegate`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L124) | `extern decDouble * decDoubleCopyNegate ( decDouble * , const decDouble * )` |
| [`number\decimal\decDoubleCopySign`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L125) | `extern decDouble * decDoubleCopySign ( decDouble * , const decDouble * , const decDouble * )` |
| [`number\decimal\decDoubleDigits`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L130) | `extern uint32_t decDoubleDigits ( const decDouble * )` |
| [`number\decimal\decDoubleDivide`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L86) | `extern decDouble * decDoubleDivide ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleDivideInteger`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L87) | `extern decDouble * decDoubleDivideInteger ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleFMA`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L88) | `extern decDouble * decDoubleFMA ( decDouble * , const decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleFromBCD`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L59) | `extern decDouble * decDoubleFromBCD ( decDouble * , int32_t , const uint8_t * , int32_t )` |
| [`number\decimal\decDoubleFromInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L60) | `extern decDouble * decDoubleFromInt32 ( decDouble * , int32_t )` |
| [`number\decimal\decDoubleFromPacked`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L61) | `extern decDouble * decDoubleFromPacked ( decDouble * , int32_t , const uint8_t * )` |
| [`number\decimal\decDoubleFromPackedChecked`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L62) | `extern decDouble * decDoubleFromPackedChecked ( decDouble * , int32_t , const uint8_t * )` |
| [`number\decimal\decDoubleFromString`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L63) | `extern decDouble * decDoubleFromString ( decDouble * , const char * , decContext * )` |
| [`number\decimal\decDoubleFromUInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L64) | `extern decDouble * decDoubleFromUInt32 ( decDouble * , uint32_t )` |
| [`number\decimal\decDoubleFromWider`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L65) | `extern decDouble * decDoubleFromWider ( decDouble * , const decQuad * , decContext * )` |
| [`number\decimal\decDoubleGetCoefficient`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L66) | `extern int32_t decDoubleGetCoefficient ( const decDouble * , uint8_t * )` |
| [`number\decimal\decDoubleGetExponent`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L67) | `extern int32_t decDoubleGetExponent ( const decDouble * )` |
| [`number\decimal\decDoubleInvert`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L89) | `extern decDouble * decDoubleInvert ( decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleIsCanonical`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L131) | `extern uint32_t decDoubleIsCanonical ( const decDouble * )` |
| [`number\decimal\decDoubleIsFinite`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L132) | `extern uint32_t decDoubleIsFinite ( const decDouble * )` |
| [`number\decimal\decDoubleIsInfinite`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L133) | `extern uint32_t decDoubleIsInfinite ( const decDouble * )` |
| [`number\decimal\decDoubleIsInteger`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L134) | `extern uint32_t decDoubleIsInteger ( const decDouble * )` |
| [`number\decimal\decDoubleIsLogical`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L135) | `extern uint32_t decDoubleIsLogical ( const decDouble * )` |
| [`number\decimal\decDoubleIsNaN`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L136) | `extern uint32_t decDoubleIsNaN ( const decDouble * )` |
| [`number\decimal\decDoubleIsNegative`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L137) | `extern uint32_t decDoubleIsNegative ( const decDouble * )` |
| [`number\decimal\decDoubleIsNormal`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L138) | `extern uint32_t decDoubleIsNormal ( const decDouble * )` |
| [`number\decimal\decDoubleIsPositive`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L139) | `extern uint32_t decDoubleIsPositive ( const decDouble * )` |
| [`number\decimal\decDoubleIsSignaling`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L140) | `extern uint32_t decDoubleIsSignaling ( const decDouble * )` |
| [`number\decimal\decDoubleIsSignalling`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L141) | `extern uint32_t decDoubleIsSignalling ( const decDouble * )` |
| [`number\decimal\decDoubleIsSigned`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L142) | `extern uint32_t decDoubleIsSigned ( const decDouble * )` |
| [`number\decimal\decDoubleIsSubnormal`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L143) | `extern uint32_t decDoubleIsSubnormal ( const decDouble * )` |
| [`number\decimal\decDoubleIsZero`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L144) | `extern uint32_t decDoubleIsZero ( const decDouble * )` |
| [`number\decimal\decDoubleLogB`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L90) | `extern decDouble * decDoubleLogB ( decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleMax`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L91) | `extern decDouble * decDoubleMax ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleMaxMag`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L92) | `extern decDouble * decDoubleMaxMag ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleMin`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L93) | `extern decDouble * decDoubleMin ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleMinMag`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L94) | `extern decDouble * decDoubleMinMag ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleMinus`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L95) | `extern decDouble * decDoubleMinus ( decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleMultiply`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L96) | `extern decDouble * decDoubleMultiply ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleNextMinus`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L97) | `extern decDouble * decDoubleNextMinus ( decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleNextPlus`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L98) | `extern decDouble * decDoubleNextPlus ( decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleNextToward`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L99) | `extern decDouble * decDoubleNextToward ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleOr`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L100) | `extern decDouble * decDoubleOr ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoublePlus`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L101) | `extern decDouble * decDoublePlus ( decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleQuantize`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L102) | `extern decDouble * decDoubleQuantize ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleRadix`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L145) | `extern uint32_t decDoubleRadix ( const decDouble * )` |
| [`number\decimal\decDoubleReduce`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L103) | `extern decDouble * decDoubleReduce ( decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleRemainder`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L104) | `extern decDouble * decDoubleRemainder ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleRemainderNear`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L105) | `extern decDouble * decDoubleRemainderNear ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleRotate`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L106) | `extern decDouble * decDoubleRotate ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleSameQuantum`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L146) | `extern uint32_t decDoubleSameQuantum ( const decDouble * , const decDouble * )` |
| [`number\decimal\decDoubleScaleB`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L107) | `extern decDouble * decDoubleScaleB ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleSetCoefficient`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L68) | `extern decDouble * decDoubleSetCoefficient ( decDouble * , const uint8_t * , int32_t )` |
| [`number\decimal\decDoubleSetExponent`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L69) | `extern decDouble * decDoubleSetExponent ( decDouble * , decContext * , int32_t )` |
| [`number\decimal\decDoubleShift`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L108) | `extern decDouble * decDoubleShift ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleShow`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L70) | `extern void decDoubleShow ( const decDouble * , const char * )` |
| [`number\decimal\decDoubleSubtract`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L109) | `extern decDouble * decDoubleSubtract ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleToBCD`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L71) | `extern int32_t decDoubleToBCD ( const decDouble * , int32_t * , uint8_t * )` |
| [`number\decimal\decDoubleToEngString`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L72) | `extern char * decDoubleToEngString ( const decDouble * , char * )` |
| [`number\decimal\decDoubleToInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L73) | `extern int32_t decDoubleToInt32 ( const decDouble * , decContext * , enum rounding )` |
| [`number\decimal\decDoubleToInt32Exact`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L74) | `extern int32_t decDoubleToInt32Exact ( const decDouble * , decContext * , enum rounding )` |
| [`number\decimal\decDoubleToIntegralExact`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L111) | `extern decDouble * decDoubleToIntegralExact ( decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleToIntegralValue`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L110) | `extern decDouble * decDoubleToIntegralValue ( decDouble * , const decDouble * , decContext * , enum rounding )` |
| [`number\decimal\decDoubleToPacked`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L75) | `extern int32_t decDoubleToPacked ( const decDouble * , int32_t * , uint8_t * )` |
| [`number\decimal\decDoubleToString`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L76) | `extern char * decDoubleToString ( const decDouble * , char * )` |
| [`number\decimal\decDoubleToUInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L77) | `extern uint32_t decDoubleToUInt32 ( const decDouble * , decContext * , enum rounding )` |
| [`number\decimal\decDoubleToUInt32Exact`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L78) | `extern uint32_t decDoubleToUInt32Exact ( const decDouble * , decContext * , enum rounding )` |
| [`number\decimal\decDoubleToWider`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L79) | `extern decQuad * decDoubleToWider ( const decDouble * , decQuad * )` |
| [`number\decimal\decDoubleVersion`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L147) | `extern const char * decDoubleVersion ( void )` |
| [`number\decimal\decDoubleXor`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L112) | `extern decDouble * decDoubleXor ( decDouble * , const decDouble * , const decDouble * , decContext * )` |
| [`number\decimal\decDoubleZero`](../../third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L80) | `extern decDouble * decDoubleZero ( decDouble * )` |

#### `decnumber/decNumber.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\decNumberAbs`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L110) | `decNumber * decNumberAbs ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberAdd`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L111) | `decNumber * decNumberAdd ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberAnd`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L112) | `decNumber * decNumberAnd ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberClass`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L151) | `enum decClass decNumberClass ( const decNumber * , decContext * )` |
| [`number\decimal\decNumberClassToString`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L152) | `const char * decNumberClassToString ( enum decClass )` |
| [`number\decimal\decNumberCompare`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L113) | `decNumber * decNumberCompare ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberCompareSignal`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L114) | `decNumber * decNumberCompareSignal ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberCompareTotal`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L115) | `decNumber * decNumberCompareTotal ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberCompareTotalMag`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L116) | `decNumber * decNumberCompareTotalMag ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberCopy`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L153) | `decNumber * decNumberCopy ( decNumber * , const decNumber * )` |
| [`number\decimal\decNumberCopyAbs`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L154) | `decNumber * decNumberCopyAbs ( decNumber * , const decNumber * )` |
| [`number\decimal\decNumberCopyNegate`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L155) | `decNumber * decNumberCopyNegate ( decNumber * , const decNumber * )` |
| [`number\decimal\decNumberCopySign`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L156) | `decNumber * decNumberCopySign ( decNumber * , const decNumber * , const decNumber * )` |
| [`number\decimal\decNumberDivide`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L117) | `decNumber * decNumberDivide ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberDivideInteger`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L118) | `decNumber * decNumberDivideInteger ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberExp`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L119) | `decNumber * decNumberExp ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberFMA`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L120) | `decNumber * decNumberFMA ( decNumber * , const decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberFromInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L99) | `decNumber * decNumberFromInt32 ( decNumber * , int32_t )` |
| [`number\decimal\decNumberFromString`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L101) | `decNumber * decNumberFromString ( decNumber * , const char * , decContext * )` |
| [`number\decimal\decNumberFromUInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L100) | `decNumber * decNumberFromUInt32 ( decNumber * , uint32_t )` |
| [`number\decimal\decNumberGetBCD`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L106) | `uint8_t * decNumberGetBCD ( const decNumber * , uint8_t * )` |
| [`number\decimal\decNumberInvert`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L121) | `decNumber * decNumberInvert ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberIsNormal`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L165) | `int32_t decNumberIsNormal ( const decNumber * , decContext * )` |
| [`number\decimal\decNumberIsSubnormal`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L166) | `int32_t decNumberIsSubnormal ( const decNumber * , decContext * )` |
| [`number\decimal\decNumberLn`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L122) | `decNumber * decNumberLn ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberLog10`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L124) | `decNumber * decNumberLog10 ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberLogB`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L123) | `decNumber * decNumberLogB ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberMax`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L125) | `decNumber * decNumberMax ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberMaxMag`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L126) | `decNumber * decNumberMaxMag ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberMin`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L127) | `decNumber * decNumberMin ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberMinMag`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L128) | `decNumber * decNumberMinMag ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberMinus`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L129) | `decNumber * decNumberMinus ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberMultiply`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L130) | `decNumber * decNumberMultiply ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberNextMinus`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L157) | `decNumber * decNumberNextMinus ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberNextPlus`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L158) | `decNumber * decNumberNextPlus ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberNextToward`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L159) | `decNumber * decNumberNextToward ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberNormalize`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L131) | `decNumber * decNumberNormalize ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberOr`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L132) | `decNumber * decNumberOr ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberPlus`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L133) | `decNumber * decNumberPlus ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberPower`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L134) | `decNumber * decNumberPower ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberQuantize`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L135) | `decNumber * decNumberQuantize ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberReduce`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L136) | `decNumber * decNumberReduce ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberRemainder`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L137) | `decNumber * decNumberRemainder ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberRemainderNear`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L138) | `decNumber * decNumberRemainderNear ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberRescale`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L139) | `decNumber * decNumberRescale ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberRotate`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L140) | `decNumber * decNumberRotate ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberSameQuantum`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L141) | `decNumber * decNumberSameQuantum ( decNumber * , const decNumber * , const decNumber * )` |
| [`number\decimal\decNumberScaleB`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L142) | `decNumber * decNumberScaleB ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberSetBCD`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L107) | `decNumber * decNumberSetBCD ( decNumber * , const uint8_t * , uint32_t )` |
| [`number\decimal\decNumberShift`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L143) | `decNumber * decNumberShift ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberSquareRoot`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L144) | `decNumber * decNumberSquareRoot ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberSubtract`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L145) | `decNumber * decNumberSubtract ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberToEngString`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L103) | `char * decNumberToEngString ( const decNumber * , char * )` |
| [`number\decimal\decNumberToInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L105) | `int32_t decNumberToInt32 ( const decNumber * , decContext * )` |
| [`number\decimal\decNumberToIntegralExact`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L146) | `decNumber * decNumberToIntegralExact ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberToIntegralValue`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L147) | `decNumber * decNumberToIntegralValue ( decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberToString`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L102) | `char * decNumberToString ( const decNumber * , char * )` |
| [`number\decimal\decNumberToUInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L104) | `uint32_t decNumberToUInt32 ( const decNumber * , decContext * )` |
| [`number\decimal\decNumberTrim`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L160) | `decNumber * decNumberTrim ( decNumber * )` |
| [`number\decimal\decNumberVersion`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L161) | `const char * decNumberVersion ( void )` |
| [`number\decimal\decNumberXor`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L148) | `decNumber * decNumberXor ( decNumber * , const decNumber * , const decNumber * , decContext * )` |
| [`number\decimal\decNumberZero`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L162) | `decNumber * decNumberZero ( decNumber * )` |

#### `decnumber/decNumberLocal.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\decShowNum`](../../third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L354) | `extern void decShowNum ( const bcdnum * , const char * )` |

#### `decnumber/decPacked.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\decPackedFromNumber`](../../third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L47) | `uint8_t * decPackedFromNumber ( uint8_t * , int32_t , int32_t * , const decNumber * )` |
| [`number\decimal\decPackedToNumber`](../../third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L49) | `decNumber * decPackedToNumber ( const uint8_t * , int32_t , const int32_t * , decNumber * )` |

#### `decnumber/decQuad.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\decQuadAbs`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L105) | `extern decQuad * decQuadAbs ( decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadAdd`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L106) | `extern decQuad * decQuadAdd ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadAnd`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L107) | `extern decQuad * decQuadAnd ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadCanonical`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L143) | `extern decQuad * decQuadCanonical ( decQuad * , const decQuad * )` |
| [`number\decimal\decQuadClass`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L150) | `extern enum decClass decQuadClass ( const decQuad * )` |
| [`number\decimal\decQuadClassString`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L151) | `extern const char * decQuadClassString ( const decQuad * )` |
| [`number\decimal\decQuadCompare`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L137) | `extern decQuad * decQuadCompare ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadCompareSignal`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L138) | `extern decQuad * decQuadCompareSignal ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadCompareTotal`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L139) | `extern decQuad * decQuadCompareTotal ( decQuad * , const decQuad * , const decQuad * )` |
| [`number\decimal\decQuadCompareTotalMag`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L140) | `extern decQuad * decQuadCompareTotalMag ( decQuad * , const decQuad * , const decQuad * )` |
| [`number\decimal\decQuadCopy`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L144) | `extern decQuad * decQuadCopy ( decQuad * , const decQuad * )` |
| [`number\decimal\decQuadCopyAbs`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L145) | `extern decQuad * decQuadCopyAbs ( decQuad * , const decQuad * )` |
| [`number\decimal\decQuadCopyNegate`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L146) | `extern decQuad * decQuadCopyNegate ( decQuad * , const decQuad * )` |
| [`number\decimal\decQuadCopySign`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L147) | `extern decQuad * decQuadCopySign ( decQuad * , const decQuad * , const decQuad * )` |
| [`number\decimal\decQuadDigits`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L152) | `extern uint32_t decQuadDigits ( const decQuad * )` |
| [`number\decimal\decQuadDivide`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L108) | `extern decQuad * decQuadDivide ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadDivideInteger`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L109) | `extern decQuad * decQuadDivideInteger ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadFMA`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L110) | `extern decQuad * decQuadFMA ( decQuad * , const decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadFromBCD`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L83) | `extern decQuad * decQuadFromBCD ( decQuad * , int32_t , const uint8_t * , int32_t )` |
| [`number\decimal\decQuadFromInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L84) | `extern decQuad * decQuadFromInt32 ( decQuad * , int32_t )` |
| [`number\decimal\decQuadFromPacked`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L85) | `extern decQuad * decQuadFromPacked ( decQuad * , int32_t , const uint8_t * )` |
| [`number\decimal\decQuadFromPackedChecked`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L86) | `extern decQuad * decQuadFromPackedChecked ( decQuad * , int32_t , const uint8_t * )` |
| [`number\decimal\decQuadFromString`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L87) | `extern decQuad * decQuadFromString ( decQuad * , const char * , decContext * )` |
| [`number\decimal\decQuadFromUInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L88) | `extern decQuad * decQuadFromUInt32 ( decQuad * , uint32_t )` |
| [`number\decimal\decQuadGetCoefficient`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L89) | `extern int32_t decQuadGetCoefficient ( const decQuad * , uint8_t * )` |
| [`number\decimal\decQuadGetExponent`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L90) | `extern int32_t decQuadGetExponent ( const decQuad * )` |
| [`number\decimal\decQuadInvert`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L111) | `extern decQuad * decQuadInvert ( decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadIsCanonical`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L153) | `extern uint32_t decQuadIsCanonical ( const decQuad * )` |
| [`number\decimal\decQuadIsFinite`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L154) | `extern uint32_t decQuadIsFinite ( const decQuad * )` |
| [`number\decimal\decQuadIsInfinite`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L157) | `extern uint32_t decQuadIsInfinite ( const decQuad * )` |
| [`number\decimal\decQuadIsInteger`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L155) | `extern uint32_t decQuadIsInteger ( const decQuad * )` |
| [`number\decimal\decQuadIsLogical`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L156) | `extern uint32_t decQuadIsLogical ( const decQuad * )` |
| [`number\decimal\decQuadIsNaN`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L158) | `extern uint32_t decQuadIsNaN ( const decQuad * )` |
| [`number\decimal\decQuadIsNegative`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L159) | `extern uint32_t decQuadIsNegative ( const decQuad * )` |
| [`number\decimal\decQuadIsNormal`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L160) | `extern uint32_t decQuadIsNormal ( const decQuad * )` |
| [`number\decimal\decQuadIsPositive`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L161) | `extern uint32_t decQuadIsPositive ( const decQuad * )` |
| [`number\decimal\decQuadIsSignaling`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L162) | `extern uint32_t decQuadIsSignaling ( const decQuad * )` |
| [`number\decimal\decQuadIsSignalling`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L163) | `extern uint32_t decQuadIsSignalling ( const decQuad * )` |
| [`number\decimal\decQuadIsSigned`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L164) | `extern uint32_t decQuadIsSigned ( const decQuad * )` |
| [`number\decimal\decQuadIsSubnormal`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L165) | `extern uint32_t decQuadIsSubnormal ( const decQuad * )` |
| [`number\decimal\decQuadIsZero`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L166) | `extern uint32_t decQuadIsZero ( const decQuad * )` |
| [`number\decimal\decQuadLogB`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L112) | `extern decQuad * decQuadLogB ( decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadMax`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L113) | `extern decQuad * decQuadMax ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadMaxMag`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L114) | `extern decQuad * decQuadMaxMag ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadMin`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L115) | `extern decQuad * decQuadMin ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadMinMag`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L116) | `extern decQuad * decQuadMinMag ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadMinus`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L117) | `extern decQuad * decQuadMinus ( decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadMultiply`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L118) | `extern decQuad * decQuadMultiply ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadNextMinus`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L119) | `extern decQuad * decQuadNextMinus ( decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadNextPlus`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L120) | `extern decQuad * decQuadNextPlus ( decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadNextToward`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L121) | `extern decQuad * decQuadNextToward ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadOr`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L122) | `extern decQuad * decQuadOr ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadPlus`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L123) | `extern decQuad * decQuadPlus ( decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadQuantize`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L124) | `extern decQuad * decQuadQuantize ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadRadix`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L167) | `extern uint32_t decQuadRadix ( const decQuad * )` |
| [`number\decimal\decQuadReduce`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L125) | `extern decQuad * decQuadReduce ( decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadRemainder`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L126) | `extern decQuad * decQuadRemainder ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadRemainderNear`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L127) | `extern decQuad * decQuadRemainderNear ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadRotate`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L128) | `extern decQuad * decQuadRotate ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadSameQuantum`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L168) | `extern uint32_t decQuadSameQuantum ( const decQuad * , const decQuad * )` |
| [`number\decimal\decQuadScaleB`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L129) | `extern decQuad * decQuadScaleB ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadSetCoefficient`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L91) | `extern decQuad * decQuadSetCoefficient ( decQuad * , const uint8_t * , int32_t )` |
| [`number\decimal\decQuadSetExponent`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L92) | `extern decQuad * decQuadSetExponent ( decQuad * , decContext * , int32_t )` |
| [`number\decimal\decQuadShift`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L130) | `extern decQuad * decQuadShift ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadShow`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L93) | `extern void decQuadShow ( const decQuad * , const char * )` |
| [`number\decimal\decQuadSubtract`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L131) | `extern decQuad * decQuadSubtract ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadToBCD`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L94) | `extern int32_t decQuadToBCD ( const decQuad * , int32_t * , uint8_t * )` |
| [`number\decimal\decQuadToEngString`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L95) | `extern char * decQuadToEngString ( const decQuad * , char * )` |
| [`number\decimal\decQuadToInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L96) | `extern int32_t decQuadToInt32 ( const decQuad * , decContext * , enum rounding )` |
| [`number\decimal\decQuadToInt32Exact`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L97) | `extern int32_t decQuadToInt32Exact ( const decQuad * , decContext * , enum rounding )` |
| [`number\decimal\decQuadToIntegralExact`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L133) | `extern decQuad * decQuadToIntegralExact ( decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadToIntegralValue`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L132) | `extern decQuad * decQuadToIntegralValue ( decQuad * , const decQuad * , decContext * , enum rounding )` |
| [`number\decimal\decQuadToPacked`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L98) | `extern int32_t decQuadToPacked ( const decQuad * , int32_t * , uint8_t * )` |
| [`number\decimal\decQuadToString`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L99) | `extern char * decQuadToString ( const decQuad * , char * )` |
| [`number\decimal\decQuadToUInt32`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L100) | `extern uint32_t decQuadToUInt32 ( const decQuad * , decContext * , enum rounding )` |
| [`number\decimal\decQuadToUInt32Exact`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L101) | `extern uint32_t decQuadToUInt32Exact ( const decQuad * , decContext * , enum rounding )` |
| [`number\decimal\decQuadVersion`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L169) | `extern const char * decQuadVersion ( void )` |
| [`number\decimal\decQuadXor`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L134) | `extern decQuad * decQuadXor ( decQuad * , const decQuad * , const decQuad * , decContext * )` |
| [`number\decimal\decQuadZero`](../../third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L102) | `extern decQuad * decQuadZero ( decQuad * )` |

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
