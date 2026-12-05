# qcbor — qcbor/inc/qcbor/UsefulBuf.h … qcbor/inc/qcbor/qcbor_decode.h

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

<a id="library-storage-extra-qcbor"></a>
## qcbor

Декодирование CBOR сохраняет неподдерживаемые семантические теги вместе с данными для последующей обработки приложением.

[Справка библиотеки](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) · [Каталог операций](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx)

### Пример

Декодирование CBOR D9 03 E8 01 и получение тега 1000 целочисленного элемента 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_qcbor\capi_d5ae757195ca7bc1(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_pCtx` | A live QCBORDecodeContext initialized for normal decoding over bytes 0xd9,0x03,0xe8,0x01, after one successful QCBORDecode\_GetNext. |
| `arg_pItem` | The successfully decoded QCBORItem carrying integer value 1 and its unprocessed tag. |
| `arg_uIndex` | `0` — Index of the innermost retained tag. |

Условия примера:

- Tag support must be enabled; do not compile this test with QCBOR\_DISABLE\_TAGS.
- Keep the decode context and decoded item paired; large tag values can be mapped through context-owned state.
- The fixture owns the context, item and encoded bytes. Finish decoding and release any configured string allocator after the assertion.

В проверке примера ожидается: `1000`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `qcbor/inc/qcbor/UsefulBuf.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\binary\UsefulBufC_Unconst`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L697) | `static inline UsefulBuf UsefulBufC_Unconst ( const UsefulBufC UBC )` |
| [`document\binary\UsefulBufUtil_CopyDoubleToUint64`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L739) | Copy a double to a uint64\_t. `static inline uint64_t UsefulBufUtil_CopyDoubleToUint64 ( double d )` |
| [`document\binary\UsefulBufUtil_CopyFloatToUint32`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L725) | Copy a float to a uint32\_t. `static inline uint32_t UsefulBufUtil_CopyFloatToUint32 ( float f )` |
| [`document\binary\UsefulBufUtil_CopyUint32ToFloat`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L753) | Copy a uint32\_t to a float. `static inline float UsefulBufUtil_CopyUint32ToFloat ( uint32_t u32 )` |
| [`document\binary\UsefulBufUtil_CopyUint64ToDouble`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L767) | Copy a uint64\_t to a double. `static inline double UsefulBufUtil_CopyUint64ToDouble ( uint64_t u64 )` |
| [`document\binary\UsefulBuf_Compare`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L626) | Compare one UsefulBufC to another. `int UsefulBuf_Compare ( const UsefulBufC UB1 , const UsefulBufC UB2 )` |
| [`document\binary\UsefulBuf_Const`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L412) | Convert a non-const UsefulBuf to a const UsefulBufC. `static inline UsefulBufC UsefulBuf_Const ( const UsefulBuf UB )` |
| [`document\binary\UsefulBuf_Copy`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L543) | Copy one UsefulBuf into another. `static inline UsefulBufC UsefulBuf_Copy ( UsefulBuf Dest , const UsefulBufC Src )` |
| [`document\binary\UsefulBuf_CopyOffset`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L523) | Copy one UsefulBuf into another at an offset. `UsefulBufC UsefulBuf_CopyOffset ( UsefulBuf Dest , size_t uOffset , const UsefulBufC Src )` |
| [`document\binary\UsefulBuf_CopyPtr`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L574) | Copy a pointer into a UsefulBuf. `static inline UsefulBufC UsefulBuf_CopyPtr ( UsefulBuf Dest , const void * ptr , size_t uLen )` |
| [`document\binary\UsefulBuf_FindBytes`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L658) | Find one UsefulBufC in another. `size_t UsefulBuf_FindBytes ( UsefulBufC BytesToSearch , UsefulBufC BytesToFind )` |
| [`document\binary\UsefulBuf_FromSZ`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L499) | Convert a NULL-terminated string to a UsefulBufC. `static inline UsefulBufC UsefulBuf_FromSZ ( const char * szString )` |
| [`document\binary\UsefulBuf_Head`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L587) | Returns a truncation of a UsefulBufC. `static inline UsefulBufC UsefulBuf_Head ( UsefulBufC UB , size_t uAmount )` |
| [`document\binary\UsefulBuf_IsEmpty`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L372) | Check if a UsefulBuf is empty or not. `static inline int UsefulBuf_IsEmpty ( UsefulBuf UB )` |
| [`document\binary\UsefulBuf_IsEmptyC`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L382) | Check if a UsefulBufC is empty or not. `static inline int UsefulBuf_IsEmptyC ( UsefulBufC UB )` |
| [`document\binary\UsefulBuf_IsNULL`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L342) | Check if a UsefulBuf is NULLUsefulBuf or not. `static inline int UsefulBuf_IsNULL ( UsefulBuf UB )` |
| [`document\binary\UsefulBuf_IsNULLC`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L352) | Check if a UsefulBufC is NULLUsefulBufC or not. `static inline int UsefulBuf_IsNULLC ( UsefulBufC UB )` |
| [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L392) | Check if a UsefulBuf is NULLUsefulBuf or empty. `static inline int UsefulBuf_IsNULLOrEmpty ( UsefulBuf UB )` |
| [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L402) | Check if a UsefulBufC is NULLUsefulBufC or empty. `static inline int UsefulBuf_IsNULLOrEmptyC ( UsefulBufC UB )` |
| [`document\binary\UsefulBuf_IsValue`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L647) | Find first byte that is not a particular byte value. `size_t UsefulBuf_IsValue ( const UsefulBufC UB , uint8_t uValue )` |
| [`document\binary\UsefulBuf_OffsetToPointer`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L680) | Convert an offset to a pointer with bounds checking. `static inline const void * UsefulBuf_OffsetToPointer ( UsefulBufC UB , size_t uOffset )` |
| [`document\binary\UsefulBuf_PointerToOffset`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L669) | Convert a pointer to an offset with bounds checking. `static inline size_t UsefulBuf_PointerToOffset ( UsefulBufC UB , const void * p )` |
| [`document\binary\UsefulBuf_Set`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L555) | Set all bytes in a UsefulBuf to a value, for example to 0. `static inline UsefulBufC UsefulBuf_Set ( UsefulBuf pDest , uint8_t value )` |
| [`document\binary\UsefulBuf_Tail`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L603) | Returns bytes from the end of a UsefulBufC. `static inline UsefulBufC UsefulBuf_Tail ( UsefulBufC UB , size_t uAmount )` |
| [`document\binary\UsefulBuf_Unconst`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L432) | Convert a const UsefulBufC to a non-const UsefulBuf. `static inline UsefulBuf UsefulBuf_Unconst ( const UsefulBufC UBC )` |
| [`document\binary\UsefulInputBuf_BytesAvailable`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1535) | Check if there are unconsumed bytes. `static int UsefulInputBuf_BytesAvailable ( UsefulInputBuf * pUInBuf , size_t uLen )` |
| [`document\binary\UsefulInputBuf_BytesUnconsumed`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1524) | Returns the number of bytes from the cursor to the end of the buffer, the unconsumed bytes. `static size_t UsefulInputBuf_BytesUnconsumed ( UsefulInputBuf * pUInBuf )` |
| [`document\binary\UsefulInputBuf_GetBufferLength`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1739) | Gets the input buffer length. `static inline size_t UsefulInputBuf_GetBufferLength ( UsefulInputBuf * pUInBuf )` |
| [`document\binary\UsefulInputBuf_GetByte`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1617) | Get a byte out of the input buffer. `static inline uint8_t UsefulInputBuf_GetByte ( UsefulInputBuf * pUInBuf )` |
| [`document\binary\UsefulInputBuf_GetBytes`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1576) | Get pointer to bytes out of the input buffer. `const void * UsefulInputBuf_GetBytes ( UsefulInputBuf * pUInBuf , size_t uNum )` |
| [`document\binary\UsefulInputBuf_GetDouble`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1693) | Get a double out of the input buffer. `static double UsefulInputBuf_GetDouble ( UsefulInputBuf * pUInBuf )` |
| [`document\binary\UsefulInputBuf_GetError`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1726) | Get the error status. `static int UsefulInputBuf_GetError ( UsefulInputBuf * pUInBuf )` |
| [`document\binary\UsefulInputBuf_GetFloat`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1678) | Get a float out of the input buffer. `static float UsefulInputBuf_GetFloat ( UsefulInputBuf * pUInBuf )` |
| [`document\binary\UsefulInputBuf_GetUint16`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1632) | Get a uint16\_t out of the input buffer. `static inline uint16_t UsefulInputBuf_GetUint16 ( UsefulInputBuf * pUInBuf )` |
| [`document\binary\UsefulInputBuf_GetUint32`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1647) | Get a uint32\_t out of the input buffer. `static uint32_t UsefulInputBuf_GetUint32 ( UsefulInputBuf * pUInBuf )` |
| [`document\binary\UsefulInputBuf_GetUint64`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1662) | Get a uint64\_t out of the input buffer. `static uint64_t UsefulInputBuf_GetUint64 ( UsefulInputBuf * pUInBuf )` |
| [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1595) | Get UsefulBuf out of the input buffer. `static inline UsefulBufC UsefulInputBuf_GetUsefulBuf ( UsefulInputBuf * pUInBuf , size_t uNum )` |
| [`document\binary\UsefulInputBuf_Init`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1483) | Initialize the UsefulInputBuf structure before use. `static inline void UsefulInputBuf_Init ( UsefulInputBuf * pUInBuf , UsefulBufC UB )` |
| [`document\binary\UsefulInputBuf_OffsetToPointer`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1557) | Convert an offset to a pointer with bounds checking. `static const void * UsefulInputBuf_OffsetToPointer ( UsefulInputBuf * pUInBuf , size_t uOffset )` |
| [`document\binary\UsefulInputBuf_PointerToOffset`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1546) | Convert a pointer to an offset with bounds checking. `static size_t UsefulInputBuf_PointerToOffset ( UsefulInputBuf * pUInBuf , const void * p )` |
| [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1776) | Retrieve the undecoded input buffer. `static UsefulBufC UsefulInputBuf_RetrieveUndecodedInput ( UsefulInputBuf * pUInBuf )` |
| [`document\binary\UsefulInputBuf_Seek`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1510) | Sets the current position in input buffer. `static void UsefulInputBuf_Seek ( UsefulInputBuf * pUInBuf , size_t uPos )` |
| [`document\binary\UsefulInputBuf_SetBufferLength`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1764) | Alters the input buffer length (use with caution). `static void UsefulInputBuf_SetBufferLength ( UsefulInputBuf * pUInBuf , size_t uNewLen )` |
| [`document\binary\UsefulInputBuf_Tell`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1495) | Returns current position in input buffer. `static size_t UsefulInputBuf_Tell ( UsefulInputBuf * pUInBuf )` |
| [`document\binary\UsefulOutBuf_Advance`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1358) | Advance the amount output assuming it was written by the caller. `void UsefulOutBuf_Advance ( UsefulOutBuf * pUOutBuf , size_t uAmount )` |
| [`document\binary\UsefulOutBuf_AppendByte`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1170) | Append a byte to the UsefulOutBuf `static inline void UsefulOutBuf_AppendByte ( UsefulOutBuf * pUOutBuf , uint8_t byte )` |
| [`document\binary\UsefulOutBuf_AppendData`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1146) | Append bytes to the UsefulOutBuf. `static inline void UsefulOutBuf_AppendData ( UsefulOutBuf * pUOutBuf , const void * pBytes , size_t uLen )` |
| [`document\binary\UsefulOutBuf_AppendDouble`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1246) | Append a double to the UsefulOutBuf `static inline void UsefulOutBuf_AppendDouble ( UsefulOutBuf * pUOutBuf , double d )` |
| [`document\binary\UsefulOutBuf_AppendFloat`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1231) | Append a float to the UsefulOutBuf `static inline void UsefulOutBuf_AppendFloat ( UsefulOutBuf * pUOutBuf , float f )` |
| [`document\binary\UsefulOutBuf_AppendString`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1157) | Append a NULL-terminated string to the UsefulOutBuf `static inline void UsefulOutBuf_AppendString ( UsefulOutBuf * pUOutBuf , const char * szString )` |
| [`document\binary\UsefulOutBuf_AppendUint16`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1185) | Append an integer to the UsefulOutBuf `static inline void UsefulOutBuf_AppendUint16 ( UsefulOutBuf * pUOutBuf , uint16_t uInteger16 )` |
| [`document\binary\UsefulOutBuf_AppendUint32`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1200) | Append an integer to the UsefulOutBuf `static inline void UsefulOutBuf_AppendUint32 ( UsefulOutBuf * pUOutBuf , uint32_t uInteger32 )` |
| [`document\binary\UsefulOutBuf_AppendUint64`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1215) | Append an integer to the UsefulOutBuf `static inline void UsefulOutBuf_AppendUint64 ( UsefulOutBuf * pUOutBuf , uint64_t uInteger64 )` |
| [`document\binary\UsefulOutBuf_AppendUsefulBuf`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1132) | Append a UsefulBuf into the UsefulOutBuf. `static inline void UsefulOutBuf_AppendUsefulBuf ( UsefulOutBuf * pUOutBuf , UsefulBufC NewData )` |
| [`document\binary\UsefulOutBuf_AtStart`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L949) | Returns whether any data has been added to the UsefulOutBuf. `static inline int UsefulOutBuf_AtStart ( UsefulOutBuf * pUOutBuf )` |
| [`document\binary\UsefulOutBuf_CopyOut`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1392) | Copies the valid data into a supplied buffer `UsefulBufC UsefulOutBuf_CopyOut ( UsefulOutBuf * pUOutBuf , UsefulBuf Dest )` |
| [`document\binary\UsefulOutBuf_GetEndPosition`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L939) | Returns position of end of data in the UsefulOutBuf. `static inline size_t UsefulOutBuf_GetEndPosition ( UsefulOutBuf * pUOutBuf )` |
| [`document\binary\UsefulOutBuf_GetError`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1269) | Returns the current error status. `static inline int UsefulOutBuf_GetError ( UsefulOutBuf * pUOutBuf )` |
| [`document\binary\UsefulOutBuf_GetOutPlace`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1340) | Returns pointer and length of the output buffer not yet used. `static inline UsefulBuf UsefulOutBuf_GetOutPlace ( UsefulOutBuf * pUOutBuf )` |
| [`document\binary\UsefulOutBuf_Init`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L895) | Initialize and supply the actual output buffer. `void UsefulOutBuf_Init ( UsefulOutBuf * pUOutBuf , UsefulBuf Storage )` |
| [`document\binary\UsefulOutBuf_InsertByte`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1031) | Insert a byte into the UsefulOutBuf. `static inline void UsefulOutBuf_InsertByte ( UsefulOutBuf * pUOutBuf , uint8_t byte , size_t uPos )` |
| [`document\binary\UsefulOutBuf_InsertData`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1003) | Insert a data buffer into the UsefulOutBuf. `static inline void UsefulOutBuf_InsertData ( UsefulOutBuf * pUOutBuf , const void * pBytes , size_t uLen , size_t uPos )` |
| [`document\binary\UsefulOutBuf_InsertDouble`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1117) | Insert a double into the UsefulOutBuf. `static inline void UsefulOutBuf_InsertDouble ( UsefulOutBuf * pUOutBuf , double d , size_t uPos )` |
| [`document\binary\UsefulOutBuf_InsertFloat`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1100) | Insert a float into the UsefulOutBuf. `static inline void UsefulOutBuf_InsertFloat ( UsefulOutBuf * pUOutBuf , float f , size_t uPos )` |
| [`document\binary\UsefulOutBuf_InsertString`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1016) | Insert a NULL-terminated string into the UsefulOutBuf. `static inline void UsefulOutBuf_InsertString ( UsefulOutBuf * pUOutBuf , const char * szString , size_t uPos )` |
| [`document\binary\UsefulOutBuf_InsertUint16`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1048) | Insert a 16-bit integer into the UsefulOutBuf. `static inline void UsefulOutBuf_InsertUint16 ( UsefulOutBuf * pUOutBuf , uint16_t uInteger16 , size_t uPos )` |
| [`document\binary\UsefulOutBuf_InsertUint32`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1065) | Insert a 32-bit integer into the UsefulOutBuf. `static inline void UsefulOutBuf_InsertUint32 ( UsefulOutBuf * pUOutBuf , uint32_t uInteger32 , size_t uPos )` |
| [`document\binary\UsefulOutBuf_InsertUint64`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1082) | Insert a 64-bit integer into the UsefulOutBuf. `static inline void UsefulOutBuf_InsertUint64 ( UsefulOutBuf * pUOutBuf , uint64_t uInteger64 , size_t uPos )` |
| [`document\binary\UsefulOutBuf_InsertUsefulBuf`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L986) | Inserts bytes into the UsefulOutBuf. `void UsefulOutBuf_InsertUsefulBuf ( UsefulOutBuf * pUOutBuf , UsefulBufC NewData , size_t uPos )` |
| [`document\binary\UsefulOutBuf_IsBufferNULL`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1311) | Returns 1 if buffer given to UsefulOutBuf\_Init() was NULL. `static inline int UsefulOutBuf_IsBufferNULL ( UsefulOutBuf * pUOutBuf )` |
| [`document\binary\UsefulOutBuf_OutUBuf`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1376) | Returns the resulting valid data in a UsefulOutBuf `UsefulBufC UsefulOutBuf_OutUBuf ( UsefulOutBuf * pUOutBuf )` |
| [`document\binary\UsefulOutBuf_Reset`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L922) | Reset a UsefulOutBuf for re use. `static inline void UsefulOutBuf_Reset ( UsefulOutBuf * pUOutBuf )` |
| [`document\binary\UsefulOutBuf_RetrieveOutputStorage`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1422) | Retrieve the storage buffer passed in to UsefulOutBuf\_Init(). `static UsefulBuf UsefulOutBuf_RetrieveOutputStorage ( UsefulOutBuf * pUOutBuf )` |
| [`document\binary\UsefulOutBuf_RoomLeft`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1283) | Returns number of bytes unused used in the output buffer. `static inline size_t UsefulOutBuf_RoomLeft ( UsefulOutBuf * pUOutBuf )` |
| [`document\binary\UsefulOutBuf_SubString`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1406) | Return a substring of the output data. `UsefulBufC UsefulOutBuf_SubString ( UsefulOutBuf * pUOutBuf , const size_t uStart , const size_t uLen )` |
| [`document\binary\UsefulOutBuf_WillItFit`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/UsefulBuf.h#L1298) | Returns 1 if some number of bytes will fit in the UsefulOutBuf. `static inline int UsefulOutBuf_WillItFit ( UsefulOutBuf * pUOutBuf , size_t uLen )` |

#### `qcbor/inc/qcbor/qcbor_common.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\binary\qcbor_err_to_str`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_common.h#L583) | Get string describing an error code. `const char * qcbor_err_to_str ( QCBORError uErr )` |

#### `qcbor/inc/qcbor/qcbor_decode.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\binary\QCBORDecode_EndCheck`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1126) | Tell whether cursor is at end of the input. `QCBORError QCBORDecode_EndCheck ( QCBORDecodeContext * pCtx )` |
| [`document\binary\QCBORDecode_Finish`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1228) | Check that a decode completed successfully. `QCBORError QCBORDecode_Finish ( QCBORDecodeContext * pCtx )` |
| [`document\binary\QCBORDecode_GetAndResetError`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1314) | Get and reset the decoding error. `static QCBORError QCBORDecode_GetAndResetError ( QCBORDecodeContext * pCtx )` |
| [`document\binary\QCBORDecode_GetError`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1301) | Get the decoding error. `static QCBORError QCBORDecode_GetError ( QCBORDecodeContext * pCtx )` |
| [`document\binary\QCBORDecode_GetNext`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L996) | Preorder traversal like QCBORDecode\_VGetNext() without use of internal error state. `QCBORError QCBORDecode_GetNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )` |
| [`document\binary\QCBORDecode_GetNextWithTags`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1622) | `QCBORError QCBORDecode_GetNextWithTags ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem , QCBORTagListOut * pTagList )` |
| [`document\binary\QCBORDecode_GetNthTag`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1163) | Returns the tag numbers for an item. `uint64_t QCBORDecode_GetNthTag ( QCBORDecodeContext * pCtx , const QCBORItem * pItem , uint32_t uIndex )` |
| [`document\binary\QCBORDecode_GetNthTagOfLast`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1186) | Returns the tag numbers for last-decoded item. `uint64_t QCBORDecode_GetNthTagOfLast ( const QCBORDecodeContext * pCtx , uint32_t uIndex )` |
| [`document\binary\QCBORDecode_Init`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L704) | Initialize the CBOR decoder context. `void QCBORDecode_Init ( QCBORDecodeContext * pCtx , UsefulBufC EncodedCBOR , QCBORDecodeMode nMode )` |
| [`document\binary\QCBORDecode_IsNotWellFormedError`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1324) | Whether an error indicates non-well-formed CBOR. `static bool QCBORDecode_IsNotWellFormedError ( QCBORError uErr )` |
| [`document\binary\QCBORDecode_IsTagged`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1582) | `bool QCBORDecode_IsTagged ( QCBORDecodeContext * pCtx , const QCBORItem * pItem , uint64_t uTag )` |
| [`document\binary\QCBORDecode_IsUnrecoverableError`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1347) | Whether a decoding error is recoverable. `static bool QCBORDecode_IsUnrecoverableError ( QCBORError uErr )` |
| [`document\binary\QCBORDecode_PartialFinish`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1257) | Return number of bytes consumed so far. `QCBORError QCBORDecode_PartialFinish ( QCBORDecodeContext * pCtx , size_t * puConsumed )` |
| [`document\binary\QCBORDecode_PeekNext`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1064) | Get the next data item without consuming it without use of internal error state. `QCBORError QCBORDecode_PeekNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )` |
| [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1270) | Retrieve the undecoded input buffer. `static UsefulBufC QCBORDecode_RetrieveUndecodedInput ( QCBORDecodeContext * pCtx )` |
| [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1552) | `void QCBORDecode_SetCallerConfiguredTagList ( QCBORDecodeContext * pCtx , const QCBORTagListIn * pTagList )` |
| [`document\binary\QCBORDecode_SetError`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1371) | Manually set error condition, or set user-defined error. `static void QCBORDecode_SetError ( QCBORDecodeContext * pCtx , QCBORError uError )` |
| [`document\binary\QCBORDecode_SetMemPool`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L754) | Set up the MemPool string allocator for indefinite-length strings. `QCBORError QCBORDecode_SetMemPool ( QCBORDecodeContext * pCtx , UsefulBuf MemPool , bool bAllStrings )` |
| [`document\binary\QCBORDecode_SetUpAllocator`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L793) | Sets up a custom string allocator for indefinite-length strings `void QCBORDecode_SetUpAllocator ( QCBORDecodeContext * pCtx , QCBORStringAllocate pfAllocateFunction , void * pAllocateContext , bool bAllStrings )` |
| [`document\binary\QCBORDecode_Tell`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1110) | Get the current traversal cursort offset in the input CBOR. `static uint32_t QCBORDecode_Tell ( QCBORDecodeContext * pCtx )` |
| [`document\binary\QCBORDecode_VGetNext`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L979) | `void QCBORDecode_VGetNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )` |
| [`document\binary\QCBORDecode_VGetNextConsume`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1022) | Get the next item, fully consuming it if it is a map or array. `void QCBORDecode_VGetNextConsume ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )` |
| [`document\binary\QCBORDecode_VPeekNext`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1049) | Get the next data item without consuming it. `void QCBORDecode_VPeekNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )` |
| [`document\binary\QCBOR_Int64ToInt16`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1431) | `static inline int QCBOR_Int64ToInt16 ( int64_t src , int16_t * dest )` |
| [`document\binary\QCBOR_Int64ToInt32`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1420) | Convert int64\_t to smaller integers safely. `static inline int QCBOR_Int64ToInt32 ( int64_t src , int32_t * dest )` |
| [`document\binary\QCBOR_Int64ToInt8`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1442) | `static inline int QCBOR_Int64ToInt8 ( int64_t src , int8_t * dest )` |
| [`document\binary\QCBOR_Int64ToUInt16`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1470) | `static inline int QCBOR_Int64ToUInt16 ( int64_t src , uint16_t * dest )` |
| [`document\binary\QCBOR_Int64ToUInt32`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1453) | `static inline int QCBOR_Int64ToUInt32 ( int64_t src , uint32_t * dest )` |
| [`document\binary\QCBOR_Int64ToUInt64`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1492) | `static inline int QCBOR_Int64ToUInt64 ( int64_t src , uint64_t * dest )` |
| [`document\binary\QCBOR_Int64ToUInt8`](../../third_party/lmx_c99_compact/vendor/qcbor/inc/qcbor/qcbor_decode.h#L1481) | `static inline int QCBOR_Int64ToUInt8 ( int64_t src , uint8_t * dest )` |

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
