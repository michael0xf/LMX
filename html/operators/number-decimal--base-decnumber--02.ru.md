# decnumber — decnumber/decSingle.h … decnumber/decimal64.h

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Группа: `number\decimal`.

<a id="library-base-decnumber"></a>
## decnumber

Десятичная арифметика с явными контекстами точности, округления и состояния. Сохранённые флаги состояния можно проверять без изменения текущего контекста.

[Справка библиотеки](../../docs/core_catalog/bindings/base_decnumber.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_decnumber.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_decnumber.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `decnumber/decSingle.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\decSingleFromBCD`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L57) | `extern decSingle * decSingleFromBCD ( decSingle * , int32_t , const uint8_t * , int32_t )` |
| [`number\decimal\decSingleFromPacked`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L58) | `extern decSingle * decSingleFromPacked ( decSingle * , int32_t , const uint8_t * )` |
| [`number\decimal\decSingleFromPackedChecked`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L59) | `extern decSingle * decSingleFromPackedChecked ( decSingle * , int32_t , const uint8_t * )` |
| [`number\decimal\decSingleFromString`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L60) | `extern decSingle * decSingleFromString ( decSingle * , const char * , decContext * )` |
| [`number\decimal\decSingleFromWider`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L61) | `extern decSingle * decSingleFromWider ( decSingle * , const decDouble * , decContext * )` |
| [`number\decimal\decSingleGetCoefficient`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L62) | `extern int32_t decSingleGetCoefficient ( const decSingle * , uint8_t * )` |
| [`number\decimal\decSingleGetExponent`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L63) | `extern int32_t decSingleGetExponent ( const decSingle * )` |
| [`number\decimal\decSingleRadix`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L77) | `extern uint32_t decSingleRadix ( const decSingle * )` |
| [`number\decimal\decSingleSetCoefficient`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L64) | `extern decSingle * decSingleSetCoefficient ( decSingle * , const uint8_t * , int32_t )` |
| [`number\decimal\decSingleSetExponent`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L65) | `extern decSingle * decSingleSetExponent ( decSingle * , decContext * , int32_t )` |
| [`number\decimal\decSingleShow`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L66) | `extern void decSingleShow ( const decSingle * , const char * )` |
| [`number\decimal\decSingleToBCD`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L67) | `extern int32_t decSingleToBCD ( const decSingle * , int32_t * , uint8_t * )` |
| [`number\decimal\decSingleToEngString`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L68) | `extern char * decSingleToEngString ( const decSingle * , char * )` |
| [`number\decimal\decSingleToPacked`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L69) | `extern int32_t decSingleToPacked ( const decSingle * , int32_t * , uint8_t * )` |
| [`number\decimal\decSingleToString`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L70) | `extern char * decSingleToString ( const decSingle * , char * )` |
| [`number\decimal\decSingleToWider`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L71) | `extern decDouble * decSingleToWider ( const decSingle * , decDouble * )` |
| [`number\decimal\decSingleVersion`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L78) | `extern const char * decSingleVersion ( void )` |
| [`number\decimal\decSingleZero`](../../third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L72) | `extern decSingle * decSingleZero ( decSingle * )` |

#### `decnumber/decimal128.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\decimal128Canonical`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L79) | `decimal128 * decimal128Canonical ( decimal128 * , const decimal128 * )` |
| [`number\decimal\decimal128FromNumber`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L73) | `decimal128 * decimal128FromNumber ( decimal128 * , const decNumber * , decContext * )` |
| [`number\decimal\decimal128FromString`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L68) | `decimal128 * decimal128FromString ( decimal128 * , const char * , decContext * )` |
| [`number\decimal\decimal128IsCanonical`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L78) | `uint32_t decimal128IsCanonical ( const decimal128 * )` |
| [`number\decimal\decimal128ToEngString`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L70) | `char * decimal128ToEngString ( const decimal128 * , char * )` |
| [`number\decimal\decimal128ToNumber`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L75) | `decNumber * decimal128ToNumber ( const decimal128 * , decNumber * )` |
| [`number\decimal\decimal128ToString`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L69) | `char * decimal128ToString ( const decimal128 * , char * )` |

#### `decnumber/decimal32.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\decimal32Canonical`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L79) | `decimal32 * decimal32Canonical ( decimal32 * , const decimal32 * )` |
| [`number\decimal\decimal32FromNumber`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L73) | `decimal32 * decimal32FromNumber ( decimal32 * , const decNumber * , decContext * )` |
| [`number\decimal\decimal32FromString`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L68) | `decimal32 * decimal32FromString ( decimal32 * , const char * , decContext * )` |
| [`number\decimal\decimal32IsCanonical`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L78) | `uint32_t decimal32IsCanonical ( const decimal32 * )` |
| [`number\decimal\decimal32ToEngString`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L70) | `char * decimal32ToEngString ( const decimal32 * , char * )` |
| [`number\decimal\decimal32ToNumber`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L75) | `decNumber * decimal32ToNumber ( const decimal32 * , decNumber * )` |
| [`number\decimal\decimal32ToString`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L69) | `char * decimal32ToString ( const decimal32 * , char * )` |

#### `decnumber/decimal64.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`number\decimal\decimal64Canonical`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L81) | `decimal64 * decimal64Canonical ( decimal64 * , const decimal64 * )` |
| [`number\decimal\decimal64FromNumber`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L75) | `decimal64 * decimal64FromNumber ( decimal64 * , const decNumber * , decContext * )` |
| [`number\decimal\decimal64FromString`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L70) | `decimal64 * decimal64FromString ( decimal64 * , const char * , decContext * )` |
| [`number\decimal\decimal64IsCanonical`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L80) | `uint32_t decimal64IsCanonical ( const decimal64 * )` |
| [`number\decimal\decimal64ToEngString`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L72) | `char * decimal64ToEngString ( const decimal64 * , char * )` |
| [`number\decimal\decimal64ToNumber`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L77) | `decNumber * decimal64ToNumber ( const decimal64 * , decNumber * )` |
| [`number\decimal\decimal64ToString`](../../third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L71) | `char * decimal64ToString ( const decimal64 * , char * )` |

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
