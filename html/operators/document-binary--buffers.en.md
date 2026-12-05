# Byte buffers

Byte buffers — the MPack and QCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | MessagePack readers, writers, tags and trees. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | CBOR encoding and decoding with semantic tags. |

<a id="purpose-buffers"></a>
## Byte buffers

A buffer is described by an address and length; a slice changes the available range. UsefulBuf operations copy and compare bytes, while numeric load/store helpers account for format byte order.

### Ranges, slices and copying

- `document\binary\UsefulBufC_Unconst`
- `document\binary\UsefulBufUtil_CopyDoubleToUint64` — Copy a double to a uint64_t.
- `document\binary\UsefulBufUtil_CopyFloatToUint32` — Copy a float to a uint32_t.
- `document\binary\UsefulBufUtil_CopyUint32ToFloat` — Copy a uint32_t to a float.
- `document\binary\UsefulBufUtil_CopyUint64ToDouble` — Copy a uint64_t to a double.
- `document\binary\UsefulBuf_Compare` — Compare one UsefulBufC to another.
- `document\binary\UsefulBuf_Const` — Convert a non-const UsefulBuf to a const UsefulBufC.
- `document\binary\UsefulBuf_Copy` — Copy one UsefulBuf into another.
- `document\binary\UsefulBuf_CopyOffset` — Copy one UsefulBuf into another at an offset.
- `document\binary\UsefulBuf_CopyPtr` — Copy the specified number of bytes from the source pointer into the destination UsefulBuf.
- `document\binary\UsefulBuf_FindBytes` — Find one UsefulBufC in another.
- `document\binary\UsefulBuf_FromSZ` — Convert a NULL-terminated string to a UsefulBufC.
- `document\binary\UsefulBuf_Head` — Returns a truncation of a UsefulBufC.
- `document\binary\UsefulBuf_OffsetToPointer` — Convert an offset to a pointer with bounds checking.
- `document\binary\UsefulBuf_PointerToOffset` — Convert a pointer to an offset with bounds checking.
- `document\binary\UsefulBuf_Set` — Set all bytes in a UsefulBuf to a value, for example to 0.
- `document\binary\UsefulBuf_Tail` — Returns bytes from the end of a UsefulBufC.
- `document\binary\UsefulBuf_Unconst` — Convert a const UsefulBufC to a non-const UsefulBuf.
- `document\binary\UsefulOutBuf_CopyOut` — Copies the valid data into a supplied buffer

### Memory and support buffers

- `document\binary\UsefulInputBuf_BytesAvailable` — Check if there are unconsumed bytes.
- `document\binary\UsefulInputBuf_BytesUnconsumed` — Returns the number of bytes from the cursor to the end of the buffer, the unconsumed bytes.
- `document\binary\UsefulInputBuf_Init` — Initialize the UsefulInputBuf structure before use.
- `document\binary\UsefulInputBuf_OffsetToPointer` — Convert an offset to a pointer with bounds checking.
- `document\binary\UsefulInputBuf_PointerToOffset` — Convert a pointer to an offset with bounds checking.
- `document\binary\UsefulInputBuf_Seek` — Sets the current position in input buffer.
- `document\binary\UsefulInputBuf_SetBufferLength` — Alters the input buffer length (use with caution).
- `document\binary\UsefulInputBuf_Tell` — Returns current position in input buffer.
- `document\binary\UsefulOutBuf_Init` — Initialize and supply the actual output buffer.
- `document\binary\UsefulOutBuf_OutUBuf` — Returns the resulting valid data in a UsefulOutBuf
- `document\binary\UsefulOutBuf_Reset` — Reset a UsefulOutBuf for re use.
- `document\binary\UsefulOutBuf_RetrieveOutputStorage` — Retrieve the storage buffer passed in to UsefulOutBuf_Init().
- `document\binary\UsefulOutBuf_RoomLeft` — Returns number of bytes unused used in the output buffer.
- `document\binary\UsefulOutBuf_SubString` — Return a substring of the output data.
- `document\binary\UsefulOutBuf_WillItFit` — Returns 1 if some number of bytes will fit in the UsefulOutBuf.
- `document\binary\mpack_memcmp`
- `document\binary\mpack_memcpy`
- `document\binary\mpack_memmove`
- `document\binary\mpack_memset`
- `document\binary\mpack_realloc`
- `document\binary\mpack_strlen`
- `document\binary\mpack_track_bytes`
- `document\binary\mpack_track_check_empty`
- `document\binary\mpack_track_destroy`
- `document\binary\mpack_track_element`
- `document\binary\mpack_track_grow`
- `document\binary\mpack_track_init`
- `document\binary\mpack_track_pop`
- `document\binary\mpack_track_pop_builder`
- `document\binary\mpack_track_push`
- `document\binary\mpack_track_push_builder`
- `document\binary\mpack_track_str_bytes_all`

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
