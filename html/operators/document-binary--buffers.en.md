# Byte buffers

Byte buffers — the MPack and QCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L3146) | MessagePack readers, writers, tags and trees. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L10507) | CBOR encoding and decoding with semantic tags. |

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

- [`document\binary\UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L13957)
- [`document\binary\UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L10513) — Copy a double to a uint64_t.
- [`document\binary\UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L10524) — Copy a float to a uint32_t.
- [`document\binary\UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L14791) — Copy a uint32_t to a float.
- [`document\binary\UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L14802) — Copy a uint64_t to a double.
- [`document\binary\UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L13947) — Compare one UsefulBufC to another.
- [`document\binary\UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L13906) — Convert a non-const UsefulBuf to a const UsefulBufC.
- [`document\binary\UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L13896) — Copy one UsefulBuf into another.
- [`document\binary\UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L10632) — Copy one UsefulBuf into another at an offset.
- [`document\binary\UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L10591) — Copy the specified number of bytes from the source pointer into the destination UsefulBuf.
- [`document\binary\UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L13885) — Find one UsefulBufC in another.
- [`document\binary\UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L14780) — Convert a NULL-terminated string to a UsefulBufC.
- [`document\binary\UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L10603) — Returns a truncation of a UsefulBufC.
- [`document\binary\UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L10619) — Convert an offset to a pointer with bounds checking.
- [`document\binary\UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L10578) — Convert a pointer to an offset with bounds checking.
- [`document\binary\UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L10655) — Set all bytes in a UsefulBuf to a value, for example to 0.
- [`document\binary\UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L10608) — Returns bytes from the end of a UsefulBufC.
- [`document\binary\UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L13962) — Convert a const UsefulBufC to a non-const UsefulBuf.
- [`document\binary\UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L12014) — Copies the valid data into a supplied buffer

### Memory and support buffers

| Arguments | Meaning and use |
| --- | --- |
| `pUInBuf`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `uLen`, `UB`, `Storage` | A UsefulBuf range contains an address and length. Dest is the copy destination and Src the source; UB1/UB2 are compared as byte ranges. |
| `uOffset`, `uStart`, `uPos`, `uNewLen`, `used_size`, `new_size`, `old_ptr` | A byte offset, slice length or new buffer length. Realloc variants take the old allocation, used length and required capacity. |
| `s1`, `s2` | A searched/search range, string or scalar to convert between a number and its bit representation. |
| `track`, `n`, `type`, `read`, `count`, `cancel` | Track records unfinished MessagePack containers; type/count describes expected content, and cancel selects cancellation on completion. |

- [`document\binary\UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L13068) — Check if there are unconsumed bytes.
- [`document\binary\UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L14648) — Returns the number of bytes from the cursor to the end of the buffer, the unconsumed bytes.
- [`document\binary\UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L12003) — Initialize the UsefulInputBuf structure before use.
- [`document\binary\UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L13106) — Convert an offset to a pointer with bounds checking.
- [`document\binary\UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L14709) — Convert a pointer to an offset with bounds checking.
- [`document\binary\UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L13117) — Sets the current position in input buffer.
- [`document\binary\UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L13079) — Alters the input buffer length (use with caution).
- [`document\binary\UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L14698) — Returns current position in input buffer.
- [`document\binary\UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L12036) — Initialize and supply the actual output buffer.
- [`document\binary\UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L14744) — Returns the resulting valid data in a UsefulOutBuf
- [`document\binary\UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L14749) — Reset a UsefulOutBuf for re use.
- [`document\binary\UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14754) — Retrieve the storage buffer passed in to UsefulOutBuf_Init().
- [`document\binary\UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L14759) — Returns number of bytes unused used in the output buffer.
- [`document\binary\UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L13152) — Return a substring of the output data.
- [`document\binary\UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13139) — Returns 1 if some number of bytes will fit in the UsefulOutBuf.
- [`document\binary\mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L4486)
- [`document\binary\mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L4491)
- [`document\binary\mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L4496)
- [`document\binary\mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3947)
- [`document\binary\mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L4913)
- [`document\binary\mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L5986)
- [`document\binary\mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L3560)
- [`document\binary\mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6066)
- [`document\binary\mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L3520)
- [`document\binary\mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L3531)
- [`document\binary\mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6071)
- [`document\binary\mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6076)
- [`document\binary\mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4174)
- [`document\binary\mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4179)
- [`document\binary\mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L4288)
- [`document\binary\mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L4184)
- [`document\binary\mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L3565)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
