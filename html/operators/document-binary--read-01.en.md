# Decoding and reading — 1

Decoding and reading — the Apache APR-util, CMP, MPack, QCBOR and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_cmp.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_cmp.lmx) |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_mpack.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx) |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx) |

<a id="purpose-read"></a>
## Decoding and reading

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L99) — Tell whether cursor is at end of the input.
- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L100) — Enter an array for decoding in bounded mode.
- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L101)
- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L102)
- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L103) — Decode some byte-string wrapped CBOR.
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L104)
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L105)
- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L106) — Enter a map for decoding and searching.
- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L107)
- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L108)
- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L109) — Exit an array that has been enetered.
- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L110) — Exit some bstr-wrapped CBOR has been enetered.
- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L111) — Exit a map that has been enetered.
- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L113) — Get and reset the decoding error.
- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L114) — Get the encoded bytes that make up an array.
- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L115)
- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L116)
- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L117) — Decode the next item as base64 encoded text.
- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L118)
- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L119)
- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L120) — Decode the next item as base64URL encoded text.
- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L121)
- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L122)
- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L123) — Decode the next item as a big float.
- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L124) — Decode the next item as a big float with a big number mantissa.
- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L125)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L126)
- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L127)
- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L128)
- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L129) — Decode the next item as a big number.
- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L130)
- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L131)
- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L132) — Decode the next item as a UUID.
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L133)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L134)
- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L135) — Decode the next item as a Boolean.
- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L136)
- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L137)
- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L138) — Decode the next item as a byte string
- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L139)
- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L140)
- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L141) — Decode the next item as a date string.
- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L142)
- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L143)
- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L144) — Decode the next item as a date-only string.
- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L145)
- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L146)
- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L147) — Decode the next item as a decimal fraction.
- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L148) — Decode the next item as a decimal fraction with a big number mantissa.
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L149)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L150)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L151)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L152)
- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L153) — Decode next item into a double floating-point value.
- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L154) — Decode next item into a double floating-point with basic conversion.
- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L155) — Decode next item as a double floating-point value with conversion.
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L156)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L157)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L158)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L159)
- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L160)
- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L161)
- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L162) — Decode the next item as an epoch date.
- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L163)
- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L164)
- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L165) — Decode the next item as an days-count epoch date.
- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L166)
- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L167)
- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L168) — Get the decoding error.
- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L169) — Decode next item into a signed 64-bit integer.
- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L170) — Decode next item into a signed 64-bit integer with basic conversions.
- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L171) — Decode next item into a signed 64-bit integer with conversions.
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L172)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L173)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L174)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L175)
- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L176)
- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L177)
- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L178) — Get an item in map by label and type.
- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L179)
- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L180) — Get multiple labeled items from a CBOR map efficiently.
- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L181) — Get a group of labeled items all at once from a map with a callback.
- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L182) — Decode the next item as a MIME message.
- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L183)
- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L184)
- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L185) — Get the bytes that make up a map.
- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L186)
- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L187)
- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L188) — Preorder traversal like QCBORDecode_VGetNext() without use of internal error state.
- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L189)
- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L190) — Returns the tag numbers for an item.
- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L191) — Returns the tag numbers for last-decoded item.
- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L192) — Decode the next item as a null.
- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L193)
- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L194)
- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L195) — Decode the next item as a regular expression.
- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L196)
- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L197)
- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L198) — Decode the next item as a CBOR simple value.
- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L199)
- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L200)
- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L201) — Decode the next item as a text string.
- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L202)
- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L203)
- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L204) — Decode next item into an unsigned 64-bit integer.
- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L205) — Decode next item as an unsigned 64-bit integer with basic conversions.
- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L206) — Decode next item into an unsigned 64-bit integer with conversions
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L207)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L208)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L209)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L210)
- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L211)
- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L212)
- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L213) — Decode the next item as a URI.
- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L214)
- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L215)
- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L216) — Decode the next item as a CBOR "undefined" item.
- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L217)
- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L218)
- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L219) — Initialize the CBOR decoder context.
- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L220) — Whether an error indicates non-well-formed CBOR.
- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L221)
- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L222) — Whether a decoding error is recoverable.
- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L224) — Get the next data item without consuming it without use of internal error state.
- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L225)
- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L226)
- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L227)
- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L228)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L229)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L230)
- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L231)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L232)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L233)
- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L234)
- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L235)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L236)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L237)
- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L238)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L239)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L240)
- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L241)
- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L242) — Retrieve the undecoded input buffer.
- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L243) — Reset traversal cursor to start of map, array, byte-string wrapped CBOR or start of input.
- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L244)
- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L245) — Manually set error condition, or set user-defined error.
- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L246) — Set up the MemPool string allocator for indefinite-length strings.
- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L247) — Sets up a custom string allocator for indefinite-length strings
- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L248) — Get the current traversal cursort offset in the input CBOR.
- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L249)
- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L250) — Get the next item, fully consuming it if it is a map or array.
- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L251) — Get the next data item without consuming it.
- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L454)
- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L455) — Convert int64_t to smaller integers safely.
- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L456)
- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L457)
- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L458)
- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L459)
- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L460)
- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L496) — Gets the input buffer length.
- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L497) — Get a byte out of the input buffer.
- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L498) — Get pointer to bytes out of the input buffer.
- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L499) — Get a double out of the input buffer.
- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L500) — Get the error status.
- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L501) — Get a float out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L502) — Get a uint16_t out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L503) — Get a uint32_t out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L504) — Get a uint64_t out of the input buffer.
- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L505) — Get UsefulBuf out of the input buffer.
- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L509) — Retrieve the undecoded input buffer.
- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L525) — Returns position of end of data in the UsefulOutBuf.
- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L526) — Returns the current error status.
- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L527) — Returns pointer and length of the output buffer not yet used.
- [`document\binary\apr_base64_decode`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L145) — Decode a string to plain text
- [`document\binary\apr_base64_decode_binary`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L146) — Decode Base64 into binary data.
- [`document\binary\apr_base64_decode_len`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L147) — Determine the maximum buffer length required to decode the plain text string given the encoded string.
- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L87)
- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L99)
- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L100)
- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L101)
- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L102)
- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L103)
- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L104)
- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L105)
- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L106)
- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L107)
- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L108)
- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L109)
- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L110)
- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L111)
- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L112)
- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L113)
- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L114)
- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L115)
- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L116)
- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L117)
- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L118)
- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L119)
- [`document\binary\cmp_read_array`](../../docs/core_catalog/catalog/archives_cmp.lmx#L90)
- [`document\binary\cmp_read_bin`](../../docs/core_catalog/catalog/archives_cmp.lmx#L91)
- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/catalog/archives_cmp.lmx#L92)
- [`document\binary\cmp_read_bool`](../../docs/core_catalog/catalog/archives_cmp.lmx#L93)
- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L94)
- [`document\binary\cmp_read_char`](../../docs/core_catalog/catalog/archives_cmp.lmx#L95)
- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/catalog/archives_cmp.lmx#L96)
- [`document\binary\cmp_read_double`](../../docs/core_catalog/catalog/archives_cmp.lmx#L97)
- [`document\binary\cmp_read_ext`](../../docs/core_catalog/catalog/archives_cmp.lmx#L98)
- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L99)
- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L100)
- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L101)
- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L102)
- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L103)
- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L104)
- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L105)
- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/catalog/archives_cmp.lmx#L106)
- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L107)
- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L108)
- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L109)
- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/catalog/archives_cmp.lmx#L110)
- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L111)
- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/catalog/archives_cmp.lmx#L112)
- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L113)
- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L114)
- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L115)
- [`document\binary\cmp_read_float`](../../docs/core_catalog/catalog/archives_cmp.lmx#L116)
- [`document\binary\cmp_read_int`](../../docs/core_catalog/catalog/archives_cmp.lmx#L117)
- [`document\binary\cmp_read_integer`](../../docs/core_catalog/catalog/archives_cmp.lmx#L118)
- [`document\binary\cmp_read_long`](../../docs/core_catalog/catalog/archives_cmp.lmx#L119)
- [`document\binary\cmp_read_map`](../../docs/core_catalog/catalog/archives_cmp.lmx#L120)
- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L121)
- [`document\binary\cmp_read_nil`](../../docs/core_catalog/catalog/archives_cmp.lmx#L122)
- [`document\binary\cmp_read_object`](../../docs/core_catalog/catalog/archives_cmp.lmx#L123)
- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L124)
- [`document\binary\cmp_read_s16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L125)
- [`document\binary\cmp_read_s32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L126)
- [`document\binary\cmp_read_s64`](../../docs/core_catalog/catalog/archives_cmp.lmx#L127)
- [`document\binary\cmp_read_s8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L128)
- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L129)
- [`document\binary\cmp_read_short`](../../docs/core_catalog/catalog/archives_cmp.lmx#L130)
- [`document\binary\cmp_read_str`](../../docs/core_catalog/catalog/archives_cmp.lmx#L132)
- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/catalog/archives_cmp.lmx#L133)
- [`document\binary\cmp_read_u16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L134)
- [`document\binary\cmp_read_u32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L135)
- [`document\binary\cmp_read_u64`](../../docs/core_catalog/catalog/archives_cmp.lmx#L136)
- [`document\binary\cmp_read_u8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L137)
- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/catalog/archives_cmp.lmx#L138)
- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L139)
- [`document\binary\cmp_read_uint`](../../docs/core_catalog/catalog/archives_cmp.lmx#L140)
- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/catalog/archives_cmp.lmx#L141)
- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/catalog/archives_cmp.lmx#L142)
- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/catalog/archives_cmp.lmx#L143)
- [`document\binary\mpack_discard`](../../docs/core_catalog/catalog/archives_mpack.lmx#L108) — Reads and discards the next object.
- [`document\binary\mpack_done_array`](../../docs/core_catalog/catalog/archives_mpack.lmx#L109) — Finishes reading an array.
- [`document\binary\mpack_done_bin`](../../docs/core_catalog/catalog/archives_mpack.lmx#L110) — Finishes reading a binary data blob.
- [`document\binary\mpack_done_ext`](../../docs/core_catalog/catalog/archives_mpack.lmx#L111) — Finishes reading an extended type binary data blob.
- [`document\binary\mpack_done_map`](../../docs/core_catalog/catalog/archives_mpack.lmx#L112) — Finishes reading a map.
- [`document\binary\mpack_done_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L113) — Finishes reading a string.
- [`document\binary\mpack_done_type`](../../docs/core_catalog/catalog/archives_mpack.lmx#L114) — Finishes reading the given type.
- [`document\binary\mpack_expect_array`](../../docs/core_catalog/catalog/archives_mpack.lmx#L116) — Reads the start of an array, returning its element count.
- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/catalog/archives_mpack.lmx#L118)
- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L119) — Reads the start of an array of the exact size given.
- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L120) — Reads the start of an array with a number of elements at most max_count, returning its element count.
- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L121) — Read nil or the start of an array of at most max_count elements; return whether an array was read and place its element count in count.
- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L122) — Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count.
- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L124) — Reads the start of an array with a number of elements in the given range, returning its element count.
- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/catalog/archives_mpack.lmx#L125) — Reads the start of a binary blob, returning its size in bytes.
- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L126) — Reads a binary blob with the given total maximum size, allocating storage for it.
- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/catalog/archives_mpack.lmx#L127) — Reads a binary blob into the given buffer, returning its size in bytes.
- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L128) — Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes.
- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/catalog/archives_mpack.lmx#L129) — Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes.
- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/catalog/archives_mpack.lmx#L130) — Reads a binary blob with the exact given size into the given buffer.
- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/catalog/archives_mpack.lmx#L131)
- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L132) — Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end.
- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L133) — Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end.
- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L134) — Reads a string, ensuring it exactly matches the given null-terminated string.
- [`document\binary\mpack_expect_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L135) — Reads a number, returning the value as a double.
- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L136) — Reads a number, ensuring that it falls within the given range and returning the value as a double.
- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/catalog/archives_mpack.lmx#L137)
- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/catalog/archives_mpack.lmx#L138) — Expects a string matching one of the strings in the given array, returning its array index.
- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/catalog/archives_mpack.lmx#L139) — Expects a string matching one of the strings in the given array returning its array index, or count if no strings match.
- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/catalog/archives_mpack.lmx#L140) — Reads the start of an extension blob, returning its size in bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L141) — Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into type.
- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/catalog/archives_mpack.lmx#L142) — Reads an extension blob into the given buffer, returning its size in bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L143) — Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into type.
- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/catalog/archives_mpack.lmx#L144) — Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into type.
- [`document\binary\mpack_expect_false`](../../docs/core_catalog/catalog/archives_mpack.lmx#L145) — Reads a boolean, raising mpack_error_type if its value is not false.
- [`document\binary\mpack_expect_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L146) — Reads a number, returning the value as a float.
- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L147) — Reads a number, ensuring that it falls within the given range and returning the value as a float.
- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/catalog/archives_mpack.lmx#L148)
- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L149) — Reads a 16-bit signed integer.
- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L150) — Reads a 16-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L151) — Reads a 16-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L152) — Reads a 32-bit signed integer.
- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L153) — Reads a 32-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L154) — Reads a 32-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L155) — Reads a 64-bit signed integer.
- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L156) — Reads a 64-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L157) — Reads a 64-bit signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L158) — Reads an 8-bit signed integer.
- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L159) — Reads an 8-bit signed integer, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L160) — Reads an 8-bit signed integer, ensuring that it falls within the given range.

<a id="example-capi_d5ae757195ca7bc1"></a>
### Example: `document\binary\QCBORDecode_GetNthTag`

Decode CBOR bytes D9 03 E8 01 and recover tag number 1000 from the integer item 1.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_pCtx` | A live QCBORDecodeContext initialized for normal decoding over bytes 0xd9,0x03,0xe8,0x01, after one successful QCBORDecode_GetNext. |
| `arg_pItem` | The successfully decoded QCBORItem carrying integer value 1 and its unprocessed tag. |
| `arg_uIndex` | `0` — Index of the innermost retained tag. |

Conditions of this example:

- Tag support must be enabled; do not compile this test with QCBOR_DISABLE_TAGS.
- Keep the decode context and decoded item paired; large tag values can be mapped through context-owned state.
- The fixture owns the context, item and encoded bytes. Finish decoding and release any configured string allocator after the assertion.

The example check expects: `1000`.

[Example and result check](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
