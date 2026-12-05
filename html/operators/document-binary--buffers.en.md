# Byte buffers

Byte buffers — the MPack and QCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_mpack.lmx) |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx) |

<a id="purpose-buffers"></a>
## Byte buffers

- [`document\binary\UsefulBufC_Unconst`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L465)
- [`document\binary\UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L466) — Copy a double to a uint64_t.
- [`document\binary\UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L467) — Copy a float to a uint32_t.
- [`document\binary\UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L468) — Copy a uint32_t to a float.
- [`document\binary\UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L469) — Copy a uint64_t to a double.
- [`document\binary\UsefulBuf_Compare`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L470) — Compare one UsefulBufC to another.
- [`document\binary\UsefulBuf_Const`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L471) — Convert a non-const UsefulBuf to a const UsefulBufC.
- [`document\binary\UsefulBuf_Copy`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L472) — Copy one UsefulBuf into another.
- [`document\binary\UsefulBuf_CopyOffset`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L473) — Copy one UsefulBuf into another at an offset.
- [`document\binary\UsefulBuf_CopyPtr`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L474) — Copy the specified number of bytes from the source pointer into the destination UsefulBuf.
- [`document\binary\UsefulBuf_FindBytes`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L478) — Find one UsefulBufC in another.
- [`document\binary\UsefulBuf_FromSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L479) — Convert a NULL-terminated string to a UsefulBufC.
- [`document\binary\UsefulBuf_Head`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L480) — Returns a truncation of a UsefulBufC.
- [`document\binary\UsefulBuf_OffsetToPointer`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L489) — Convert an offset to a pointer with bounds checking.
- [`document\binary\UsefulBuf_PointerToOffset`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L490) — Convert a pointer to an offset with bounds checking.
- [`document\binary\UsefulBuf_Set`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L491) — Set all bytes in a UsefulBuf to a value, for example to 0.
- [`document\binary\UsefulBuf_Tail`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L492) — Returns bytes from the end of a UsefulBufC.
- [`document\binary\UsefulBuf_Unconst`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L493) — Convert a const UsefulBufC to a non-const UsefulBuf.
- [`document\binary\UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L494) — Check if there are unconsumed bytes.
- [`document\binary\UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L495) — Returns the number of bytes from the cursor to the end of the buffer, the unconsumed bytes.
- [`document\binary\UsefulInputBuf_Init`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L506) — Initialize the UsefulInputBuf structure before use.
- [`document\binary\UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L507) — Convert an offset to a pointer with bounds checking.
- [`document\binary\UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L508) — Convert a pointer to an offset with bounds checking.
- [`document\binary\UsefulInputBuf_Seek`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L510) — Sets the current position in input buffer.
- [`document\binary\UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L511) — Alters the input buffer length (use with caution).
- [`document\binary\UsefulInputBuf_Tell`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L512) — Returns current position in input buffer.
- [`document\binary\UsefulOutBuf_CopyOut`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L524) — Copies the valid data into a supplied buffer
- [`document\binary\UsefulOutBuf_Init`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L528) — Initialize and supply the actual output buffer.
- [`document\binary\UsefulOutBuf_OutUBuf`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L540) — Returns the resulting valid data in a UsefulOutBuf
- [`document\binary\UsefulOutBuf_Reset`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L541) — Reset a UsefulOutBuf for re use.
- [`document\binary\UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L542) — Retrieve the storage buffer passed in to UsefulOutBuf_Init().
- [`document\binary\UsefulOutBuf_RoomLeft`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L543) — Returns number of bytes unused used in the output buffer.
- [`document\binary\UsefulOutBuf_SubString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L544) — Return a substring of the output data.
- [`document\binary\UsefulOutBuf_WillItFit`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L545) — Returns 1 if some number of bytes will fit in the UsefulOutBuf.
- [`document\binary\mpack_memcmp`](../../docs/core_catalog/catalog/archives_mpack.lmx#L221)
- [`document\binary\mpack_memcpy`](../../docs/core_catalog/catalog/archives_mpack.lmx#L222)
- [`document\binary\mpack_memmove`](../../docs/core_catalog/catalog/archives_mpack.lmx#L223)
- [`document\binary\mpack_memset`](../../docs/core_catalog/catalog/archives_mpack.lmx#L224)
- [`document\binary\mpack_realloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L351)
- [`document\binary\mpack_strlen`](../../docs/core_catalog/catalog/archives_mpack.lmx#L371)
- [`document\binary\mpack_track_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L415)
- [`document\binary\mpack_track_check_empty`](../../docs/core_catalog/catalog/archives_mpack.lmx#L416)
- [`document\binary\mpack_track_destroy`](../../docs/core_catalog/catalog/archives_mpack.lmx#L417)
- [`document\binary\mpack_track_element`](../../docs/core_catalog/catalog/archives_mpack.lmx#L418)
- [`document\binary\mpack_track_grow`](../../docs/core_catalog/catalog/archives_mpack.lmx#L419)
- [`document\binary\mpack_track_init`](../../docs/core_catalog/catalog/archives_mpack.lmx#L420)
- [`document\binary\mpack_track_pop`](../../docs/core_catalog/catalog/archives_mpack.lmx#L422)
- [`document\binary\mpack_track_pop_builder`](../../docs/core_catalog/catalog/archives_mpack.lmx#L423)
- [`document\binary\mpack_track_push`](../../docs/core_catalog/catalog/archives_mpack.lmx#L424)
- [`document\binary\mpack_track_push_builder`](../../docs/core_catalog/catalog/archives_mpack.lmx#L425)
- [`document\binary\mpack_track_str_bytes_all`](../../docs/core_catalog/catalog/archives_mpack.lmx#L426)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
