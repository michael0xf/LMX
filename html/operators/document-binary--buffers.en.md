# Byte buffers

Byte buffers — the MPack and QCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L3549) | MessagePack readers, writers, tags and trees. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L11788) | CBOR encoding and decoding with semantic tags. |

<a id="purpose-buffers"></a>
## Byte buffers

A buffer is described by an address and length; a slice changes the available range. UsefulBuf operations copy and compare bytes, while numeric load/store helpers account for format byte order.

### Ranges, slices and copying

| Arguments | Meaning and use |
| --- | --- |
| `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `UB`, `Dest`, `UBC`, `Src`, `UB1`, `UB2`, `pDest`, `ptr` | A UsefulBuf range contains an address and length. Dest is the copy destination and Src the source; UB1/UB2 are compared as byte ranges. |
| `uOffset`, `uAmount` | A byte offset, slice length or new buffer length. Realloc variants take the old allocation, used length and required capacity. |
| `BytesToSearch`, `BytesToFind`, `szString`, `value`, `d`, `f`, `u32`, `u64` | A searched/search range, string or scalar to convert between a number and its bit representation. |

- [`document\binary\UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L22824)
- [`document\binary\UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L22825) — Copy a double to a uint64_t.
- [`document\binary\UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L22826) — Copy a float to a uint32_t.
- [`document\binary\UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L22827) — Copy a uint32_t to a float.
- [`document\binary\UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L22828) — Copy a uint64_t to a double.
- [`document\binary\UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L22829) — Compare one UsefulBufC to another.
- [`document\binary\UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L22830) — Convert a non-const UsefulBuf to a const UsefulBufC.
- [`document\binary\UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L22831) — Copy one UsefulBuf into another.
- [`document\binary\UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L22832) — Copy one UsefulBuf into another at an offset.
- [`document\binary\UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L22833) — Copy the specified number of bytes from the source pointer into the destination UsefulBuf.
- [`document\binary\UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L22834) — Find one UsefulBufC in another.
- [`document\binary\UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L22835) — Convert a NULL-terminated string to a UsefulBufC.
- [`document\binary\UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L22836) — Returns a truncation of a UsefulBufC.
- [`document\binary\UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L22844) — Convert an offset to a pointer with bounds checking.
- [`document\binary\UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L22845) — Convert a pointer to an offset with bounds checking.
- [`document\binary\UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L22846) — Set all bytes in a UsefulBuf to a value, for example to 0.
- [`document\binary\UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L22847) — Returns bytes from the end of a UsefulBufC.
- [`document\binary\UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L22848) — Convert a const UsefulBufC to a non-const UsefulBuf.
- [`document\binary\UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L22879) — Copies the valid data into a supplied buffer

### Memory and support buffers

| Arguments | Meaning and use |
| --- | --- |
| `pUInBuf`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `uLen`, `UB`, `Storage` | A UsefulBuf range contains an address and length. Dest is the copy destination and Src the source; UB1/UB2 are compared as byte ranges. |
| `uOffset`, `uStart`, `uPos`, `uNewLen`, `used_size`, `new_size`, `old_ptr` | A byte offset, slice length or new buffer length. Realloc variants take the old allocation, used length and required capacity. |
| `s1`, `s2` | A searched/search range, string or scalar to convert between a number and its bit representation. |
| `track`, `n`, `type`, `read`, `count`, `cancel` | Track records unfinished MessagePack containers; type/count describes expected content, and cancel selects cancellation on completion. |

- [`document\binary\UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L22849) — Check if there are unconsumed bytes.
- [`document\binary\UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L22850) — Returns the number of bytes from the cursor to the end of the buffer, the unconsumed bytes.
- [`document\binary\UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L22861) — Initialize the UsefulInputBuf structure before use.
- [`document\binary\UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L22862) — Convert an offset to a pointer with bounds checking.
- [`document\binary\UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L22863) — Convert a pointer to an offset with bounds checking.
- [`document\binary\UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L22865) — Sets the current position in input buffer.
- [`document\binary\UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L22866) — Alters the input buffer length (use with caution).
- [`document\binary\UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L22867) — Returns current position in input buffer.
- [`document\binary\UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L22883) — Initialize and supply the actual output buffer.
- [`document\binary\UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L22894) — Returns the resulting valid data in a UsefulOutBuf
- [`document\binary\UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L22895) — Reset a UsefulOutBuf for re use.
- [`document\binary\UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L22896) — Retrieve the storage buffer passed in to UsefulOutBuf_Init().
- [`document\binary\UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L22897) — Returns number of bytes unused used in the output buffer.
- [`document\binary\UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L22898) — Return a substring of the output data.
- [`document\binary\UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L22899) — Returns 1 if some number of bytes will fit in the UsefulOutBuf.
- [`document\binary\mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L23297)
- [`document\binary\mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L23298)
- [`document\binary\mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L23299)
- [`document\binary\mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L23300)
- [`document\binary\mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L23419)
- [`document\binary\mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L23439)
- [`document\binary\mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L23483)
- [`document\binary\mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L23484)
- [`document\binary\mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L23485)
- [`document\binary\mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L23486)
- [`document\binary\mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L23487)
- [`document\binary\mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L23488)
- [`document\binary\mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L23490)
- [`document\binary\mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L23491)
- [`document\binary\mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L23492)
- [`document\binary\mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L23493)
- [`document\binary\mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L23494)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
